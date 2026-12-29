"""L11: GIVEN. A cube with pictures on it.  py play.py

Arrows: turn    + and -: nearer and farther    Space: next picture    S: stop or start turning by itself
D: with or without depth (mix_deep or mix). Watch the lines on the picture!
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import canvas  # noqa: E402

pixels = canvas.lesson("L8_pixels/pixels.py")
textures = canvas.lesson("L9_textures/textures.py")
wire = canvas.lesson("L10_wire_cube/wire.py")
triangles = canvas.lesson("L11_textured_cube/triangles.py")
WIDTH, HEIGHT, ZOOM = 160, 100, 130
NIGHT = (14, 18, 40)
Pair = tuple[float, float]              # (x, y) or (u, v)

CORNERS = [(-1, 1, -1), (1, 1, -1), (1, -1, -1), (-1, -1, -1), (-1, 1, 1), (1, 1, 1), (1, -1, 1), (-1, -1, 1)]
# each face: its corners from the top left one clockwise, as seen from outside
FACES = [(0, 1, 2, 3), (1, 5, 6, 2), (5, 4, 7, 6), (4, 0, 3, 7), (4, 5, 1, 0), (3, 2, 6, 7)]
UVS = [(0, 0), (1, 0), (1, 1), (0, 1)]


def make() -> dict:
    names = ["crate.bmp", "sign.bmp", "tiles.bmp", "brick.bmp"]
    return {"pictures": [canvas.load(name) for name in names], "now": 0, "left": 35.0, "up": -25.0, "away": 4.8, "alone": True, "deep": True}


def light(corners: list[tuple[float, float, float]]) -> float:
    """How bright is a face? The more it looks at the lamp, the brighter. (You'll write this yourself in L12.)"""
    (ax, ay, az), (bx, by, bz), (cx, cy, cz) = corners[:3]
    ux, uy, uz, vx, vy, vz = bx - ax, by - ay, bz - az, cx - ax, cy - ay, cz - az
    nx, ny, nz = uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx
    return 0.35 + 0.65 * max(0, (nx * -0.4 + ny * 0.6 + nz * -0.7) / math.sqrt(nx * nx + ny * ny + nz * nz))


def fill(frame: canvas.Picture, screen: list[Pair], uvs: list[Pair], depths: tuple[float, ...], texture: canvas.Picture, deep: bool) -> None:
    """Paint one triangle: look at each pixel of the box around it, and ask your functions."""
    a, b, c = screen
    left, right = max(int(min(a[0], b[0], c[0])), 0), min(int(max(a[0], b[0], c[0])) + 1, WIDTH)
    top, bottom = max(int(min(a[1], b[1], c[1])), 0), min(int(max(a[1], b[1], c[1])) + 1, HEIGHT)
    weights, mix, mix_deep, pick = triangles.weights, triangles.mix, triangles.mix_deep, textures.pick
    for y in range(top, bottom):
        row = frame[y]
        for x in range(left, right):
            shares = weights(a, b, c, (x + 0.5, y + 0.5))
            if shares is not None:
                u, v = mix_deep(shares, uvs, depths) if deep else mix(shares, uvs)
                row[x] = pick(texture, min(max(u, 0), 0.999), min(max(v, 0), 0.999))


def draw(state: dict) -> canvas.Picture:
    frame = pixels.new_frame(WIDTH, HEIGHT, NIGHT)
    placed = []
    for corner in CORNERS:
        x, y, z = wire.turn_x(wire.turn_y(corner, state["left"]), state["up"])
        placed.append((x, y, z + state["away"]))
    texture = state["pictures"][state["now"]]
    for face in FACES:
        corners = [placed[i] for i in face]
        screen = [wire.project(corner, WIDTH, HEIGHT, ZOOM) for corner in corners]
        if None in screen or not triangles.faces_you(*screen[:3]):
            continue
        bright = light(corners)
        painted = [[textures.shade(color, bright) for color in row] for row in texture]
        for three in ((0, 1, 2), (0, 2, 3)):                          # a square is two triangles
            fill(frame, [screen[i] for i in three], [UVS[i] for i in three], tuple(corners[i][2] for i in three), painted, state["deep"])
    return frame


def update(state: dict, held: set[str], seconds: float) -> None:
    state["left"] += 90 * seconds * (("right" in held) - ("left" in held)) + 25 * seconds * state["alone"]
    state["up"] += 90 * seconds * (("up" in held) - ("down" in held))
    nearer = bool({"plus", "equal", "kp_add"} & held) - bool({"minus", "kp_subtract"} & held)
    state["away"] = min(max(state["away"] - 2 * nearer * seconds, 2.6), 12)


def press(state: dict, key: str) -> None:
    if key == "space":
        state["now"] = (state["now"] + 1) % len(state["pictures"])
    elif key == "s":
        state["alone"] = not state["alone"]
    elif key == "d":
        state["deep"] = not state["deep"]


if __name__ == "__main__":
    print(__doc__)
    canvas.run("L11: a cube with textures", make, draw, update, press)
