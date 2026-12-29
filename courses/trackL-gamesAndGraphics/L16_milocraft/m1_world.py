"""L16, milestone 1: a world out of one number. Write the five functions, then look at it:  py play.py

A place is a tuple (x, y, z): x and z say where on the map, and y is the HEIGHT. (0, 0, 0) is a corner at the very bottom.
The world is a dictionary: world[(3, 5, 7)] is "grass". A place that isn't in the dictionary is air.
"""
import random

Place = tuple[int, int, int]    # (x, y, z): a block, in whole numbers
World = dict[Place, str]        # which block is where

WIDE = 48   # x and z go from 0 to 47
TALL = 24   # y goes from 0 to 23
CELL = 8    # one corner with a random height for every 8 blocks
BEACH = 7   # ground that's this low, or lower, is a beach


def corner_heights(seed: int, many: int) -> list[list[float]]:
    """Random heights for the corners: a list with `many` rows, and `many` numbers in each row.

    Make ONE generator with random.Random(seed), and ask it for rng.uniform(4, 14) each time. First the whole first row, then the second one, and so on.
    The same seed must always give the same numbers.
    """
    rng = random.Random(seed)
    rows = []
    for _ in range(many):
        row = []
        for _ in range(many):
            row.append(rng.uniform(4, 14))
        rows.append(row)
    return rows


def height_at(corners: list[list[float]], x: int, z: int) -> int:
    """How many blocks high is the ground at (x, z)? A whole number (int), mixed from the four corners around this place.

    column = x // CELL and right = x % CELL / CELL (from 0.0 to 0.99): how far you are on the way to the next corner. row and down: the same with z.
    top    = corners[row][column]     mixed with the corner to its right:   first * (1 - right) + second * right
    bottom = corners[row + 1][column] mixed with the corner to its right, in the same way
    Then mix top and bottom with `down`, and cut off the decimals with int.
    """
    column, right = x // CELL, x % CELL / CELL
    row, down = z // CELL, z % CELL / CELL
    top = corners[row][column] * (1 - right) + corners[row][column + 1] * right
    bottom = corners[row + 1][column] * (1 - right) + corners[row + 1][column + 1] * right
    return int(top * (1 - down) + bottom * down)


def column(height: int) -> list[str]:
    """The blocks of one column of ground, from the bottom to the top: a list with `height` names (height is at least 4).

    The lowest is "base". The highest is "grass", and the two under it are "earth". Everything between is "stone".
    If height is BEACH or less, the highest three are all "sand".
    column(6) is ["base", "stone", "stone", "sand", "sand", "sand"].
    """
    blocks = ["base"] + ["stone"] * (height - 4)
    if height <= BEACH:
        return blocks + ["sand", "sand", "sand"]
    return blocks + ["earth", "earth", "grass"]


def tree(x: int, y: int, z: int) -> dict[Place, str]:
    """The blocks of a tree that stands at (x, y, z): a dictionary {place: "trunk" or "leaves"}, with 22 places.

    trunk:  4 blocks, one above the other, from y to y + 3.
    leaves: at the heights y + 3 and y + 4, all 9 places from x - 1 to x + 1 and from z - 1 to z + 1. But the trunk stays trunk.
            And one more on the very top, above the middle, at y + 5.
    """
    blocks = {}
    for up in (3, 4):
        for dx in (-1, 0, 1):
            for dz in (-1, 0, 1):
                blocks[(x + dx, y + up, z + dz)] = "leaves"
    blocks[(x, y + 5, z)] = "leaves"
    for up in range(4):
        blocks[(x, y + up, z)] = "trunk"
    return blocks


def set_block(world: World, place: Place, block: str) -> bool:
    """Put a block at this place, whatever was there. Every change of the world goes through this function.

    Outside of the world (see WIDE and TALL): change nothing, and return False. Otherwise return True.
    "air" isn't stored: take the place OUT of the dictionary. (It may not be in there at all. That's fine, too.)
    """
    x, y, z = place
    if not (0 <= x < WIDE and 0 <= y < TALL and 0 <= z < WIDE):
        return False
    if block == "air":
        world.pop(place, None)
    else:
        world[place] = block
    return True
