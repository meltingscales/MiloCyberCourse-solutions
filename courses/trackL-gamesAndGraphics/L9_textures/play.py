"""L9: GIVEN. Fly over an endless floor of tiles, made from one small picture.  py play.py

Arrows: move    + and -: nearer and farther    A and D: turn    L and K: lighter and darker    Space: next picture
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import canvas  # noqa: E402

textures = canvas.lesson("L9_textures/textures.py")
WIDTH, HEIGHT = 160, 100


def make() -> dict:
    board = textures.checkerboard(32, 32, 8, (240, 235, 220), (40, 90, 130))
    pictures = [canvas.load("tiles.bmp"), board, canvas.load("brick.bmp"), textures.resize(canvas.load("sign.bmp"), 16, 16), canvas.load("world.bmp")]
    return {"pictures": pictures, "now": 0, "x": 0.3, "y": 0.1, "size": 2.2, "angle": 20.0, "light": 1.0}


def draw(state: dict) -> canvas.Picture:
    texture = state["pictures"][state["now"]]
    pick, shade, light = textures.pick, textures.shade, state["light"]
    across = math.cos(math.radians(state["angle"])) * state["size"] / WIDTH
    down = math.sin(math.radians(state["angle"])) * state["size"] / WIDTH
    wide = len(texture[0]) / len(texture)  # a picture that's twice as wide as high shouldn't look squeezed
    frame = []
    for y in range(HEIGHT):
        row = []
        for x in range(WIDTH):
            u = state["x"] + (x - WIDTH / 2) * across - (y - HEIGHT / 2) * down
            v = state["y"] + (x - WIDTH / 2) * down + (y - HEIGHT / 2) * across
            color = pick(texture, u / wide, v)
            row.append(color if light == 1 else shade(color, light))
        frame.append(row)
    return frame


def update(state: dict, held: set[str], seconds: float) -> None:
    move = seconds * state["size"] * 0.5
    turn = math.radians(state["angle"])
    right = ("right" in held) - ("left" in held)
    down = ("down" in held) - ("up" in held)
    state["x"] += move * (right * math.cos(turn) - down * math.sin(turn))
    state["y"] += move * (right * math.sin(turn) + down * math.cos(turn))
    state["angle"] += 60 * seconds * (("d" in held) - ("a" in held))
    nearer = bool({"plus", "equal", "kp_add"} & held) - bool({"minus", "kp_subtract"} & held)
    state["size"] = min(max(state["size"] * (1 - nearer * seconds), 0.05), 30)
    state["light"] = min(max(round(state["light"] + seconds * (("l" in held) - ("k" in held)), 3), 0), 3)


def press(state: dict, key: str) -> None:
    if key == "space":
        state["now"] = (state["now"] + 1) % len(state["pictures"])


if __name__ == "__main__":
    print(__doc__)
    canvas.run("L9: textures", make, draw, update, press)
