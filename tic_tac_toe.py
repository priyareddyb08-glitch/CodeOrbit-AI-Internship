"""
Tic-Tac-Toe with Simple AI
The human player is X and the computer is O.
The computer uses Minimax to choose its moves.
Run: python tic_tac_toe.py
"""

HUMAN = "X"
COMPUTER = "O"
EMPTY = " "


def print_board(board):
    print()
    for row in range(3):
        print(" " + " | ".join(board[row * 3:(row + 1) * 3]))
        if row < 2:
            print("---+---+---")
    print()


def get_winner(board):
    winning_lines = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
        (0, 4, 8), (2, 4, 6)              # diagonals
    ]

    for a, b, c in winning_lines:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None


def is_draw(board):
    return get_winner(board) is None and EMPTY not in board


def minimax(board, is_maximizing):
    winner = get_winner(board)

    if winner == COMPUTER:
        return 1
    if winner == HUMAN:
        return -1
    if is_draw(board):
        return 0

    if is_maximizing:
        best_score = -float("inf")
        for index in range(9):
            if board[index] == EMPTY:
                board[index] = COMPUTER
                score = minimax(board, False)
                board[index] = EMPTY
                best_score = max(best_score, score)
        return best_score
    else:
        best_score = float("inf")
        for index in range(9):
            if board[index] == EMPTY:
                board[index] = HUMAN
                score = minimax(board, True)
                board[index] = EMPTY
                best_score = min(best_score, score)
        return best_score


def computer_move(board):
    best_score = -float("inf")
    best_move = None

    for index in range(9):
        if board[index] == EMPTY:
            board[index] = COMPUTER
            score = minimax(board, False)
            board[index] = EMPTY

            if score > best_score:
                best_score = score
                best_move = index

    return best_move


def main():
    board = [EMPTY] * 9
    print("Tic-Tac-Toe: You are X and the computer is O.")
    print("Choose a position from 1 to 9 as shown below:")
    print_board([str(i) for i in range(1, 10)])

    while True:
        print_board(board)

        # Human move with input validation
        try:
            position = int(input("Choose a position (1-9): ")) - 1
        except ValueError:
            print("Please enter a number from 1 to 9.")
            continue

        if position < 0 or position > 8 or board[position] != EMPTY:
            print("That position is unavailable. Try again.")
            continue

        board[position] = HUMAN

        if get_winner(board) == HUMAN:
            print_board(board)
            print("Congratulations! You win!")
            break
        if is_draw(board):
            print_board(board)
            print("The game is a draw.")
            break

        # Computer move
        move = computer_move(board)
        if move is not None:
            board[move] = COMPUTER
            print(f"Computer chose position {move + 1}.")

        if get_winner(board) == COMPUTER:
            print_board(board)
            print("Computer wins. Better luck next time!")
            break
        if is_draw(board):
            print_board(board)
            print("The game is a draw.")
            break


if __name__ == "__main__":
    main()
