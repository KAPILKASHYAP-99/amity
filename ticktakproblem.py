# Tic Tac Toe Game in Python

# Function to print the board
def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

# Function to check for a winner
def check_winner(board, player):
    # Check rows
    for row in board:
        if all(cell == player for cell in row):
            return True
    # Check columns
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    # Check diagonals
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2-i] == player for i in range(3)):
        return True
    return False

# Function to check if board is full
def is_full(board):
    return all(cell != " " for row in board for cell in row)

# Main game loop
def play_game():
    board = [[" " for _ in range(3)] for _ in range(3)]
    players = ["X", "O"]
    turn = 0

    print("Welcome to Tic Tac Toe!")
    print_board(board)

    while True:
        player = players[turn % 2]
        print(f"\nPlayer {player}'s turn.")

        # Get valid input
        while True:
            try:
                row = int(input("Enter row (0-2): "))
                col = int(input("Enter col (0-2): "))
                if board[row][col] == " ":
                    board[row][col] = player
                    break
                else:
                    print("Cell already taken, try again.")
            except (ValueError, IndexError):
                print("Invalid input, try again (row and col between 0–2).")

        print_board(board)

        # Check winner
        if check_winner(board, player):
            print(f"\n🎉 Player {player} wins!")
            break

        # Check tie
        if is_full(board):
            print("\nIt's a tie!")
            break

        turn += 1

# Run the game
play_game()
