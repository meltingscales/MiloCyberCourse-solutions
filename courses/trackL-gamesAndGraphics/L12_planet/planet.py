"""L12: a ball, one ray of sight for each pixel. Write the five functions.

An arrow or a point is a tuple (x, y, z): x to the right, y up, z away from you. Your eye is at (0, 0, 0).
"""
import math

Point3D = tuple[float, float, float]    # (x, y, z): a place in space
Arrow = tuple[float, float, float]      # (x, y, z): how far to go in each of the three directions
UV = tuple[float, float]                # (u, v): a place in a picture, as in L9


def dot(a: Arrow, b: Arrow) -> float:
    """The dot product of two arrows: x times x, plus y times y, plus z times z. One number.

    For two arrows of length 1: it's 1 if they point the same way, 0 at a right angle, -1 if they point opposite ways.
    """
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def unit(a: Arrow) -> Arrow:
    """The same direction, but with length 1: divide each part by the length. The length is the root of dot(a, a)."""
    length = math.sqrt(dot(a, a))
    return a[0] / length, a[1] / length, a[2] / length


def hit_ball(direction: Arrow, center: Point3D, radius: float) -> float | None:
    """A ray starts in your eye and flies in this direction (an arrow of length 1). How far is it to the ball? None if it misses.

    along = dot(direction, center)                    how far you fly until you're nearest to the center
    beside = dot(center, center) - along * along      how far you pass it by then, squared
    You miss if along is below 0 (the ball is behind you), or if beside is more than radius * radius.
    If you hit: the distance is along - math.sqrt(radius * radius - beside). (You're never inside the ball.)
    """
    along = dot(direction, center)
    beside = dot(center, center) - along * along
    if along < 0 or beside > radius * radius:
        return None
    return along - math.sqrt(radius * radius - beside)


def to_uv(normal: Arrow) -> UV:
    """Which place on the map is this? `normal` has length 1, and points from the center of the ball to the place.

    u = 0.5 + math.atan2(x, -z) / (2 * math.pi)       0.5 is the side that looks at you, and u grows to the right
    v = 0.5 - math.asin(y) / math.pi                  0 is the north pole (y = 1), 1 the south pole
    Rounding can make y a tiny bit more than 1 or less than -1, and math.asin doesn't like that. Bring it back first.
    """
    x, y, z = normal
    y = min(max(y, -1), 1)
    return 0.5 + math.atan2(x, -z) / (2 * math.pi), 0.5 - math.asin(y) / math.pi


def light(normal: Arrow, to_sun: Arrow) -> float:
    """How bright is this place? Both arrows have length 1. It's their dot product, but never less than 0.05: that's starlight."""
    return max(dot(normal, to_sun), 0.05)
