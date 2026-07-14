# declaring no. of ROWS and COLUMNS as constants
ROWS = 6
COLUMNS = 7

# creating board as a 2D list of 6 rows and 7 columns, 0 = empty token space
board = [
    [0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0]
]

# donut dropping into the board
def donut_into_board(board, column, player_id):
    for row in reversed(range(ROWS)): # this loops through bottom row to top row, ROWS = 6 so range(6) = (5 -> 0) (5,4,3,2,1,0)
        if board[row][column] == 0: # 0 = empty token space, finding if there are empty token spaces so donut can go in if column is not full when user clicks on the column.
            board[row][column] = player_id # then the donut can drop and takes up the space
            return True
    return False # if it never finds a "0" ie empty token space in the row then it returns False

# winning
def player_win_check(board, player):
    # check horizontal
    for row in range(ROWS):
        for column in range(COLUMNS - 3): # 7 - 3 = 4, in range(4) loops 0,1,2,3 positions on each row of nested loop
            if board[row][column] == player and board[row][column + 1] == player and board[row][column + 2] == player and board[row][column + 3] == player:
                print(str(player) + " won ")
                return True # 4 in a row horizontally is True, user won
    # check vertical 
    for row in range(ROWS - 3):
        for column in range(COLUMNS):        
            if board[row][column] == player and board[row + 1][column] == player and board[row + 2][column] == player and board[row + 3][column] == player:
                print(str(player) + " won ")
                return True # 4 in a row vertically is True, user won
    # check diagonal (diagonally down from top left to bottom right)
    for row in range(ROWS - 3):
        for column in range(COLUMNS - 3):
            if board[row][column] == player and board[row + 1][column + 1] == player and board[row + 2][column + 2] == player and board[row + 3][column + 3] == player: # checking token from 0,0 position and then token at 1,-1 then 2,-2 then 3,-3
                print(str(player) + " won ")
                return True # 4 in a row diagonally down is True, user won
    # check diagonal (diagonally up from bottom left to top right)
    # need to check 1. rows 5432 then 2. rows 3210 for the max limits down and up of board for diagonal up
    for row in range(3, ROWS): # (3, 6) so 3,4,5 rows looped
        for column in range(COLUMNS - 3):
            if board[row][column] == player and board[row - 1][column + 1] == player and board[row - 2][column + 2] == player and board[row - 3][column + 3] == player:
                print(str(player) + " won ")
                return True # 4 in a row diagonally up is True, user won
    return False

# resetting game 
def reset_board(board):
    # using nested loop to change all positions to 0 (ie empty token spaces) for resetting board for a new game
    for row in range(ROWS):
        for column in range(COLUMNS):
            board[row][column] = 0