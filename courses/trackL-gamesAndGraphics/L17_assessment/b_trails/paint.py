"""L17, version B, part 2: two functions for the drawing of Trails. Fill them in, then look at the game:  py play.py

A place is a tuple (x, y), as in trails.py.
"""

Place = tuple[int, int]         # (x, y)


def between(start: Place, end: Place, part: float) -> tuple[float, float]:
    """A place between two others, so that the drivers glide and don't jump. part says how far you are from the start (0.0) to the end (1.0).

    Both numbers go the same share of the way: between((2, 8), (6, 6), 0.25) is (3.0, 7.5). Don't round.
    """
    return start[0] + (end[0] - start[0]) * part, start[1] + (end[1] - start[1]) * part


def headlight(place: Place, step: tuple[int, int], blocked: set[Place], width: int, height: int) -> list[Place]:
    """The driver at `place` looks in the direction `step`, for example (1, 0), and has a headlight. Which places does it light up?

    It's a ray, as in L13, but it walks from place to place: start at the driver, and go one `step` at a time.
    Give back a list of the places that you come through, the nearest one first. The place of the driver isn't in it.
    Stop in front of the first place that is in `blocked` (a set of places), or that isn't on the field: that one isn't in the list either.
    The field is `width` places wide and `height` places high.
    """
    x, y = place
    lit = []
    while True:
        x, y = x + step[0], y + step[1]
        if not (0 <= x < width and 0 <= y < height) or (x, y) in blocked:
            return lit
        lit.append((x, y))
