"""L21: hills out of one number. Write the six functions, then look at them:  py play.py

Heights are counted in blocks, from the bottom up. A "post" is a place with a random height, and there's one post for every `gap` blocks.
The world, seen from the side, is a dictionary: world[(3, 5)] is the name of the block in column 3, with 5 blocks below it.
A place that isn't in the dictionary is air.
"""
import random

Place = tuple[int, int]     # (x, y): the column, and how many blocks are below it
World = dict[Place, str]    # which block is where

SNOW = 12                   # ground that's this high, or higher, has snow on top


def posts(seed: int, many: int, low: float, high: float) -> list[float]:
    """Random heights for the posts: a list with `many` numbers between low and high.

    Make ONE generator with random.Random(seed), and ask it `many` times for rng.uniform(low, high).
    The same seed must always give the same list.
    """
    rng = random.Random(seed)
    heights = []
    for _ in range(many):
        heights.append(rng.uniform(low, high))
    return heights


def mix(a: float, b: float, part: float) -> float:
    """On the way from a to b: which number do you have after this part of the way? 0 is at the start, 0.5 in the middle, 1 at the end.

    b gets the weight `part`, and a gets the rest, 1 - part.
    mix(10, 20, 0.25)   gives   12.5
    """
    return a * (1 - part) + b * part


def hill(heights: list[float], x: int, gap: int) -> int:
    """How many blocks high is the ground in column x? A whole number.

    heights are the posts: number 0 stands at column 0, number 1 at column gap, number 2 at column 2 * gap, and so on.
    Find the post on the left (x // gap) and the one after it. Which part of the way is x between them? (x % gap / gap)
    Mix the two, and cut off the decimals with int.
    """
    left = x // gap
    part = x % gap / gap
    return int(mix(heights[left], heights[left + 1], part))


def map_height(table: list[list[float]], x: int, y: int, gap: int) -> float:
    """The same for a map that you see from above: how high is it at (x, y)? With decimals this time.

    table[row][column] are the posts, and there are `gap` places from one to the next, in both directions. x chooses the column, y the row.
    Mix the two posts above you (top), then the two below you (bottom), both with the part of x. Then mix top and bottom with the part of y.
    """
    column, right = x // gap, x % gap / gap
    row, down = y // gap, y % gap / gap
    top = mix(table[row][column], table[row][column + 1], right)
    bottom = mix(table[row + 1][column], table[row + 1][column + 1], right)
    return mix(top, bottom, down)


def layers(height: int) -> list[str]:
    """What is one column of ground made of? A list with `height` names, from the bottom to the top. (height is at least 3.)

    The highest is "grass", or "snow" if height is SNOW or more. The one under it is "soil". All the others, below them, are "rock".
    layers(5)   gives   ["rock", "rock", "rock", "soil", "grass"]
    """
    top = "grass"
    if height >= SNOW:
        top = "snow"
    return ["rock"] * (height - 2) + ["soil", top]


def put(world: World, place: Place, name: str) -> str:
    """Put a block at this place, and give back the name of what was there before ("air" if there was nothing).

    Air is never stored. So if name is "air", take the place OUT of the dictionary. Perhaps it isn't in there at all: that's fine, too.
    """
    before = world.get(place, "air")
    if name == "air":
        world.pop(place, None)
    else:
        world[place] = name
    return before


# ---------------- given ----------------
def build(heights: list[float], columns: int, gap: int) -> World:
    """GIVEN: the whole world, column by column. It puts each name of your `layers` at its place."""
    world: World = {}
    for x in range(columns):
        names = layers(hill(heights, x, gap))
        for y in range(len(names)):
            world[(x, y)] = names[y]
    return world


def table_of(numbers: list[float], columns: int) -> list[list[float]]:
    """GIVEN: cut one long list into rows. table_of([1, 2, 3, 4, 5, 6], 3) is [[1, 2, 3], [4, 5, 6]]."""
    return [numbers[start:start + columns] for start in range(0, len(numbers), columns)]
