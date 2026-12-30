"""L18: the rules of a body that runs, jumps and falls. Write the five functions, then play:  py play.py

The level is a list of texts, seen from the side: level[row][column]. "#" is solid ground. Everything else is air, or something that you can walk through.
All places are in cells, and may have decimals. x grows to the right, y grows DOWN. So a speed above 0 means: down.
Your body is a box, WIDE and HIGH. (x, y) is its corner at the top left. So it goes from x to x + WIDE, and from y to y + HIGH.
"""
import math

WIDE, HIGH = 0.7, 0.9   # your body, in cells
GRAVITY = 30            # so much faster (down) in each second
FASTEST = 15            # nobody falls faster than this, in cells per second


def fall(speed: float, seconds: float) -> float:
    """You're in the air. How fast do you move down after this time? speed: how fast it was. Below 0 means: you still go up.

    Gravity makes the speed bigger, by GRAVITY in each second. But it never gets above FASTEST.
    fall(2, 0.1)   gives   5.0
    """
    return min(speed + GRAVITY * seconds, FASTEST)


def cells(start: float, size: float) -> list[int]:
    """Something begins at `start` and is `size` long. Which cells does it touch? Give back a list of whole numbers, from small to big.

    It works in both directions: with x and WIDE you get columns, with y and HIGH you get rows.
    The first one is math.floor(start), the last one is math.floor(start + size), and that one is included.
    cells(3.5, 0.7)   gives   [3, 4]       cells(3.1, 0.7)   gives   [3]
    """
    return list(range(math.floor(start), math.floor(start + size) + 1))


def has_room(level: list[str], x: float, y: float) -> bool:
    """Is there room for your body if its corner is at (x, y)? True or False.

    Look at every cell that you touch. If only one of them is "#", there's no room.
    The level has a wall on the left and on the right: a column that isn't in the level gives False.
    Above and below, it's open: a row that isn't in the level is air. (You can fall out of the level. Then play.py takes you back.)
    """
    for column in cells(x, WIDE):
        if column < 0 or column >= len(level[0]):
            return False
        for row in cells(y, HIGH):
            if 0 <= row < len(level) and level[row][column] == "#":
                return False
    return True


def step(level: list[str], x: float, y: float, dx: float, dy: float) -> tuple[float, float]:
    """You're at (x, y) and want to go dx to the right and dy down. Give back your new x and your new y.

    Two parts: first only sideways. If there's room, do it. Then only down (or up), from the x that you have by then.
    A part without room is left out, and the other one still counts.
    """
    if has_room(level, x + dx, y):
        x = x + dx
    if has_room(level, x, y + dy):
        y = y + dy
    return x, y


def on_ground(level: list[str], x: float, y: float) -> bool:
    """Do you stand on something? True if there would be NO room for you 0.05 lower."""
    return not has_room(level, x, y + 0.05)
