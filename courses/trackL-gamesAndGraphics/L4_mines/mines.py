"""L4: the rules of the mines game. Fill in the five functions, then play:  py play.py

A cell is a tuple (x, y). x goes from 0 to width - 1, y goes from 0 to height - 1, and y grows DOWN.
mines and opened are sets of cells.
"""
import random

Cell = tuple[int, int]      # (x, y)


def neighbors(x: int, y: int, width: int, height: int) -> list[Cell]:
    """A list with all cells around (x, y): left, right, above, below and at the corners. Not the cell itself, and nothing outside the board.

    In the middle of a board that's 8, at an edge 5, and in a corner 3. The order doesn't matter.
    """
    cells = []
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dx == 0 and dy == 0:
                continue
            if 0 <= x + dx < width and 0 <= y + dy < height:
                cells.append((x + dx, y + dy))
    return cells


def count_mines(mines: set[Cell], x: int, y: int, width: int, height: int) -> int:
    """How many of the cells around (x, y) have a mine? That's the number that the player sees."""
    count = 0
    for cell in neighbors(x, y, width, height):
        if cell in mines:
            count += 1
    return count


def place_mines(width: int, height: int, number: int, first: Cell, rng: random.Random) -> set[Cell]:
    """Give back a set with this many mines, at random places. Never at first: that's the cell of the player's first click.

    rng is a random generator (5q).   rng.sample(cells, number)   picks that many different things from a list.
    """
    cells = []
    for y in range(height):
        for x in range(width):
            if (x, y) != first:
                cells.append((x, y))
    return set(rng.sample(cells, number))


def open_cells(mines: set[Cell], start: Cell, width: int, height: int) -> set[Cell]:
    """The player opens the cell start, which has no mine. Give back a set with all cells that open now.

    start always opens. If a cell has the number 0, then all the cells around it open as well, and so on.
    A cell with another number opens, but the opening doesn't go on from there.
    """
    opened = {start}
    todo = [start]
    while todo:
        x, y = todo.pop()
        if count_mines(mines, x, y, width, height) == 0:
            for cell in neighbors(x, y, width, height):
                if cell not in opened:
                    opened.add(cell)
                    todo.append(cell)
    return opened


def is_won(mines: set[Cell], opened: set[Cell], width: int, height: int) -> bool:
    """True if every cell without a mine is open, and no mine is. Flags don't matter."""
    return len(opened) == width * height - len(mines) and not mines & opened
