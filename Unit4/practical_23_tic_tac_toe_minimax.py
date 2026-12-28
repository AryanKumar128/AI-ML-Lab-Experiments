"""Practical 23: Tic-Tac-Toe AI using the Minimax algorithm."""

HUMAN = "X"
AI = "O"


def print_board(board):
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i + 3]))
        if i < 6:
            print("--+---+--")


def winner(board):
    lines = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]
    for a, b, c in lines:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]
    return None


def minimax(board, maximizing):
    result = winner(board)
    if result == AI:
        return 1
    if result == HUMAN:
        return -1
    if " " not in board:
        return 0

    if maximizing:
        best = -float("inf")
        for i in range(9):
            if board[i] == " ":
                board[i] = AI
                best = max(best, minimax(board, False))
                board[i] = " "
        return best
    best = float("inf")
    for i in range(9):
        if board[i] == " ":
            board[i] = HUMAN
            best = min(best, minimax(board, True))
            board[i] = " "
    return best


def best_move(board):
    best_score = -float("inf")
    move = None
    for i in range(9):
        if board[i] == " ":
            board[i] = AI
            score = minimax(board, False)
            board[i] = " "
            if score > best_score:
                best_score, move = score, i
    return move


def main():
    board = [" "] * 9
    print("TIC-TAC-TOE: You are X, computer is O.")
    print("Choose a position from 1 to 9:")
    print("1 | 2 | 3\n--+---+--\n4 | 5 | 6\n--+---+--\n7 | 8 | 9")
    while True:
        try:
            position = int(input("\nYour move (1-9): ")) - 1
        except ValueError:
            print("Please enter a number from 1 to 9.")
            continue
        if position not in range(9) or board[position] != " ":
            print("Invalid or occupied position.")
            continue
        board[position] = HUMAN
        if winner(board) or " " not in board:
            break
        move = best_move(board)
        board[move] = AI
        print("\nComputer's move:")
        print_board(board)
        if winner(board) or " " not in board:
            break
    print("\nFinal board:")
    print_board(board)
    result = winner(board)
    print("You win!" if result == HUMAN else "Computer wins!" if result == AI else "It's a draw!")


if __name__ == "__main__":
    main()
