"""L12: GIVEN. A planet that turns.  py play.py

Arrows: move the sun    Space: next planet    + and -: faster and slower
"""
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import canvas  # noqa: E402

pixels = canvas.lesson("L8_pixels/pixels.py")
textures = canvas.lesson("L9_textures/textures.py")
planet = canvas.lesson("L12_planet/planet.py")
WIDTH, HEIGHT, ZOOM = 160, 100, 130
CENTER, RADIUS = (0, 0, 4), 1.3


def make() -> dict:
    """Which pixel sees which place of the ball? That never changes, so it's calculated once, and not for each picture."""
    seen = []
    for y in range(HEIGHT):
        for x in range(WIDTH):
            ray = planet.unit(((x + 0.5 - WIDTH / 2) / ZOOM, (HEIGHT / 2 - y - 0.5) / ZOOM, 1))
            far = planet.hit_ball(ray, CENTER, RADIUS)
            if far is not None:
                normal = planet.unit(tuple(ray[i] * far - CENTER[i] for i in range(3)))
                seen.append((x, y, normal, planet.to_uv(normal)))
    dice, stars = random.Random(12), []
    for _ in range(70):
        gray = dice.randrange(60, 220)
        stars.append((dice.randrange(WIDTH), dice.randrange(HEIGHT), (gray, gray, gray)))
    worlds = [canvas.load(name) for name in ("world.bmp", "moon.bmp", "gas.bmp")]
    return {"seen": seen, "stars": stars, "worlds": worlds, "now": 0, "turned": 0.0, "speed": 0.05, "sun": [-45.0, 25.0]}


def draw(state: dict) -> canvas.Picture:
    frame = pixels.new_frame(WIDTH, HEIGHT, (4, 5, 14))
    for x, y, color in state["stars"]:
        frame[y][x] = color
    side, up = math.radians(state["sun"][0]), math.radians(state["sun"][1])
    to_sun = (math.sin(side) * math.cos(up), math.sin(up), -math.cos(side) * math.cos(up))
    world, turned = state["worlds"][state["now"]], state["turned"]
    pick, shade, light = textures.pick, textures.shade, planet.light
    for x, y, normal, (u, v) in state["seen"]:
        frame[y][x] = shade(pick(world, u + turned, v), light(normal, to_sun))
    return frame


def update(state: dict, held: set[str], seconds: float) -> None:
    state["turned"] = (state["turned"] - state["speed"] * seconds) % 1
    state["sun"][0] += 60 * seconds * (("right" in held) - ("left" in held))
    state["sun"][1] = min(max(state["sun"][1] + 60 * seconds * (("up" in held) - ("down" in held)), -85), 85)
    faster = bool({"plus", "equal", "kp_add"} & held) - bool({"minus", "kp_subtract"} & held)
    state["speed"] = min(max(state["speed"] + 0.1 * faster * seconds, 0), 0.5)


def press(state: dict, key: str) -> None:
    if key == "space":
        state["now"] = (state["now"] + 1) % len(state["worlds"])


if __name__ == "__main__":
    print(__doc__)
    canvas.run("L12: a planet", make, draw, update, press)
