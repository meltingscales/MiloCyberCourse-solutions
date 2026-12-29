"""L5: the rules of falling blocks. Fill in the six functions, then play:  py play.py

The well is a list of rows, from top to bottom. Each row is a list of texts: "" is empty, anything else is a color.
So   well[y][x]   is the cell in row y and column x. Both start at 0, and y grows DOWN.

A shape is a list of cells (x, y) in a small square box. size says how many cells wide and high the box is.
"""

Cell = tuple[int, int]      # (x, y)
Well = list[list[str]]      # rows of texts


def moved(cells: list[Cell], dx: int, dy: int) -> list[Cell]:
    """The same shape, dx columns further right and dy rows further down, as a new list."""
    result = []
    for x, y in cells:
        result.append((x + dx, y + dy))
    return result


def fits(well: Well, cells: list[Cell]) -> bool:
    """Is there room for these cells in the well? They're already moved to their place. True or False.

    Not left of the well, not right of it, not below the floor, and not where a color is.
    ABOVE the well (y smaller than 0) is allowed: a new block may stick out at the top.
    """
    height, width = len(well), len(well[0])
    for x, y in cells:
        if x < 0 or x >= width or y >= height:
            return False
        if y >= 0 and well[y][x] != "":
            return False
    return True


def land(well: Well, cells: list[Cell], color: str) -> None:
    """The block has landed: write its color into the well. This changes the well, and gives nothing back.

    Leave out the cells above the well (y smaller than 0).
    """
    for x, y in cells:
        if y >= 0:
            well[y][x] = color


def clear_rows(well: Well) -> tuple[Well, int]:
    """Take out all full rows. The rows above them fall down, and new empty rows come in at the top.

    Give back two things: the new well (as many rows as before), and how many rows were full.
    """
    width = len(well[0])
    rows = []
    for row in well:
        if "" in row:
            rows.append(row)
    full = len(well) - len(rows)
    empty = []
    for _ in range(full):
        empty.append([""] * width)
    return empty + rows, full


def points(full: int, level: int) -> int:
    """The points for clearing this many rows at once: 0 rows 0, 1 row 100, 2 rows 300, 3 rows 500, 4 rows 800. All that times the level."""
    return [0, 100, 300, 500, 800][full] * level


def turn(cells: list[Cell], size: int) -> list[Cell]:
    """Turn a shape clockwise by a quarter turn, and give back the new list of cells.

    The cell (x, y) moves to (size - 1 - y, x).   turn([(0, 0), (1, 0)], 3)   gives   [(2, 0), (2, 1)]
    """
    turned = []
    for x, y in cells:
        turned.append((size - 1 - y, x))
    return turned
