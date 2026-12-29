"""L1: the rules of tic-tac-toe. Fill in the five functions, then play:  py play.py

The board is a list with nine texts, one for each square. Each text is "X", "O" or " " (a space: free).
These are the numbers of the squares:

     0 | 1 | 2
    ---+---+---
     3 | 4 | 5
    ---+---+---
     6 | 7 | 8
"""

Board = list[str]               # the nine squares
Line = tuple[int, int, int]     # the numbers of three squares


def other(player: str) -> str:
    """GIVEN. Who comes after this player?"""
    return "O" if player == "X" else "X"


def free_squares(board: Board) -> list[int]:
    """Give back a list with the numbers of all free squares, from small to big.

    ["X", " ", " ",  "O", "O", "X",  " ", "X", "O"]   gives   [1, 2, 6]
    """
    free = []
    for square in range(9):
        if board[square] == " ":
            free.append(square)
    return free


def is_legal(board: Board, square: int) -> bool:
    """May somebody play on this square? Give back True or False.

    True only if the number is on the board (0 to 8), and the square is free. A number like 9 or -1 gives False, not an error.
    """
    if square < 0 or square > 8:
        return False
    return board[square] == " "


def all_lines() -> list[Line]:
    """Give back a list with the 8 lines that win. Each line is a tuple with three numbers, like (0, 1, 2) for the top row.

    3 rows, 3 columns and 2 diagonals. The order doesn't matter.
    """
    lines = [(0, 4, 8), (2, 4, 6)]
    for n in range(3):
        lines.append((3 * n, 3 * n + 1, 3 * n + 2))
        lines.append((n, n + 3, n + 6))
    return lines


def winner(board: Board) -> str | None:
    """Who has three in a line? Give back "X" or "O", or None if nobody has."""
    for a, b, c in all_lines():
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None


def is_draw(board: Board) -> bool:
    """Is it over without a winner? True if no square is free AND nobody has won. Otherwise False."""
    return not free_squares(board) and winner(board) is None
