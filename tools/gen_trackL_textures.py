"""Generate trackL's pictures for L8 to L15: the small .bmp textures, and the pictures of the finished results for the pages (drawn by the references).

    python tools/gen_trackL_textures.py ../MiloCyberCourse      # writes both into both repos
"""
import math
import random
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parents[1]
T = "courses/trackL-gamesAndGraphics"
sys.path[:0] = [str(HERE / T)]
import canvas  # noqa: E402

pixels = canvas.lesson("L8_pixels/pixels.py")


def bmp(picture) -> bytes:
    data = pixels.bmp_pixels(picture)
    return pixels.bmp_header(len(picture[0]), len(picture), len(data)) + data


def paint(width, height, function):
    return [[tuple(min(max(int(part), 0), 255) for part in function(x, y)) for x in range(width)] for y in range(height)]


def grain(seed, width, height, strength):
    """The same small dirt on every run."""
    dice = random.Random(seed)
    spots = [[dice.uniform(-strength, strength) for _ in range(width)] for _ in range(height)]
    return lambda color, x, y: [part + spots[y][x] for part in color]


def brick():
    dirt, dice = grain(1, 64, 64, 9), random.Random(5)
    tone = {(row, i): dice.uniform(0.8, 1.12) for row in range(8) for i in range(5)}

    def color(x, y):
        row = y // 8
        along = (x + (8 if row % 2 else 0)) % 64
        if y % 8 == 7 or along % 16 == 15:
            return dirt((108, 98, 92), x, y)
        edge = 1.12 if y % 8 == 0 else 0.86 if y % 8 == 6 else 1
        return dirt([part * tone[row, along // 16] * edge for part in (172, 82, 58)], x, y)
    return paint(64, 64, color)


def stone():
    dirt, dice = grain(2, 64, 64, 10), random.Random(9)
    points = [(dice.uniform(0, 64), dice.uniform(0, 64), dice.uniform(0.75, 1.1)) for _ in range(16)]

    def color(x, y):
        near = sorted((math.hypot(min(abs(x - px), 64 - abs(x - px)), min(abs(y - py), 64 - abs(y - py))), tone) for px, py, tone in points)
        if near[1][0] - near[0][0] < 2.2:
            return dirt((52, 58, 66), x, y)
        return dirt([part * near[0][1] for part in (122, 134, 142)], x, y)
    return paint(64, 64, color)


def crate():
    dirt = grain(3, 64, 64, 8)

    def color(x, y):
        rim = min(x, y, 63 - x, 63 - y)
        if rim == 0 or rim == 8:
            return (70, 44, 24)
        if rim < 8:
            return dirt((188, 134, 76), x, y)
        if abs(x - y) < 5:
            return dirt((178, 124, 68), x, y)
        if abs(x - y) == 5:
            return (76, 48, 26)
        return dirt((120, 80, 44) if x % 12 == 3 else (154, 104, 56), x, y)
    return paint(64, 64, color)


LETTERS = {"E": "11111 10000 10000 11110 10000 10000 11111", "X": "10001 01010 00100 00100 00100 01010 10001",
           "I": "11111 00100 00100 00100 00100 00100 11111", "T": "11111 00100 00100 00100 00100 00100 00100"}


def sign():
    lit = set()
    for place, letter in enumerate("EXIT"):
        for row, line in enumerate(LETTERS[letter].split()):
            for column, dot in enumerate(line):
                if dot == "1":
                    lit |= {(6 + place * 14 + column * 2 + a, 14 + row * 2 + b) for a in range(2) for b in range(2)}
    for x in range(12, 52):                             # an arrow to the right, under the word
        lit |= {(x, y) for y in range(43, 47) if x < 42} | {(x, y) for y in range(34, 56) if x >= 40 and abs(y - 44.5) <= 52 - x}

    def color(x, y):
        rim = min(x, y, 63 - x, 63 - y)
        if rim < 2:
            return (225, 230, 225)
        return (245, 250, 240) if (x, y) in lit else (22, 112, 74)
    return paint(64, 64, color)


def tiles():
    def color(x, y):
        middle = math.hypot(x - 15.5, y - 15.5)
        corner = min(math.hypot(x - a, y - b) for a in (-0.5, 31.5) for b in (-0.5, 31.5))
        if x == 0 or y == 0:
            return (120, 128, 132)
        if corner < 9:
            return (38, 92, 128) if corner < 7 else (236, 230, 214)
        if middle < 7:
            return (206, 112, 62) if middle < 4.5 else (38, 92, 128)
        return (236, 230, 214) if (x // 4 + y // 4) % 2 else (222, 214, 194)
    return paint(32, 32, color)


def crystal():
    def color(x, y):
        dx, dy = abs(x - 15.5), abs(y - 15.5)
        if dx / 10 + dy / 15 > 1:
            return (255, 0, 255)                        # "nothing here"
        if dx / 10 + dy / 15 > 0.86:
            return (20, 90, 120)
        base = (150, 245, 255) if x < 12 else (90, 220, 240) if x < 20 else (40, 160, 200)
        return base if y < 16 else [part * 0.82 for part in base]
    return paint(32, 32, color)


def waves(seed, octaves=5):
    """Smooth hills and valleys in space. Asked on the surface of a ball, they have no seam and no squeezed poles."""
    dice = random.Random(seed)
    corner = {}

    def at(x, y, z):
        if (x, y, z) not in corner:
            corner[x, y, z] = random.Random(f"{seed} {x} {y} {z}").uniform(-1, 1)
        return corner[x, y, z]

    shift = [dice.uniform(10, 90) for _ in range(3)]

    def smooth(x, y, z):
        fx, fy, fz = math.floor(x), math.floor(y), math.floor(z)
        a, b, c = (t * t * (3 - 2 * t) for t in (x - fx, y - fy, z - fz))
        total = 0
        for i, wa in ((0, 1 - a), (1, a)):
            for j, wb in ((0, 1 - b), (1, b)):
                for k, wc in ((0, 1 - c), (1, c)):
                    total += wa * wb * wc * at(fx + i, fy + j, fz + k)
        return total

    def height(u, v, stretch=1.0, size=1.7):
        east, north = (u - 0.5) * 2 * math.pi, (0.5 - v) * math.pi
        x, y, z = math.sin(east) * math.cos(north), math.sin(north) * stretch, -math.cos(east) * math.cos(north)
        return sum(smooth(*(p * size * 2 ** o + s for p, s in zip((x, y, z), shift))) / 2 ** o for o in range(octaves))
    return height


def world():
    height = waves(21)

    def color(x, y):
        u, v = (x + 0.5) / 192, (y + 0.5) / 96
        h, cold = height(u, v), abs(v - 0.5) * 2
        if cold + h * 0.12 > 0.86:
            return (236, 242, 246)
        if h < 0.05:
            return (18, 58 + h * 40, 128 + h * 60)
        if h < 0.09:
            return (214, 196, 138)
        if h > 0.62:
            return (134, 116, 98)
        return (52, 128, 60) if cold > 0.28 or h > 0.4 else (150, 146, 74)
    return paint(192, 96, color)


def moon():
    height, dice = waves(4), random.Random(8)
    holes = []
    for _ in range(46):
        z, angle = dice.uniform(-1, 1), dice.uniform(0, 2 * math.pi)
        holes.append((math.sqrt(1 - z * z) * math.cos(angle), z, math.sqrt(1 - z * z) * math.sin(angle), dice.uniform(0.05, 0.22)))

    def color(x, y):
        u, v = (x + 0.5) / 192, (y + 0.5) / 96
        east, north = (u - 0.5) * 2 * math.pi, (0.5 - v) * math.pi
        place = (math.sin(east) * math.cos(north), math.sin(north), -math.cos(east) * math.cos(north))
        gray = 150 + 45 * height(u, v)
        for *middle, size in holes:
            away = math.dist(place, middle) / size
            if away < 0.8:
                gray -= 34
            elif away < 1:
                gray += 26
        return (gray, gray, gray * 0.96)
    return paint(192, 96, color)


def gas():
    height = waves(33, 4)
    bands = [(214, 178, 130), (182, 128, 88), (232, 208, 168), (196, 148, 104), (222, 190, 146)]

    def color(x, y):
        u, v = (x + 0.5) / 192, (y + 0.5) / 96
        place = v * 11 + height(u, v, 3.0, 2.4) * 0.9
        first, part = math.floor(place), place % 1
        a, b = bands[first % 5], bands[(first + 1) % 5]
        return [p + (q - p) * part for p, q in zip(a, b)]
    return paint(192, 96, color)


def pages():
    """{file: (picture, scale)}: what the pages show."""
    out = {}

    def play(folder):
        return canvas.lesson(f"{folder}/play.py")

    p = play("L8_pixels")
    out["L8_pixels/scene.png"] = p.draw(p.make()), 4
    p = play("L9_textures")
    out["L9_textures/scene.png"] = p.draw(p.make()), 4
    p = play("L10_wire_cube")
    out["L10_wire_cube/scene.png"] = p.draw(p.make()), 4
    p = play("L11_textured_cube")
    out["L11_textured_cube/scene.png"] = p.draw(p.make()), 4
    state = p.make() | {"now": 2, "left": 52.0, "up": 0.0, "away": 2.9}
    out["L11_textured_cube/swimming.png"] = beside(p.draw(state | {"deep": False}), p.draw(state)), 3
    p = play("L12_planet")
    out["L12_planet/scene.png"] = p.draw(p.make()), 4
    p = play("L13_maze_rays")
    out["L13_maze_rays/scene.png"] = p.draw(p.make() | {"x": 6.5, "y": 2.0, "view": 20.0}), 4
    state = p.make() | {"x": 6.5, "y": 3.6, "view": -90.0, "map": False}
    out["L13_maze_rays/fisheye.png"] = beside(p.draw(state | {"straight": False}), p.draw(state)), 3
    p = play("L14_maze_textures")
    out["L14_maze_textures/scene.png"] = p.draw(p.make() | {"x": 3.2, "y": 5.3, "view": -85.0}), 4
    p = play("L15_doom")
    out["L15_doom/scene.png"] = p.draw(p.make()), 4
    state = p.make() | {"x": 1.6, "y": 5.0, "view": -8.0, "map": False}
    out["L15_doom/order.png"] = beside(p.draw(state | {"ordered": False}), p.draw(state)), 3
    return out


def beside(left, right):
    return [a + [(255, 255, 255)] * 6 + b for a, b in zip(left, right)]


def main() -> None:
    course = Path(sys.argv[1]).resolve()
    pictures = {"brick": brick, "stone": stone, "crate": crate, "sign": sign, "tiles": tiles, "crystal": crystal, "world": world, "moon": moon, "gas": gas}
    for name, make in pictures.items():
        data = bmp(make())
        for root in (HERE, course):
            (root / T / "textures").mkdir(parents=True, exist_ok=True)
            (root / T / "textures" / f"{name}.bmp").write_bytes(data)
    for name, (picture, scale) in pages().items():
        data = canvas.to_png(picture, scale)
        assert len(data) < 60_000, f"{name}: {len(data):,} bytes"
        for root in (HERE, course):
            (root / T / name).parent.mkdir(parents=True, exist_ok=True)
            (root / T / name).write_bytes(data)
        print(f"{name}: {len(data):,} bytes")


if __name__ == "__main__":
    main()
