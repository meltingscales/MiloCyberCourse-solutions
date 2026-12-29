"""L16, milestone 2: from the map into the world. Write the four functions, then look around:  py play.py

A direction is a tuple (dx, dy, dz): how much x, y and z change while you fly 1. y is the height.
The world is a dictionary {(x, y, z): name of the block}. What isn't in there is air.
"""
import math

Place = tuple[int, int, int]            # (x, y, z): a block, in whole numbers
World = dict[Place, str]                # which block is where
Point3D = tuple[float, float, float]    # (x, y, z): a place in space
Arrow = tuple[float, float, float]      # (x, y, z): how far to go in each of the three directions
UV = tuple[float, float]                # (u, v): a place in a picture, as in L9


def direction(view: float, tilt: float) -> Arrow:
    """In which direction do you look? An arrow of length 1. Both angles are in degrees.

    view: 0 looks along x, 90 looks along z. tilt: 0 looks straight ahead, 90 straight up, -90 straight down.
    dy = sin(tilt). What's left for the ground is cos(tilt), so dx = cos(view) * cos(tilt) and dz = sin(view) * cos(tilt).
    """
    view, tilt = math.radians(view), math.radians(tilt)
    return math.cos(view) * math.cos(tilt), math.sin(tilt), math.sin(view) * math.cos(tilt)


def cast(world: World, eye: Point3D, way: Arrow, far: float) -> tuple[Place, str, float] | None:
    """Fly from the eye in the direction `way`, until you meet a block. Returns (place, side, distance), or None if there's nothing up to `far`.

    It's `cast` from L13, with one more kind of line. side is "x", "y" or "z": which kind of line did you cross last?
    1. x, y, z: the place where you start (math.floor of the eye). next_x, next_y, next_z: how far to the next line of each kind (to_next_line).
    2. The smallest of the three is the distance now. Go one place on in that direction (+ 1 or - 1),
       and the next line of that kind is 1 / abs(dx) farther (or dy, or dz).
    3. If the distance is more than far: None. If the new place is in the world: done. If not, go back to 2.
    The place where you start doesn't count, even if there's a block. (dx, dy, dz) may have any length, but it's never (0, 0, 0).
    """
    x, y, z = math.floor(eye[0]), math.floor(eye[1]), math.floor(eye[2])
    dx, dy, dz = way
    next_x, next_y, next_z = to_next_line(eye[0], dx), to_next_line(eye[1], dy), to_next_line(eye[2], dz)
    while True:
        if next_x <= next_y and next_x <= next_z:
            distance, side = next_x, "x"
            x += 1 if dx > 0 else -1
            next_x += 1 / abs(dx)
        elif next_y <= next_z:
            distance, side = next_y, "y"
            y += 1 if dy > 0 else -1
            next_y += 1 / abs(dy)
        else:
            distance, side = next_z, "z"
            z += 1 if dz > 0 else -1
            next_z += 1 / abs(dz)
        if distance > far:
            return None
        if (x, y, z) in world:
            return (x, y, z), side, distance


def face_uv(point: Point3D, side: str) -> UV:
    """The ray hit a block at this point (x, y, z), on this side. Where in the block's picture is that? Returns (u, v), as in L9 and L14.

    On the sides "x" and "z", the picture stands upright: v = 1 - y % 1, because v grows DOWN and y grows up.
        u is z % 1 for the side "x", and x % 1 for the side "z".
    On the side "y" (top or bottom), the picture lies flat: u = x % 1, v = z % 1.
    """
    x, y, z = point
    if side == "x":
        return z % 1, 1 - y % 1
    if side == "z":
        return x % 1, 1 - y % 1
    return x % 1, z % 1


def light(side: str, dy: float) -> float:
    """How bright is this side of a block? The sun stands high, so the four walls and the bottom are darker.

    side "x": 0.8.   side "z": 0.65.   side "y": 1.0 if you see the top (you look down, dy is below 0), 0.5 if you see the bottom.
    """
    if side == "x":
        return 0.8
    if side == "z":
        return 0.65
    return 1.0 if dy < 0 else 0.5


# ---------------- given ----------------
def to_next_line(position: float, direction: float) -> float:
    """GIVEN, from L13: how far until the next whole number, if the position changes by `direction` per 1 of flying? Never: math.inf."""
    if direction == 0:
        return math.inf
    if direction > 0:
        return (math.floor(position) + 1 - position) / direction
    return (math.floor(position) - position) / direction
