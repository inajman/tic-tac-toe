def display_board(board):
    print('Current Board:')
    for row in board:
        print(' | '.join(row))
        print('-' * 9)

def player_input(board, player):
    while True:
        try:
            move = input(f"Player {player}, enter your move (row and column, e.g., '1 2' for row 1, column 2): ")
            row, col = map(int, move.split())
            if row < 0 or row > 2 or col < 0 or col > 2:
                print("Invalid move. Please enter row and column numbers between 0 and 2.")
            elif board[row][col] != ' ':
                print("This cell is already taken. Please choose another cell.")
            else:
                return row, col
        except (ValueError, IndexError):
            print("Invalid input. Please enter valid row and column numbers.")

def check_win(board, player):
    win_conditions = [
        [board[0][0], board[0][1], board[0][2]],
        [board[1][0], board[1][1], board[1][2]],
        [board[2][0], board[2][1], board[2][2]],
        [board[0][0], board[1][0], board[2][0]],
        [board[0][1], board[1][1], board[2][1]],
        [board[0][2], board[1][2], board[2][2]],
        [board[0][0], board[1][1], board[2][2]],
        [board[0][2], board[1][1], board[2][0]],
    ]

    return [player, player, player] in win_conditions

def check_tie(board):
    return all(cell != ' ' for row in board for cell in row)

def play():
    board = [[' ' for _ in range(3)] for _ in range(3)]
    current_player = 'X'

    while True:
        display_board(board)
        row, col = player_input(board, current_player)
        board[row][col] = current_player

        if check_win(board, current_player):
            display_board(board)
            print(f"Congratulations Player {current_player}! You've won!")
            break

        if check_tie(board):
            display_board(board)
            print("It's a tie!")
            break

        current_player = 'O' if current_player == 'X' else 'X'

if __name__ == "__main__":
    play()
