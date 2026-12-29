"""L14: GIVEN. Find the six crystals.  py play.py

Arrows up and down: walk    left and right: turn    A and D: step to the side    M: map on or off    R: start again
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import canvas  # noqa: E402

pixels = canvas.lesson("L8_pixels/pixels.py")
textures = canvas.lesson("L9_textures/textures.py")
rays = canvas.lesson("L13_maze_rays/rays.py")
walls = canvas.lesson("L14_maze_textures/walls.py")
WIDTH, HEIGHT, ZOOM = 160, 100, 110
SKY, FLOOR = (24, 26, 46), (54, 50, 48)
CLEAR = (255, 0, 255)                                   # this color in crystal.bmp means: nothing here, look through

MAZE = ["################",
        "#......#.......#",
        "#.BB.B.#.SSS.S.#",
        "#.B..B...S...S.#",
        "#.B.BBBB.S.E.S.#",
        "#..............#",
        "#.CC.######.CC.#",
        "#.C....#.....C.#",
        "#...CC.#.CC....#",
        "#.C....E.....C.#",
        "#.CCC.....CCCC.#",
        "################"]
CRYSTALS = [(3.5, 3.5), (10.5, 4.5), (6.5, 1.5), (3.5, 7.5), (14.5, 1.5), (8.5, 7.5)]


def make() -> dict:
    pictures = {"#": "brick.bmp", "B": "stone.bmp", "S": "stone.bmp", "C": "crate.bmp", "E": "sign.bmp"}
    return {"x": 1.5, "y": 5.5, "view": 0.0, "map": False, "crystals": list(CRYSTALS), "time": 0.0,
            "pictures": {letter: canvas.load(name) for letter, name in pictures.items()}, "crystal": canvas.load("crystal.bmp")}


def draw(state: dict) -> canvas.Picture:
    frame = pixels.new_frame(WIDTH, HEIGHT // 2, SKY) + pixels.new_frame(WIDTH, HEIGHT - HEIGHT // 2, FLOOR)
    pick, shade, far = textures.pick, textures.shade, []
    for column in range(WIDTH):
        aside = math.degrees(math.atan((column + 0.5 - WIDTH / 2) / ZOOM))
        angle = math.radians(state["view"] + aside)
        dx, dy = math.cos(angle), math.sin(angle)
        distance, side = rays.cast(MAZE, state["x"], state["y"], dx, dy)
        x, y = state["x"] + dx * distance, state["y"] + dy * distance
        ahead = max(rays.straighten(distance, aside), 0.01)
        far.append(ahead)
        half = 0.5 if side == "x" else 0                # which block is it? the one half a step behind the line
        block = MAZE[math.floor(y + (0.5 - half) * (1 if dy > 0 else -1))][math.floor(x + half * (1 if dx > 0 else -1))]
        u, light = min(walls.wall_u(x, y, side, dx, dy), 0.999), walls.brightness(ahead) * (1 if side == "x" else 0.75)
        high = rays.wall_height(ahead, ZOOM)
        top, picture = (HEIGHT - high) // 2, state["pictures"].get(block, state["pictures"]["#"])
        for row in range(max(top, 0), min(top + high, HEIGHT)):
            frame[row][column] = shade(pick(picture, u, (row - top + 0.5) / high), light)
    draw_crystals(frame, state, far)
    if state["map"]:
        small_map(frame, state)
    for i in range(len(state["crystals"])):             # what's still missing
        for k in range(9):
            pixels.set_pixel(frame, 4 + i * 6 + k % 3, 94 + k // 3, (90, 220, 240))
    if not state["crystals"]:
        for i in range(0, 160, 4):                      # all found!
            pixels.draw_line(frame, 80, 50, i, 0 if i % 8 else 99, (90, 220, 240))
    return frame


def draw_crystals(frame: canvas.Picture, state: dict, far: list[float]) -> None:
    placed = [walls.place(state["x"], state["y"], state["view"], x, y) for x, y in state["crystals"]]
    for ahead, right in sorted(placed, reverse=True):   # the far ones first, so that the near ones are painted over them
        if ahead < 0.1:
            continue
        size = max(round(ZOOM * 0.5 / ahead), 1)
        first = round(WIDTH / 2 + ZOOM * right / ahead - size / 2)
        top = round(HEIGHT / 2 + ZOOM * (0.18 + 0.05 * math.sin(state["time"] * 3)) / ahead - size / 2)
        light = walls.brightness(ahead)
        for column in walls.seen_columns(first, first + size - 1, ahead, far):
            for row in range(max(top, 0), min(top + size, HEIGHT)):
                color = textures.pick(state["crystal"], (column - first + 0.5) / size, (row - top + 0.5) / size)
                if color != CLEAR:
                    frame[row][column] = textures.shade(color, light)


def small_map(frame: canvas.Picture, state: dict, size: int = 3) -> None:
    for y, line in enumerate(MAZE):
        for x, cell in enumerate(line):
            for i in range(size * size):
                pixels.set_pixel(frame, 2 + x * size + i % size, 2 + y * size + i // size, (92, 98, 120) if cell != "." else (16, 18, 28))
    for x, y in state["crystals"]:
        pixels.set_pixel(frame, 2 + int(x * size), 2 + int(y * size), (90, 220, 240))
    x, y = 2 + int(state["x"] * size), 2 + int(state["y"] * size)
    pixels.draw_line(frame, x, y, x + round(4 * math.cos(math.radians(state["view"]))), y + round(4 * math.sin(math.radians(state["view"]))), (250, 210, 80))


def update(state: dict, held: set[str], seconds: float) -> None:
    state["time"] += seconds
    state["view"] += 110 * seconds * (("right" in held) - ("left" in held))
    ahead = 2.4 * seconds * (("up" in held or "w" in held) - ("down" in held or "s" in held))
    aside = 1.8 * seconds * (("d" in held) - ("a" in held))
    cos, sin = math.cos(math.radians(state["view"])), math.sin(math.radians(state["view"]))
    state["x"], state["y"] = walls.slide(MAZE, state["x"], state["y"], ahead * cos - aside * sin, ahead * sin + aside * cos)
    left = [(x, y) for x, y in state["crystals"] if math.hypot(x - state["x"], y - state["y"]) > 0.4]
    if len(left) < len(state["crystals"]):
        print("Found one!", f"{len(left)} to go." if left else f"That was the last one, after {state['time']:.0f} seconds.")
    state["crystals"] = left


def press(state: dict, key: str) -> None:
    if key == "m":
        state["map"] = not state["map"]
    elif key == "r":
        state.update(make())


if __name__ == "__main__":
    print(__doc__)
    canvas.run("L14: find the crystals", make, draw, update, press)
