"""L13: walk along a ray of sight until it hits a wall. Write the five functions.

The maze is a list of texts, seen from above: "." is floor, everything else is a wall. maze[row][column] is one cell, 1 wide and 1 long.
x grows to the right, y grows DOWN. So the place (2.5, 1.2) is in column 2 of row 1. Angles are in degrees.
"""
import math


def is_wall(maze: list[str], x: float, y: float) -> bool:
    """Is there a wall at the place (x, y)? x and y may have decimals. Everything outside of the map counts as wall, too."""
    column, row = math.floor(x), math.floor(y)
    if row < 0 or row >= len(maze) or column < 0 or column >= len(maze[row]):
        return True
    return maze[row][column] != "."


def to_next_line(position: float, direction: float) -> float:
    """How far do you fly until the next grid line, in ONE of the two directions (only x, or only y)?

    position: where you are. direction: how much the position changes while you fly 1. The grid lines are at the whole numbers.
    direction above 0: the next line is floor(position) + 1. Below 0: it's floor(position). The answer is the way to it, divided by direction.
    direction 0: you never get there: math.inf.
    to_next_line(2.25, 0.5) is 1.5, because it's 0.75 to line 3, and you only do 0.5 of that per step.
    """
    if direction == 0:
        return math.inf
    if direction > 0:
        return (math.floor(position) + 1 - position) / direction
    return (math.floor(position) - position) / direction


def cast(maze: list[str], x: float, y: float, dx: float, dy: float) -> tuple[float, str]:
    """Fly from (x, y) in the direction (dx, dy), which has length 1, until you're in a wall. Returns (distance, side).

    side is "x" if the last line you crossed was one of the x lines (they stand upright on the map), else "y".

    1. column and row: the cell where you start. next_x and next_y: how far to the next x line and y line (to_next_line).
    2. Which one is nearer? Fly there: that's the distance now. You enter the next cell: column (or row) + 1 or - 1.
       The next line of that kind is 1 / abs(dx) (or 1 / abs(dy)) farther.
    3. Is the new cell a wall? Then you're done. If not, go back to 2.
    """
    column, row = math.floor(x), math.floor(y)
    next_x, next_y = to_next_line(x, dx), to_next_line(y, dy)
    while True:
        if next_x < next_y:
            distance, side = next_x, "x"
            column += 1 if dx > 0 else -1
            next_x += 1 / abs(dx)
        else:
            distance, side = next_y, "y"
            row += 1 if dy > 0 else -1
            next_y += 1 / abs(dy)
        if is_wall(maze, column, row):
            return distance, side


def straighten(distance: float, angle: float) -> float:
    """Against the fisheye: how far is the wall AHEAD of you? angle: how far the ray is turned away from the middle of the screen.

    distance times the cosine of the angle. In the middle (angle 0), nothing changes.
    """
    return distance * math.cos(math.radians(angle))


def wall_height(ahead: float, zoom: float) -> int:
    """How many pixels high does the wall look, if it's this far ahead? zoom / ahead, as a whole number (round). ahead is never 0."""
    return round(zoom / ahead)
