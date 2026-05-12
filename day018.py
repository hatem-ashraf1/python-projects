def printBoard(board):
    for row in board:
        print(" | ".join(row))
        print("-"*10)

def check_winner(board, player):
    # check rows
    for row in board:
        if all(cell == player for cell in row):
            return True
    # check columns 
    for col in range(3):
        if all(board[row][col]==player for row in range(3) ):
            return True

    # check diagonals
    if board[0][0] == board[1][1] == board[2][2] == player:
        return True
    if board[0][2] == board[1][1] == board[2][0] == player:
        return True
    return False

board = [[" ", " ", " "] for _ in range(3)]
players = ['X', 'O']
turn = 0
while True:
    printBoard(board)
    player = players[turn]
    row = int(input(f"Player {player} .. enter a row: "))
    col = int(input(f"Player {player} .. enter a column: "))
    if row > 2 or col > 2 or col < 0 or row < 0:
        print("INVALID CELLS! TRY AGAIN :) ")
        continue
    if board[row][col] != " ":
        print("This cell is taken! choose another one!")
        continue
    else:
        board[row][col] = player
    if check_winner(board, player):
        print(f"Player {player} wins! Congrats :) ")
        printBoard(board)
        break
    if all(board[row][col] != " " for row in range(3) for col in range(3)):
        print("DRAAAAAAAAAAW XD")
        break
    turn = (turn+1) % 2