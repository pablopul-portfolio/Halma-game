import tkinter as tk
import math 
from tkinter import messagebox

class HalmaGame:  #stores the board and does the logic of movements

    def __init__(self, size):
        self.size = size
        self.current_player = 1
        self.setup_board()

    def get_camp_positions(self, player):
        camp_positions = []
        if(self.size==8):
            camp_size = 4
        if(self.size == 10):
            camp_size = 5
        if(self.size == 16):
            camp_size = 6

        if(player == 1):
            for row in range(camp_size):
                for col in range(camp_size - row): 
                    camp_positions.append((row, col))
        if(player == 2):
            for row in range(camp_size):
                for col in range(camp_size - row): 
                    camp_positions.append((self.size- 1 - row, self.size - 1- col))

        return camp_positions

    def setup_board(self):  # Create initial board with both players
        self.board = [[0] * self.size for _ in range(self.size)]

        positions = self.get_camp_positions(1)   #Pieces for player 1
        for (row, col) in positions:
            self.board[row][col] = 1

        positions = self.get_camp_positions(2)  #Pieces for player 2
        for (row, col) in positions:
            self.board[row][col] = 2

    


    def is_inside(self, row, col):
        if row >=self.size or row < 0:
            return False
        if col <0 or col >= self.size:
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

    def get_all_jumps(self, row, col):
        results = []
        visited = set()

        self.explore_jumps(row, col, visited, results)
        return results

    def explore_jumps(self, row, col, visited, results):
        for i in range(row - 1, row + 2):
            for j in range(col - 1, col + 2):

                if not (i == row and j == col) and self.is_inside(i, j):
                    if self.board[i][j] != 0:
                        jump_row = row + 2*(i - row)
                        jump_col = col + 2*(j - col)

                        if self.is_inside(jump_row, jump_col):
                            if self.board[jump_row][jump_col] == 0:
                                if (jump_row,jump_col) not in visited:
                                    new_visited = visited.copy()
                                    new_visited.add((jump_row, jump_col))
                                    results.append((jump_row, jump_col))
                                    self.explore_jumps(jump_row, jump_col, new_visited, results)

    def get_valid_moves(self,row, col):    # Return adjacement and jump moves
        valid_moves = []

        for (r, c) in self.get_near_moves(row, col):
            if self.is_forward_move(self.current_player, row, col, r, c):
                valid_moves.append((r, c))

        for (r, c) in self.get_all_jumps(row, col):
            valid_moves.append((r, c))

        return valid_moves

    def move_piece(self, start_row, start_col, end_row, end_col):
        if self.board[start_row][start_col] == 1:
            self.board[end_row][end_col] = 1

        if self.board[start_row][start_col] == 2:
            self.board[end_row][end_col] = 2

        self.board[start_row][start_col] = 0
        self.switch_turn()
    
    def switch_turn(self):
        if self.current_player == 1:
            self.current_player = 2
        else:
            self.current_player = 1
    
    def is_in_camp(self, row, col, player):
        camp_position = self.get_camp_positions(player)
        if (row, col) in camp_position:
            return True
        return False
    
    def is_in_goal(self, row, col, player):
        if(player == 1):
            if(row, col) in self.get_camp_positions(2):
                return True
        if(player == 2):
            if(row, col) in self.get_camp_positions(1):
                return True
        return False
    
    def is_forward_move(self, player, start_row, start_col, end_row, end_col):
        if self.is_in_camp(start_row, start_col, player) == True:
            if(player == 1):
                if(end_row < start_row or end_col < start_col):
                    #self.status.config(text="Illegal move")
                    print("Not legal move, only forward")
                    return False
            if(player   ==2):
                if (end_row > start_row or end_col > start_col):
                    print("Not legal move, only forward")
                    return False
        return True

    def check_win(self, player):
        goal_positions = self.get_camp_positions(2 if player == 1 else 1)

        for row in range(self.size):
            for col in range(self.size):

                if self.board[row][col] == player:
                    if (row, col) not in goal_positions:
                        return False
        return True

    def calculate_score(self, player):
        goal = self.get_camp_positions(2 if player == 1 else 1)
        score = 0

        for row in range(self.size):
            for col in range(self.size):

                if self.board[row][col] == player:
                    # inside goal camp
                    if (row, col) in goal:
                        score += 1
                    else:
                        # find nearest goal cell
                        min_dist = float('inf')

                        for (gr, gc) in goal:
                            dist = math.sqrt((row - gr)**2 + (col - gc)**2)
                            min_dist = min(min_dist, dist)

                        score += 1 / (min_dist + 1e-6)

        return score
    
    


class HalmaGUI:     # Contains the interface with the drawings and clicks
    def __init__(self, game, agent, ai_player):
        self.game = game
        self.cell_size = 50
        self.last_move = None
        self.ai_player = ai_player
        self.agent = agent

        self.window = tk.Tk()
        self.window.title("Halma Game")
        self.valid_moves = []
        self.canvas = tk.Canvas(self.window, width=self.game.size*self.cell_size, height=self.game.size*self.cell_size)

        self.selected_piece = None
        self.canvas.bind("<Button-1>", self.click)

        self.player_label = tk.Label(self.window, text="")
        self.player_label.pack()
        self.timer_label = tk.Label(self.window, text="")
        self.timer_label.pack()
        self.messages_label = tk.Label(self.window, text="")
        self.messages_label.pack()

        # Timer
        self.turn_time = 10 # seconds
        self.time_left = self.turn_time 

        # Status bar
        self.player_label.config(text=f"Player: {self.game.current_player}")

        self.canvas.pack()
        self.draw_board()
        self.update_timer()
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
                    color = "gainsboro"
                if (row, col) in self.game.get_camp_positions(1) and (row, col) not in self.valid_moves:
                    self.canvas.create_rectangle(x1, y1, x2, y2, fill = "#FFC4E1", outline="black")
                elif (row, col) in self.game.get_camp_positions(2) and (row, col) not in self.valid_moves:
                    self.canvas.create_rectangle(x1, y1, x2, y2, fill = "#C0FFC8", outline="black")
                else:
                    self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="black")
                
                # To mark previous move
                if self.last_move is not None:
                    (sr, sc), (er, ec) = self.last_move
                    if (row, col) == (sr, sc):
                        self.canvas.create_rectangle(x1, y1, x2, y2, fill="#FFFDD0", outline="black")
                    if (row, col) == (er, ec):
                        self.canvas.create_rectangle(x1, y1, x2, y2, fill="#FFEC8B", outline="black")

                # Pieces
                if self.game.board[row][col] == 1:
                    color = "dark red"
                    highlight = (row, col) == self.selected_piece
                    self.draw_piece(row, col, color, highlight)
                elif self.game.board[row][col] == 2:
                    color = "dark green"
                    highlight = (row, col) == self.selected_piece
                    self.draw_piece(row, col, color, highlight)

    def draw_piece(self, row, col, color, highlight=False):  
        padding = 5
        x1 = col * self.cell_size + padding
        y1 = row * self.cell_size + padding
        x2 = (col+1) * self.cell_size - padding
        y2 = (row+1) * self.cell_size - padding

        if highlight:
            self.canvas.create_oval(x1 - 4, y1 - 4, x2 + 4, y2 + 4,outline="#006666", width=3)

        self.canvas.create_oval(x1, y1, x2, y2, fill=color)


    def click(self, event):    # Handler for click event on board
        col = event.x // self.cell_size
        row = event.y // self.cell_size

        if not self.game.is_inside(row, col):
            return
        
        if self.game.current_player == self.ai_player:  # If IA is playing
            return

        if self.game.board[row][col] != 0:  # A piece has been clicked
            print("Piece:[", row,",", col,"]")
            # Not correct turn
            if self.game.board[row][col] != self.game.current_player and self.game.board[row][col]!=0: 
                self.messages_label.config(text=f"Not your turn")
                return
            self.selected_piece = (row, col)
            self.valid_moves = self.game.get_valid_moves(row, col)
            
        else:  # Empty space clicked
            print("Selected:[",row,",",col,"]")
            if self.selected_piece is None:
                return
            if (row, col) not in self.valid_moves:
                return
            start_row, start_col = self.selected_piece

            if self.game.is_in_goal(start_row, start_col, self.game.current_player):
                if not self.game.is_in_goal(row, col, self.game.current_player):
                    self.messages_label.config(text=f"Can't exit the goal")
                    print("Can't exit the goal")
                    return

            # Move piece
            self.game.move_piece(start_row, start_col, row, col)
            
            self.last_move = ((start_row, start_col), (row, col))

            self.messages_label.config(text=f"")
            winner = 2 if self.game.current_player == 1 else 1
            if self.game.check_win(winner):
                score = self.game.calculate_score(winner)
                messagebox.showinfo("Game Over", f"Player {winner} wins!! Score: {score:.2f}")
                self.canvas.unbind("<Button-1>")
                return

            # For the timer
            if hasattr(self, "timer_id"):
                self.window.after_cancel(self.timer_id)
            
            self.time_left = self.turn_time
            self.timer_id = self.window.after(1000, self.update_timer)

            # Clean the state
            self.selected_piece = None
            self.valid_moves = []
       
        self.draw_board()
        self.update_status()
        self.check_ai_turn()

    def check_ai_turn(self):
        if self.game.current_player == self.ai_player:
            self.window.after(200, self.ai_move)
        
    def ai_move(self):
        move = self.agent.make_move(self.game)
        if move is None:
            return

        (start_row, start_col), (end_row, end_col) = move
        self.game.move_piece(start_row, start_col, end_row, end_col)

        self.draw_board()
        self.update_status()
        self.check_ai_turn()

    def update_status(self):
        color = "dark red" if self.game.current_player == 1 else "dark green"
        score1 = self.game.calculate_score(1)
        score2 = self.game.calculate_score(2)

        self.player_label.config(text=f"Player: {self.game.current_player}  |  P1 = {score1:.2f}  P2 = {score2:.2f}", fg=color)

    def update_timer(self):
        self.timer_label.config(text=f"Time left: {self.time_left}")
        self.messages_label.config(text=f"")

        if self.time_left > 0:
            self.time_left -= 1
            self.timer_id = self.window.after(1000, self.update_timer)
        else:
            self.messages_label.config(text=f"Turn missed!!")
            self.game.switch_turn()
            self.time_left = self.turn_time
            self.update_status()
            self.timer_id = self.window.after(1000, self.update_timer)
        
    

class HalmaAgent:
    def __init__(self, game, player):
        self.game = game
        self.player = player
        

    def minimax(self, game, depth, alpha, beta, maximizing):
        if depth == 0 or game.check_win(1) or game.check_win(2):
            value = self.evaluate(game)
            return value, None

        # MAX case
        if maximizing:
            best_value = -float('inf')
            best_move = None
            moves = self.generate_all_moves(game, self.player)

            for move in moves:
                new_game = self.apply_move(game, move)
                value, _ = self.minimax(new_game, depth - 1, alpha, beta, False)
                
                if value > best_value:
                    best_value = value
                    best_move = move

                alpha = max(alpha, best_value) 
                if beta <= alpha:
                    break

            return best_value, best_move
        # MIN Case
        else:
            best_value = float('inf')
            best_move = None
            opponent = 2 if self.player == 1 else 1
            moves = self.generate_all_moves(game, opponent)

            for move in moves:
                new_game = self.apply_move(game, move)
                value, _ = self.minimax(new_game, depth - 1, alpha, beta, True)

                if value < best_value:
                    best_value = value
                    best_move = move
                
                beta = min(beta, best_value)
                if beta <= alpha:
                    break

            return best_value, best_move

    def generate_all_moves(self, game, player):
        moves = []
        game.current_player = player

        for row in range(game.size):
            for col in range(game.size):

                if game.board[row][col] == player:
                    valid_moves = game.get_valid_moves(row, col)
                    for (r, c) in valid_moves:
                        moves.append(((row, col), (r, c)))

        return moves

    def evaluate(self, game):   # Utility function
        if self.player == 2:
            return game.calculate_score(2) - game.calculate_score(1) 
        else:
            return game.calculate_score(1) - game.calculate_score(2)

    def apply_move(self, game, move):
        (start_row, start_col), (end_row, end_col) = move

        new_game = HalmaGame(game.size)
        new_game.board = []
        for row in game.board:
            new_game.board.append(row.copy())
        new_game.current_player = game.current_player

        new_game.move_piece(start_row, start_col, end_row, end_col)
        return new_game

    def make_move(self, game):
        value, move = self.minimax(game, 2, -float('inf'), float('inf'), True)
        return move


def main():
    game = HalmaGame(size = 8)
    AI_PLAYER = 1
    for row in game.board:
        print(row)
    
    game = HalmaGame(size=8)
    agent = HalmaAgent(game, AI_PLAYER)
    HalmaGUI(game, agent, AI_PLAYER)

    HalmaGUI(game, agent, AI_PLAYER)

if __name__ == "__main__":
    main()