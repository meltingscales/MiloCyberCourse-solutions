"""L10: GIVEN. A cube of lines that you can turn.  py play.py

Arrows: turn    + and -: nearer and farther    Space: another shape    S: stop or start turning by itself
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import canvas  # noqa: E402

pixels = canvas.lesson("L8_pixels/pixels.py")
wire = canvas.lesson("L10_wire_cube/wire.py")
WIDTH, HEIGHT, ZOOM = 160, 100, 130
NIGHT, FAR, NEAR = (14, 18, 40), (60, 90, 150), (190, 225, 255)

CUBE = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
PYRAMID = [(-1, -1, -1), (1, -1, -1), (1, -1, 1), (-1, -1, 1), (0, 1, 0)]
HOUSE = [(-1, -0.8, -0.7), (1, -0.8, -0.7), (1, 0.3, -0.7), (-1, 0.3, -0.7), (-1, -0.8, 0.7), (1, -0.8, 0.7), (1, 0.3, 0.7), (-1, 0.3, 0.7), (-0.8, 1, 0), (0.8, 1, 0)]


def make() -> dict:
    box = [(i, j) for i, j in wire.edges(HOUSE[:8])]
    shapes = [(CUBE, wire.edges(CUBE)),
              (PYRAMID, [(0, 1), (1, 2), (2, 3), (0, 3), (0, 4), (1, 4), (2, 4), (3, 4)]),
              (HOUSE, box + [(3, 8), (7, 8), (2, 9), (6, 9), (8, 9)])]
    return {"shapes": shapes, "now": 0, "left": 30.0, "up": -25.0, "away": 4.8, "alone": True}


def draw(state: dict) -> canvas.Picture:
    frame = pixels.new_frame(WIDTH, HEIGHT, NIGHT)
    points, pairs = state["shapes"][state["now"]]
    placed = []
    for point in points:
        x, y, z = wire.turn_x(wire.turn_y(point, state["left"]), state["up"])
        placed.append((x, y, z + state["away"]))                      # the shape stands in front of you, not in your eye
    lines = sorted(pairs, key=lambda pair: -(placed[pair[0]][2] + placed[pair[1]][2]))
    for i, j in lines:                                                # the far ones first, and darker
        start, end = wire.project(placed[i], WIDTH, HEIGHT, ZOOM), wire.project(placed[j], WIDTH, HEIGHT, ZOOM)
        if start is not None and end is not None:
            near = min(max((state["away"] + 1.4 - (placed[i][2] + placed[j][2]) / 2) / 2.8, 0), 1)
            color = tuple(round(a + (b - a) * near) for a, b in zip(FAR, NEAR))
            pixels.draw_line(frame, *map(round, start), *map(round, end), color)
    return frame


def update(state: dict, held: set[str], seconds: float) -> None:
    state["left"] += 90 * seconds * (("right" in held) - ("left" in held)) + 25 * seconds * state["alone"]
    state["up"] += 90 * seconds * (("up" in held) - ("down" in held))
    nearer = bool({"plus", "equal", "kp_add"} & held) - bool({"minus", "kp_subtract"} & held)
    state["away"] = min(max(state["away"] - 2 * nearer * seconds, 2.6), 12)


def press(state: dict, key: str) -> None:
    if key == "space":
        state["now"] = (state["now"] + 1) % len(state["shapes"])
    elif key == "s":
        state["alone"] = not state["alone"]


if __name__ == "__main__":
    print(__doc__)
    canvas.run("L10: a cube of lines", make, draw, update, press)
