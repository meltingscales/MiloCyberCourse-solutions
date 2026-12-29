"""L15: GIVEN. A place without right angles.  py play.py

Arrows up and down: walk    left and right: turn    A and D: step to the side    M: map on or off
O: paint in the order of your tree, or not sorted at all
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import canvas  # noqa: E402

pixels = canvas.lesson("L8_pixels/pixels.py")
textures = canvas.lesson("L9_textures/textures.py")
walls = canvas.lesson("L14_maze_textures/walls.py")
bsp = canvas.lesson("L15_doom/bsp.py")
WIDTH, HEIGHT, ZOOM, NEAR = 160, 100, 110, 0.1
SKY, FLOOR = (36, 28, 44), (58, 52, 46)
Point = tuple[float, float]             # (x, y)
Wall = tuple[Point, Point, tuple]       # start, end, and what ring() puts in place of the picture's name


def ring(points: list[Point], name: str) -> list[Wall]:
    """Walls from point to point, and back to the first one. As their "picture", they carry all that draw_wall needs:
    its name, where on its line the wall starts, and how often the picture fits on it. Your split only copies that."""
    walls = []
    for (ax, ay), (bx, by) in zip(points, points[1:] + points[:1]):
        length = math.hypot(bx - ax, by - ay)
        begin = (ax * (bx - ax) + ay * (by - ay)) / length
        walls.append(((ax, ay), (bx, by), (name, begin, max(round(length), 1) / length)))
    return walls


# rooms are listed clockwise on the map, so that their front looks to the inside; pillars the other way round
WALLS = (ring([(7, 5), (7.6, 4), (7, 3), (6.4, 4)], "stone")
         + ring([(3.5, 6.5), (4.6, 5.2), (3, 4.8)], "crate")
         + ring([(10.5, 7.4), (11.6, 6.6), (11.2, 5.4), (9.9, 5.4), (9.4, 6.6)], "stone")
         + ring([(4.8, 2.6), (5.6, 1.9), (4.2, 1.6)], "sign")
         + ring([(1, 3), (3, 1), (9, 0.5), (13, 2.5), (13.5, 7), (10, 9), (3, 8.5), (0.5, 6)], "brick"))


def make() -> dict:
    names = {name: canvas.load(name + ".bmp") for name in ("brick", "stone", "crate", "sign")}
    return {"x": 2.0, "y": 3.4, "view": 20.0, "map": True, "tree": bsp.build(WALLS), "ordered": True, "pictures": names}


def draw(state: dict) -> canvas.Picture:
    frame = pixels.new_frame(WIDTH, HEIGHT // 2, SKY) + pixels.new_frame(WIDTH, HEIGHT - HEIGHT // 2, FLOOR)
    eye = (state["x"], state["y"])
    order = bsp.far_to_near(state["tree"], eye) if state["ordered"] else WALLS[::-1]
    for wall in order:
        draw_wall(frame, state, wall)
    if state["map"]:
        small_map(frame, state, order)
    return frame


def draw_wall(frame: canvas.Picture, state: dict, wall: Wall) -> None:
    (ax, ay), (bx, by), (name, begin, times) = wall
    ahead_a, right_a = walls.place(state["x"], state["y"], state["view"], ax, ay)
    ahead_b, right_b = walls.place(state["x"], state["y"], state["view"], bx, by)
    if ahead_a < NEAR and ahead_b < NEAR:
        return                                          # all of it is behind you
    length = math.hypot(bx - ax, by - ay)
    if length < 0.001:
        return
    along = (ax * (bx - ax) + ay * (by - ay)) / length  # how far along its line does this part start? (it may be cut)
    u_a, u_b = (along - begin) * times, (along - begin + length) * times
    if ahead_a < NEAR or ahead_b < NEAR:                # one end is behind you: cut the wall just in front of your eye
        part = (NEAR - ahead_a) / (ahead_b - ahead_a)
        cut = (NEAR, right_a + (right_b - right_a) * part, u_a + (u_b - u_a) * part)
        if ahead_a < NEAR:
            ahead_a, right_a, u_a = cut
        else:
            ahead_b, right_b, u_b = cut
    left, right = WIDTH / 2 + ZOOM * right_a / ahead_a, WIDTH / 2 + ZOOM * right_b / ahead_b
    if left > right:
        left, right, ahead_a, ahead_b, u_a, u_b = right, left, ahead_b, ahead_a, u_b, u_a
        u_a, u_b = -u_a, -u_b                           # seen from the other side: don't mirror the picture
    if right - left < 0.000001:
        return
    picture, pick, shade = state["pictures"][name], textures.pick, textures.shade
    slope = 0.7 + 0.3 * abs(by - ay) / length           # walls in different directions have different shades
    for column in range(max(math.ceil(left - 0.5), 0), min(math.ceil(right - 0.5), WIDTH)):
        part = (column + 0.5 - left) / (right - left)
        near = (1 - part) / ahead_a + part / ahead_b    # L11 again: 1 / depth is what changes evenly on the screen
        ahead = 1 / near
        u = ((1 - part) * u_a / ahead_a + part * u_b / ahead_b) * ahead
        light, high = walls.brightness(ahead) * slope, max(round(ZOOM * near), 1)
        top = (HEIGHT - high) // 2
        for row in range(max(top, 0), min(top + high, HEIGHT)):
            frame[row][column] = shade(pick(picture, u, (row - top + 0.5) / high), light)


def small_map(frame: canvas.Picture, state: dict, order: list[Wall], size: int = 4) -> None:
    """The walls from above. The later a wall is painted, the lighter it is."""
    for y in range(40):
        for x in range(58):
            pixels.set_pixel(frame, x + 1, y + 1, (12, 13, 20))
    for i, ((ax, ay), (bx, by), _) in enumerate(order):
        gray = 70 + 185 * i // len(order)
        pixels.draw_line(frame, *(round(v * size + 1) for v in (ax, ay, bx, by)), (gray, gray, gray))
    x, y = round(state["x"] * size + 1), round(state["y"] * size + 1)
    pixels.draw_line(frame, x, y, x + round(5 * math.cos(math.radians(state["view"]))), y + round(5 * math.sin(math.radians(state["view"]))), (250, 210, 80))


def blocked(x: float, y: float) -> bool:
    """Too near to a wall? The nearest point of each wall decides."""
    for (ax, ay), (bx, by), _ in WALLS:
        length = (bx - ax) ** 2 + (by - ay) ** 2
        part = min(max(((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / length, 0), 1)
        if math.hypot(ax + (bx - ax) * part - x, ay + (by - ay) * part - y) < 0.25:
            return True
    return False


def update(state: dict, held: set[str], seconds: float) -> None:
    state["view"] += 110 * seconds * (("right" in held) - ("left" in held))
    ahead = 2.4 * seconds * (("up" in held or "w" in held) - ("down" in held or "s" in held))
    aside = 1.8 * seconds * (("d" in held) - ("a" in held))
    cos, sin = math.cos(math.radians(state["view"])), math.sin(math.radians(state["view"]))
    if not blocked(state["x"] + ahead * cos - aside * sin, state["y"]):
        state["x"] += ahead * cos - aside * sin
    if not blocked(state["x"], state["y"] + ahead * sin + aside * cos):
        state["y"] += ahead * sin + aside * cos


def press(state: dict, key: str) -> None:
    if key == "m":
        state["map"] = not state["map"]
    elif key == "o":
        state["ordered"] = not state["ordered"]


if __name__ == "__main__":
    print(__doc__)
    canvas.run("L15: what DOOM did", make, draw, update, press)
