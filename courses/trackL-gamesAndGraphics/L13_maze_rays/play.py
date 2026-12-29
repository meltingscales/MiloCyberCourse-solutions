"""L13: GIVEN. Walk through a maze.  py play.py

Arrows up and down: walk    left and right: turn    M: map on or off    F: with or without fisheye
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import canvas  # noqa: E402

pixels = canvas.lesson("L8_pixels/pixels.py")
rays = canvas.lesson("L13_maze_rays/rays.py")
WIDTH, HEIGHT = 160, 100
ZOOM = 110            # bigger: like a telescope. smaller: you see more to the left and right
SKY, FLOOR = (30, 34, 62), (62, 56, 52)
COLORS = {"x": (196, 120, 78), "y": (140, 82, 56)}     # walls along x and along y in two shades, so that you see the corners

MAZE = ["##############",
        "#............#",
        "#............#",
        "#............#",
        "#.##.####.##.#",
        "#.#.....#..#.#",
        "#.#.#.#.##.#.#",
        "#...#.#....#.#",
        "#.#.#.####.#.#",
        "#.#........#.#",
        "#.####.###...#",
        "##############"]


def make() -> dict:
    return {"x": 1.6, "y": 3.3, "view": 14.0, "map": True, "straight": True}


def angle_of(column: int) -> float:
    """How far is the ray of this column turned away from the middle? In degrees: left is below 0, right is above."""
    return math.degrees(math.atan((column + 0.5 - WIDTH / 2) / ZOOM))


def draw(state: dict) -> canvas.Picture:
    frame = pixels.new_frame(WIDTH, HEIGHT // 2, SKY) + pixels.new_frame(WIDTH, HEIGHT - HEIGHT // 2, FLOOR)
    hits = []
    for column in range(WIDTH):
        aside = angle_of(column)
        angle = math.radians(state["view"] + aside)
        dx, dy = math.cos(angle), math.sin(angle)
        distance, side = rays.cast(MAZE, state["x"], state["y"], dx, dy)
        hits.append((state["x"] + dx * distance, state["y"] + dy * distance))
        ahead = rays.straighten(distance, aside) if state["straight"] else distance
        high = rays.wall_height(max(ahead, 0.01), ZOOM)
        top = (HEIGHT - high) // 2
        for y in range(max(top, 0), min(top + high, HEIGHT)):
            frame[y][column] = COLORS[side]
    if state["map"]:
        small_map(frame, state, hits)
    return frame


def small_map(frame: canvas.Picture, state: dict, hits: list[tuple[float, float]], size: int = 4) -> None:
    """The maze from above, in the corner, with some of the rays."""
    for y, line in enumerate(MAZE):
        for x, cell in enumerate(line):
            for i in range(size * size):
                pixels.set_pixel(frame, 2 + x * size + i % size, 2 + y * size + i // size, (92, 98, 120) if cell != "." else (16, 18, 28))
    x, y = 2 + int(state["x"] * size), 2 + int(state["y"] * size)
    for hit_x, hit_y in hits[::12]:
        pixels.draw_line(frame, x, y, 2 + int(hit_x * size), 2 + int(hit_y * size), (250, 210, 80))
    pixels.set_pixel(frame, x, y, (255, 255, 255))


def update(state: dict, held: set[str], seconds: float) -> None:
    state["view"] += 100 * seconds * (("right" in held) - ("left" in held))
    step = 2.2 * seconds * (("up" in held) - ("down" in held))
    x, y = state["x"] + step * math.cos(math.radians(state["view"])), state["y"] + step * math.sin(math.radians(state["view"]))
    ahead = 0.2 if step > 0 else -0.2                    # stop a little before the wall
    if not rays.is_wall(MAZE, x + ahead * math.cos(math.radians(state["view"])), y + ahead * math.sin(math.radians(state["view"]))) and not rays.is_wall(MAZE, x, y):
        state["x"], state["y"] = x, y                    # you get stuck at walls: in L14, you make that better


def press(state: dict, key: str) -> None:
    if key == "m":
        state["map"] = not state["map"]
    elif key == "f":
        state["straight"] = not state["straight"]


if __name__ == "__main__":
    print(__doc__)
    canvas.run("L13: a maze", make, draw, update, press)
