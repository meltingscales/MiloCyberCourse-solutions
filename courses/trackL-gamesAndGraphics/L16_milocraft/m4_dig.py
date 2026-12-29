"""L16, milestone 4: take a block away, and put one down. Write the four functions, then dig (F) and build (E):  py play.py

None of these functions changes the world. They answer questions, and play.py does the rest with your set_block.
"""

Place = tuple[int, int, int]            # (x, y, z): a block, in whole numbers
World = dict[Place, str]                # which block is where
Point3D = tuple[float, float, float]    # (x, y, z): a place in space
Arrow = tuple[float, float, float]      # (x, y, z): how far to go in each of the three directions
WIDE, TALL = 48, 24      # x and z: 0 to 47, y: 0 to 23
HALF, HIGH = 0.3, 1.7    # your body: from the middle to the side, and from the feet to the top of the head
THROUGH = ("air", "water")


def place_in_front(place: Place, side: str, way: Arrow) -> Place:
    """You look at a block, and your ray came in through this side ("x", "y" or "z"), flying in the direction `way` (dx, dy, dz).

    Returns the place on that side: the last one that the ray went through before it met the block.
    Side "x", and dx is above 0: you came from the left, so it's the place with x - 1. If dx is below 0: x + 1. "y" and "z": the same.
    place_in_front((5, 2, 8), "y", (0.1, -0.9, 0.3)) is (5, 3, 8): you look down onto the top, so it's the place above.
    """
    x, y, z = place
    dx, dy, dz = way
    if side == "x":
        return (x - 1 if dx > 0 else x + 1), y, z
    if side == "y":
        return x, (y - 1 if dy > 0 else y + 1), z
    return x, y, (z - 1 if dz > 0 else z + 1)


def dig(world: World, place: Place) -> str | None:
    """What do you get if you dig here? The name of a block, or None if there's nothing to dig.

    Air, "water" and "base" can't be dug: None. "grass" gives you "earth". Everything else gives itself.
    Don't change the world.
    """
    block = world.get(place, "air")
    if block in ("air", "water", "base"):
        return None
    if block == "grass":
        return "earth"
    return block


def inside_you(place: Place, you: Point3D) -> bool:
    """Would a block at this place cover a piece of your body? True or False. It's `overlap` from L6, with three directions.

    The block goes from x to x + 1, from y to y + 1 and from z to z + 1.
    You are at (your_x, your_y, your_z), and go from your_x - HALF to your_x + HALF, from your_y to your_y + HIGH, and from your_z - HALF to your_z + HALF.
    They must overlap in ALL three directions. If they only touch, it's False: you may build right under your feet.
    """
    x, y, z = place
    your_x, your_y, your_z = you
    return (x < your_x + HALF and your_x - HALF < x + 1
            and y < your_y + HIGH and your_y < y + 1
            and z < your_z + HALF and your_z - HALF < z + 1)


def can_build(world: World, place: Place, you: Point3D) -> bool:
    """May a block be put here? True only if the place is in the world (see WIDE and TALL), if there's air or water (see THROUGH), and if it isn't inside of you."""
    x, y, z = place
    if not (0 <= x < WIDE and 0 <= y < TALL and 0 <= z < WIDE):
        return False
    if world.get(place, "air") not in THROUGH:
        return False
    return not inside_you(place, you)
