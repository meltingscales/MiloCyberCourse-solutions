"""L11: put a picture on a triangle. Write the five functions.

A point on the screen is a tuple (x, y), with y growing downwards. The corners of a triangle are a, b and c.
"""
Point = tuple[float, float]             # (x, y): a place on the flat screen
UV = tuple[float, float]                # (u, v): a place in a picture, as in L9
Weights = tuple[float, float, float]    # how much each of the three corners counts
TINY = 0.000001  # calculating with decimals makes tiny errors: a weight is only "below 0" if it's below -TINY


def edge(a: Point, b: Point, p: Point) -> float:
    """On which side of the line from a to b is the point p? Returns a number:

    (b.x - a.x) * (p.y - a.y) - (b.y - a.y) * (p.x - a.x)
    More than 0: p is on the right when you walk from a to b. Less than 0: on the left. 0: on the line.
    The number itself is twice the area of the triangle a, b, p.
    """
    return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])


def weights(a: Point, b: Point, c: Point, p: Point) -> Weights | None:
    """How much does each corner count at the point p? Returns (weight of a, weight of b, weight of c), which make 1 together.

    The weight of a corner is the area of the triangle that p makes with the OTHER two corners, divided by the whole area:
    edge(b, c, p) / edge(a, b, c) for a, edge(c, a, p) / edge(a, b, c) for b, and edge(a, b, p) / edge(a, b, c) for c.
    None if p is outside (one of them is below -TINY), or if the triangle has no area at all.
    """
    whole = edge(a, b, c)
    if whole == 0:
        return None
    of_a, of_b, of_c = edge(b, c, p) / whole, edge(c, a, p) / whole, edge(a, b, p) / whole
    if of_a < -TINY or of_b < -TINY or of_c < -TINY:
        return None
    return of_a, of_b, of_c


def faces_you(a: Point, b: Point, c: Point) -> bool:
    """The corners of each face are listed clockwise, as seen from the outside of the cube.
    Do you see them clockwise on the screen, too? Then the face looks at you: True. If not, or if you see it exactly from the side: False.
    """
    return edge(a, b, c) > 0


def mix(shares: Weights, uvs: list[UV]) -> UV:
    """The quick way: shares are three weights, uvs is a list of three (u, v), one for each corner.
    Returns (u, v): each corner's u times its weight, added up, and the same for v.
    """
    u, v = 0, 0
    for share, (corner_u, corner_v) in zip(shares, uvs):
        u += share * corner_u
        v += share * corner_v
    return u, v


def mix_deep(shares: Weights, uvs: list[UV], depths: tuple[float, float, float]) -> UV:
    """The right way: a corner that is far away counts less. depths has the z of each corner.

    First divide each weight by the depth of its corner. Then divide the three results by their sum, so that they make 1 again.
    With these new weights, go on as in `mix`.
    """
    smaller = [share / depth for share, depth in zip(shares, depths)]
    together = sum(smaller)
    of_a, of_b, of_c = [part / together for part in smaller]
    return mix((of_a, of_b, of_c), uvs)
