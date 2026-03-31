import tkinter as tk

class HalmaGame:  #stores the board and does the logic of movements

    def __init__(self, size=8):
        self.size = size
        self.setup_board()

    def setup_board(self):  # Create initial board with both players
        self.board = [[0 for _ in range(self.size)] for _ in range(self.size)]

        self.board[0][0] = 1
        self.board[0][1] = 1
        self.board[0][2] = 1
        self.board[0][3] = 1
        self.board[1][0] = 1
        self.board[1][1] = 1
        self.board[1][2] = 1
        self.board[2][0] = 1
        self.board[2][1] = 1
        self.board[3][0] = 1

        self.board[7][7] = 2
        self.board[7][6] = 2
        self.board[7][5] = 2
        self.board[7][4] = 2
        self.board[6][7] = 2
        self.board[6][6] = 2
        self.board[6][5] = 2
        self.board[5][7] = 2
        self.board[5][6] = 2
        self.board[4][7] = 2



    def is_inside(self, row, col):
        if row >=8 or row < 0:
            return False
        if col <0 or col >=8:
            return False
        return True
    
    def get_near_moves(self, row, col):
        moves = []
        for i in range(row - 1, row + 2):
            for j in range(col - 1, col + 2):

                if self.is_inside(i, j):
                    if self.board[i][j] == 0:
                        if not (i == row and j == col):
                            moves.append((i, j))

        return moves
    
    def get_jumps(self, row, col):  
        jumps = []
        for i in range(row - 1, row + 2):
            for j in range(col - 1, col + 2):

                if not (i == row and j == col):
                    if self.is_inside(i, j):
                        if self.board[i][j] != 0:

                            jump_row = row + 2*(i - row)
                            jump_col = col + 2*(j - col)

                            if self.is_inside(jump_row, jump_col):
                                if self.board[jump_row][jump_col] == 0:
                                    jumps.append((jump_row, jump_col))

        return jumps

    def get_valid_moves(self,row, col):    # Returnr adjacement and jump moves
        return self.get_near_moves(row,col) + self.get_jumps(row,col)

    def move_piece(self, start_row, start_col, end_row, end_col):
        if self.board[start_row][start_col] == 1:
            self.board[end_row][end_col] = 1
        if self.board[start_row][start_col] == 2:
            self.board[end_row][end_col] = 2

        self.board[start_row][start_col] = 0
        



class HalmaGUI:     # Contains the interface with the drawings and clicks
    def __init__(self, game):
        self.game = game
        self.cell_size = 50
        self.window = tk.Tk()
        self.window.title("Halma Game")
        self.valid_moves = []
        self.canvas = tk.Canvas(self.window, width=self.game.size*self.cell_size,
                                height=self.game.size*self.cell_size)

        self.selected_piece = None
        self.canvas.bind("<Button-1>", self.click)

        self.canvas.pack()
        self.draw_board()
        self.window.mainloop()

    def draw_board(self):    # Draw all board cells and pieces
        self.canvas.delete("all")  
        for row in range(self.game.size):
            for col in range(self.game.size):
                x1 = col * self.cell_size
                y1 = row * self.cell_size
                x2 = x1 + self.cell_size
                y2 = y1 + self.cell_size
                
                if hasattr(self, "valid_moves") and (row, col) in self.valid_moves:
                    color = "pale green"
                else:
                    color = "slate grey"
                
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="black")
                
                # Pieces
                if self.game.board[row][col] == 1:
                    color = "black"
                    self.draw_piece(row, col, color)
                elif self.game.board[row][col] == 2:
                    color = "white"
                    self.draw_piece(row, col, color)


    def draw_piece(self, row, col, color):  
        padding = 5
        x1 = col * self.cell_size + padding
        y1 = row * self.cell_size + padding
        x2 = (col+1) * self.cell_size - padding
        y2 = (row+1) * self.cell_size - padding
        self.canvas.create_oval(x1, y1, x2, y2, fill=color)


    def click(self, event):    # Handler for click event on board
        col = event.x // self.cell_size
        row = event.y // self.cell_size

        if not self.game.is_inside(row, col):
            return

        if self.game.board[row][col] != 0:
            print("Piece:[", row,",", col,"]")
            self.selected_piece = (row, col)
            self.valid_moves = self.game.get_valid_moves(row, col)
        else: 
            print("Selected:[",row,",",col,"]")
            if self.selected_piece is not None and (row, col) in self.valid_moves:
                start_row, start_col = self.selected_piece
                self.game.move_piece(start_row, start_col, row, col)

            self.selected_piece = None
            self.valid_moves = []
       
        self.draw_board()




def main():
    game = HalmaGame()
    for row in game.board:
        print(row)
    HalmaGUI(game)

if __name__ == "__main__":
    main()