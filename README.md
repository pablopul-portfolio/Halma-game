# Halma AI – Minimax Agent with Alpha-Beta Pruning

This project implements a fully playable **Halma game** with a graphical interface and an AI opponent based on **Minimax search with Alpha-Beta pruning**. The goal is to provide both a functional game and a simple game-playing agent.

Halma is a strategy board game where players compete to move all their pieces from their starting corner to the opposite side of the board.


## Features

- Fully playable Halma game using **Tkinter GUI**
- Two-player mode (human vs AI)
- Legal move generation including:
  - Adjacent moves
  - Multi-jump moves (recursive jumping)
- Game rules enforced:
  - Forward movement restriction inside starting camp
  - Goal camp detection
- Win condition detection
- Turn-based system with visual feedback
- Turn timer (10 seconds per turn) — automatic turn skip if time runs out

## AI Agent

The AI player is implemented using:

### Minimax Search
- Depth-limited game tree exploration (default depth: 2)
- Alternating MAX / MIN decision layers
- Evaluates future game states recursively

### Alpha-Beta Pruning
- Optimizes search by pruning irrelevant branches
- Reduces number of evaluated game states
- Allows deeper search within time constraints

### Heuristic Evaluation Function
The evaluation based on:

- Distance of each piece to the goal area
- Reward for pieces inside the target camp
- Penalty for being far from the goal

This produces a numeric score representing board “goodness”.


## Project Structure
```
Halma.py
│
├── HalmaGame # Core game logic
│ ├── board representation
│ ├── move generation
│ ├── rule validation
│ └── win conditions
│
├── HalmaGUI # Tkinter interface
│ ├── rendering board
│ ├── user input handling
│ └── AI integration
│
├── HalmaAgent # AI player
│ ├── minimax search
│ ├── alpha-beta pruning
│ ├── evaluation function
│ └── move selection
```

## How to run it

```bash
python Halma.py
