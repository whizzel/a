# Experiment No. 7: 8-Queens Problem using Backtracking

N = 8


def print_board(board):
    """Print the chessboard with queens."""
    for row in board:
        print(" ".join("Q" if cell else "." for cell in row))
    print()


def is_safe(board, row, col):
    """Check whether a queen can be placed at board[row][col]."""
    # Check the same row on the left.
    for i in range(col):
        if board[row][i]:
            return False

    # Check the upper-left diagonal.
    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j]:
            return False
        i -= 1
        j -= 1

    # Check the lower-left diagonal.
    i, j = row, col
    while i < N and j >= 0:
        if board[i][j]:
            return False
        i += 1
        j -= 1

    return True


def solve_queens(board, col):
    """Place queens column by column using backtracking."""
    if col >= N:
        return True

    for row in range(N):
        if is_safe(board, row, col):
            board[row][col] = 1
            if solve_queens(board, col + 1):
                return True
            board[row][col] = 0  # Backtrack

    return False


board = [[0 for _ in range(N)] for _ in range(N)]
if solve_queens(board, 0):
    print("Solution Found:\n")
    print_board(board)
else:
    print("No solution exists.")
