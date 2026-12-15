"""
Tic Tac Toe Player
"""

import math
import copy

# variables to represent possible moves of the board.

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]] 


def player(board):
    """
    Returns player who has the next turn on a board.
    """

    # X always first in initial game state

# count number of X's and O's on the board
    count_x = sum(row.count(X) for row in board)    
    count_o = sum(row.count(O) for row in board)


    if count_x == count_o:
        return X
    else:
        return O
    

def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """

# Create empty set to store all available moves
# i represents row index, j represents column index
# Iterate  through each cell in the 3x3 board

    possible_actions = set()
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                possible_actions.add((i, j)) 
    return possible_actions


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """

    # check if cell is empty
    row, col = action
    if board[row][col] != EMPTY:
        raise Exception("Invalid action")
    

    # deep copy of the board to avoid mutating the original board
    new_board = copy.deepcopy(board)  

    # Add new symbol to the board
    current_player = player(board)  # gets X or O
    new_board[row][col] = current_player   # adds the action to the board then returns new board
    return new_board



def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    # check rows   (0,0),(0,1),(0,2)  (1,0),(1,1),(1,2)  (2,0),(2,1),(2,2)
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != EMPTY:
            return board[i][0]
    

    # check columns   (0,0),(1,0),(2,0)  (0,1),(1,1),(2,1)  (0,2),(1,2),(2,2)
    for i in range(3):
        if board[0][i] == board[1][i] == board[2][i] != EMPTY:
            return board[0][i]


    # check diagonals  (0,0),(1,1),(2,2) 
    if board[0][0] == board[1][1] == board[2][2] != EMPTY:
        return board[0][0]

    # check diagonals  (0,2),(1,1),(2,0)
    if board[0][2] == board[1][1] == board[2][0] != EMPTY:
        return board[0][2]

    # no winner
    return None

    #check diagonals  (0,2),(1,1),(2,0)

    for i in range(3):
        if board[0][2] == board[1][1] == board[2][0] != EMPTY:
            return board[0][2]
     
    # no winner
    return None
    

def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
   # Game is over when someone has won, or all cells have been filled (draw)
   # Should return false when game is in progress

    if winner(board) is not None:
        return True
    
    for row in board:
        if EMPTY in row:
            return False
        
    return True
                                                


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    winner_player = winner(board)
    if winner_player == X:
        return 1
    elif winner_player == O:
        return -1
    else:
        return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    # If board is terminal, no moves available
    if terminal(board):
        return None

    def max_value(state):
        # X's turn - try to maximize utility
        if terminal(state):
            return utility(state)
        v = -math.inf
        for action in actions(state):
            v = max(v, min_value(result(state, action)))
        return v

    def min_value(state):
        # O's turn - try to minimize utility
        if terminal(state):
            return utility(state)
        v = math.inf
        for action in actions(state):
            v = min(v, max_value(result(state, action)))
        return v

    current = player(board)

    if current == X:
        # X's turn - pick action with highest utility
        best_val = -math.inf
        best_action = None
        for action in actions(board):
            val = min_value(result(board, action))
            if val > best_val:
                best_val = val
                best_action = action
        return best_action
    else:
        # O's turn - pick action with lowest utility
        best_val = math.inf
        best_action = None
        for action in actions(board):
            val = max_value(result(board, action))
            if val < best_val:
                best_val = val
                best_action = action
        return best_action
    if terminal(board):
        return None
    