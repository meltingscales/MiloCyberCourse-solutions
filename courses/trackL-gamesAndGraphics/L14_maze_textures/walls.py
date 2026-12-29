"""L14: pictures on the walls, a way to walk along them, and things that stand around. Write the five functions.

The maze and the angles are as in L13: "." is floor, y grows down, angle 0 looks to the right (+x), 90 looks down the map (+y).
"""
import math


def wall_u(x: float, y: float, side: str, dx: float, dy: float) -> float:
    """The ray hit the wall at (x, y). How far from the left edge of the wall's picture is that (0.0 to 1.0)?

    side "x": the wall stands along y, so it's the decimals of y (y % 1). side "y": it's the decimals of x.
    Then the picture would be mirrored on two of the four sides of a block. So take 1 minus that number
    if side is "x" and dx is below 0, and if side is "y" and dy is above 0.
    """
    if side == "x":
        u = y % 1
        return 1 - u if dx < 0 else u
    u = x % 1
    return 1 - u if dy > 0 else u


def brightness(ahead: float) -> float:
    """Farther is darker: 1 - ahead / 12, but never below 0.15."""
    return max(1 - ahead / 12, 0.15)


def slide(maze: list[str], x: float, y: float, step_x: float, step_y: float) -> tuple[float, float]:
    """You're at (x, y) and want to go (step_x, step_y) farther. Returns your new place (x, y).

    Try the two directions one after the other: first only x. If there's room (see `room`), take it.
    Then only y, from where you are now. So at a wall, you still get the half of the step that goes along it.
    """
    if room(maze, x + step_x, y):
        x += step_x
    if room(maze, x, y + step_y):
        y += step_y
    return x, y


def place(x: float, y: float, view: float, thing_x: float, thing_y: float) -> tuple[float, float]:
    """You stand at (x, y) and look in the direction `view`. Where is the thing, seen from you? Returns (ahead, right).

    Take the way from you to the thing: way_x = thing_x - x, way_y = thing_y - y.
    ahead = way_x * cos(view) + way_y * sin(view)       below 0: it's behind you
    right = way_y * cos(view) - way_x * sin(view)       below 0: it's on your left
    """
    cos, sin = math.cos(math.radians(view)), math.sin(math.radians(view))
    way_x, way_y = thing_x - x, thing_y - y
    return way_x * cos + way_y * sin, way_y * cos - way_x * sin


def seen_columns(first: int, last: int, ahead: float, walls: list[float]) -> list[int]:
    """In which columns of the screen do you see the thing? Returns a list of column numbers, from small to big.

    The thing would cover the columns `first` to `last` (both included), but they may lie outside of the screen.
    walls[c] says how far ahead the wall in column c is; there's one number for each column of the screen.
    You see the thing in a column if it's nearer than the wall there. A thing with `ahead` below 0.1 is behind you: no columns at all.
    """
    if ahead < 0.1:
        return []
    columns = []
    for column in range(max(first, 0), min(last, len(walls) - 1) + 1):
        if ahead < walls[column]:
            columns.append(column)
    return columns


# ---------------- given ----------------
def room(maze: list[str], x: float, y: float, body: float = 0.2) -> bool:
    """GIVEN. Is there room for you at (x, y)? You're not a point: all four corners of a small square around you must be on the floor."""
    for corner_x in (x - body, x + body):
        for corner_y in (y - body, y + body):
            if maze[math.floor(corner_y)][math.floor(corner_x)] != ".":
                return False
    return True
