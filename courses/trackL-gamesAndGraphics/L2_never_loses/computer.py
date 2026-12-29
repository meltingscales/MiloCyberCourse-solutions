"""L2: the computer plays tic-tac-toe. Fill in the four functions, then play:  py play.py

This file uses your functions from L1, so L1 has to be finished. The board is the same as there: a list with nine texts.
me is the player that the function thinks for, "X" or "O".
"""
import random
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "L1_tic_tac_toe"))    # GIVEN: so that Python finds your file from L1
from tictactoe import free_squares, is_draw, other, winner  # noqa: E402

Board = list[str]       # the nine squares, as in L1


def winning_square(board: Board, player: str) -> int | None:
    """Is there a square where this player wins at once? Give back its number, or None if there isn't one.

    If there are several, give back the smallest number. Afterwards, the board has to be the same as before.
    """
    for square in free_squares(board):
        board[square] = player
        won = winner(board) == player
        board[square] = " "
        if won:
            return square
    return None


def quick_move(board: Board, me: str, rng: random.Random) -> int:
    """A player that looks only one move ahead. Give back the number of a square:

    1. If I can win at once: there.   2. If the other one could win at once: there, to block.
    3. Otherwise: any free square, by chance:   rng.choice(free_squares(board))
    """
    for player in (me, other(me)):
        square = winning_square(board, player)
        if square is not None:
            return square
    return rng.choice(free_squares(board))


def value(board: Board, player: str, me: str) -> int:
    """How does this game end for me, if both sides play as well as they can from now on? player is the one whose turn it is.

    1: I win.   0: a draw.   -1: I lose.   Afterwards, the board has to be the same as before.
    """
    if winner(board) == me:
        return 1
    if winner(board) == other(me):
        return -1
    if is_draw(board):
        return 0
    answers = []
    for square in free_squares(board):
        board[square] = player
        answers.append(value(board, other(player), me))
        board[square] = " "
    if player == me:
        return max(answers)
    return min(answers)


def best_move(board: Board, me: str) -> int:
    """It's my turn. Give back the square with the best value for me. If several are equally good: the smallest number."""
    best, best_value = 0, -2
    for square in free_squares(board):
        board[square] = me
        answer = value(board, other(me), me)
        board[square] = " "
        if answer > best_value:
            best, best_value = square, answer
    return best
