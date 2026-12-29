"""L16, milestone 3: a body with weight. Write the four functions, then walk and jump:  py play.py

You are a box: 0.6 wide in x and in z, and 1.7 high. (x, y, z) is the point between your feet, and y is the height.
The world is a dictionary {(x, y, z): name of the block}. What isn't in there is air.
"""
import math

Place = tuple[int, int, int]            # (x, y, z): a block, in whole numbers
World = dict[Place, str]                # which block is where
Point3D = tuple[float, float, float]    # (x, y, z): a place in space
Arrow = tuple[float, float, float]      # (x, y, z): how far to go in each of the three directions

WIDE = 48                   # x and z go from 0 to 48
HALF = 0.3                  # from your middle to your side
HIGH = 1.7                  # from your feet to the top of your head
THROUGH = ("air", "water")  # you can be inside of these
JUMP = 7.5                  # blocks per second, up
GRAVITY = 22                # so much slower (or faster down) in each second
FASTEST = -20               # nobody falls faster than this


def is_free(world: World, x: float, y: float, z: float) -> bool:
    """Is there room for you, if your feet are at (x, y, z)? True or False.

    Look at every place that your box touches: from math.floor(x - HALF) to math.floor(x + HALF), the same with z,
    and from math.floor(y) to math.floor(y + HIGH). If one of them has a block that isn't in THROUGH, there's no room.
    You also can't leave the world: not free if a place has x or z below 0, or WIDE or more, or y below 0. (Above, it's open.)
    """
    for block_x in range(math.floor(x - HALF), math.floor(x + HALF) + 1):
        for block_z in range(math.floor(z - HALF), math.floor(z + HALF) + 1):
            if not (0 <= block_x < WIDE and 0 <= block_z < WIDE):
                return False
            for block_y in range(math.floor(y), math.floor(y + HIGH) + 1):
                if block_y < 0 or world.get((block_x, block_y, block_z), "air") not in THROUGH:
                    return False
    return True


def walk(world: World, you: Point3D, way: Arrow) -> Point3D:
    """You're at `you` (x, y, z) and want to go `way` (dx, dy, dz) farther. Returns your new place (x, y, z).

    It's `slide` from L14, with three directions: first try only x, then only y, then only z, each time from where you are by then.
    A part of the step that isn't free is left out, and the others still count.
    """
    x, y, z = you
    dx, dy, dz = way
    if is_free(world, x + dx, y, z):
        x += dx
    if is_free(world, x, y + dy, z):
        y += dy
    if is_free(world, x, y, z + dz):
        z += dz
    return x, y, z


def is_standing(world: World, you: Point3D) -> bool:
    """Is there ground under your feet? True if you could NOT go down by 0.05."""
    x, y, z = you
    return not is_free(world, x, y - 0.05, z)


def new_speed(speed: float, seconds: float, standing: bool, jump: bool) -> float:
    """How fast do you go up now? (Below 0: you fall.) speed: how fast it was. standing and jump: True or False.

    If you stand on something: JUMP if you want to jump, otherwise 0.
    In the air: speed - GRAVITY * seconds, but never below FASTEST. Jumping doesn't help there.
    """
    if standing:
        return JUMP if jump else 0
    return max(speed - GRAVITY * seconds, FASTEST)
