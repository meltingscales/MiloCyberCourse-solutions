"""L16: GIVEN. MiloCraft, a small world of blocks.  py play.py

Walk: W A S D    Look: arrows, or drag with the mouse    Jump, swim: space
Dig: F    Build: E    Slot: 1 to 8, or Tab    Workshop: C    Map: M    Save: K    Load: L
P: picture (picture.png)    Esc: close

py play.py 1234     another world: any number up to 999999
py play.py small    fewer and bigger pixels, if it's slow (or big: more and smaller ones)
"""
import math
import random
import sys
from collections.abc import Callable, Sequence
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import block_kinds as blocks  # noqa: E402
import canvas  # noqa: E402
import standins  # noqa: E402

WIDTH, HEIGHT = 192, 120                                # the whole picture, with the texts
ZOOMS = {"small": 3, "big": 1}                          # so many pixels of the picture for one ray, to the right and down. Normally 2
EYE = 1.55                                              # from your feet to your eyes
WALK, TURN = 4.2, 110                                   # blocks and degrees per second
SKY, NIGHT = (150, 196, 232), (10, 14, 34)
FILE = "my_world.txt"
WHITE, GRAY, YELLOW, DARK = (245, 245, 245), (150, 156, 168), (255, 214, 90), (20, 22, 30)
FADES = 8                                               # steps from clear to "far away in the haze"

Place = tuple[int, int, int]                            # (x, y, z): a block, in whole numbers
World = dict[Place, str]                                # which block is where
Point3D = tuple[float, float, float]                    # (x, y, z): a place in space, or an arrow
mine, problems = SimpleNamespace(), {}


# ---------------- the world ----------------
def make_world(seed: int) -> World:
    many = blocks.WIDE // 8 + 1
    corners, world, rng = mine.corner_heights(seed, many), {}, random.Random(seed + 1)
    tops = {}
    for x in range(blocks.WIDE):
        for z in range(blocks.WIDE):
            names = mine.column(mine.height_at(corners, x, z))
            tops[x, z] = len(names)
            for y, name in enumerate(names):
                mine.set_block(world, (x, y, z), "crystal" if name == "stone" and y < 6 and rng.random() < 0.02 else name)
            for y in range(len(names), blocks.WATER):
                mine.set_block(world, (x, y, z), "water")
    for _ in range(26):
        x, z = rng.randrange(2, blocks.WIDE - 2), rng.randrange(2, blocks.WIDE - 2)
        middle = blocks.WIDE // 2
        if world.get((x, tops[x, z] - 1, z)) == "grass" and abs(x - middle) + abs(z - middle) > 5:
            for place, name in mine.tree(x, tops[x, z], z).items():
                if place not in world:
                    mine.set_block(world, place, name)
    return world


def top_of(world: World, x: int, z: int, below: int = blocks.TALL) -> int:
    """The first free height above the ground at (x, z)."""
    for y in range(below, 0, -1):
        if world.get((x, y - 1, z), "water") != "water":
            return y
    return 1


def start_place(world: World) -> Point3D:
    """Near the middle, on grass."""
    middle = blocks.WIDE // 2
    for away in range(middle):
        for x in range(middle - away, middle + away + 1):
            for z in (middle - away, middle + away):
                y = top_of(world, x, z)
                if world.get((x, y - 1, z)) == "grass":
                    return x + 0.5, float(y), z + 0.5
    return middle + 0.5, float(top_of(world, middle, middle)), middle + 0.5


def make() -> dict:
    global mine, problems
    mine, problems = standins.load(HERE)
    print(standins.report(problems) + "\n")
    seed = 3
    for word in sys.argv[1:]:
        if word.isdecimal():
            seed = int(word) % 1000000
    return new_state(seed)


def new_state(seed: int) -> dict:
    world = make_world(seed)
    x, y, z = start_place(world)
    state = {"seed": seed, "world": world, "start": dict(world), "x": x, "y": y, "z": z, "speed": 0.0, "view": 45.0, "tilt": -12.0,
             "bag": [None] * blocks.SLOTS, "slot": 0, "time": 0.0, "say": ("", 0.0), "workshop": False, "map": False, "mouse": None,
             "pixels": 2, "pictures": load_pictures(), "paint": {}, "day": 1.0, "water": True, "wait": 0.0}
    for word, pixels in ZOOMS.items():
        if word in sys.argv:
            state["pixels"] = pixels
    state["friend"] = (int(x) + 3, top_of(world, int(x) + 3, int(z) + 2), int(z) + 2)
    changed(state)
    done = sum(not problems[file] for file in list(standins.MILESTONES)[:7])
    say(state, f"{done} of 7 milestones run", 6)
    return state


def changed(state: dict) -> None:
    """After each change of the world: how high is the highest block (the rays stop there), and a new map."""
    state["highest"] = max((place[1] for place in state["world"]), default=0) + 1
    state["dry"] = {place: name for place, name in state["world"].items() if name != "water"}
    state["map_picture"] = None
    state["water"] = True


def say(state: dict, text: str, seconds: float = 3.0) -> None:
    state["say"] = (text, state["time"] + seconds)


def protected(state: dict, function: Callable, *values: object) -> canvas.Picture | None:
    """If one of YOUR functions crashes, its stand-in takes over, and the game goes on."""
    while True:
        try:
            return function(state, *values)
        except Exception as error:  # noqa: BLE001
            line = standins.give_up(mine, problems, error)
            if line is None:
                raise
            print(line)
            say(state, "an error: see the terminal", 5)


# ---------------- keys and time ----------------
def update(state: dict, held: set[str], seconds: float) -> None:
    protected(state, one_moment, held, seconds)


def one_moment(state: dict, held: set[str], seconds: float) -> None:
    state["time"] += seconds
    state["day"] = round(mine.daylight(state["time"]) * 16) / 16
    if state["workshop"]:
        return
    state["view"] = (state["view"] + TURN * seconds * (("right" in held) - ("left" in held))) % 360
    state["tilt"] = max(-89.0, min(89.0, state["tilt"] + TURN * 0.7 * seconds * (("up" in held) - ("down" in held))))
    ahead, aside = ("w" in held) - ("s" in held), ("d" in held) - ("a" in held)
    if ahead and aside:
        ahead, aside = ahead * 0.71, aside * 0.71
    cos, sin = math.cos(math.radians(state["view"])), math.sin(math.radians(state["view"]))
    dx, dz = (ahead * cos - aside * sin) * WALK * seconds, (ahead * sin + aside * cos) * WALK * seconds
    if mine.walks:
        with_weight(state, dx, dz, "space" in held, seconds)
    else:                                               # the stand-in: you glide over everything
        state["x"] = max(0.5, min(blocks.WIDE - 0.5, state["x"] + dx))
        state["z"] = max(0.5, min(blocks.WIDE - 0.5, state["z"] + dz))
        state["y"] = float(top_of(state["world"], int(state["x"]), int(state["z"])))
    state["wait"] += seconds
    if state["wait"] > 0.4:
        state["wait"] = 0.0
        slow_things(state)


def with_weight(state: dict, dx: float, dz: float, jump: bool, seconds: float) -> None:
    you, world = (state["x"], state["y"], state["z"]), state["world"]
    in_water = world.get((math.floor(you[0]), math.floor(you[1] + 0.4), math.floor(you[2]))) == "water"
    standing = state["speed"] <= 0 and mine.is_standing(world, you)
    if in_water:
        state["speed"] = 3.5 if jump else max(state["speed"] - 8 * seconds, -2)
    else:
        state["speed"] = mine.new_speed(state["speed"], seconds, standing, jump)
    dy = state["speed"] * seconds
    parts = max(1, math.ceil(max(abs(dx), abs(dy), abs(dz)) / 0.1))     # small steps, so that you can't fly through a block
    for _ in range(parts):
        before = you[1]
        you = mine.walk(world, you, (dx / parts, dy / parts, dz / parts))
        if dy and you[1] == before:                     # the ground, or your head
            state["speed"] = dy = 0
    state["x"], state["y"], state["z"] = you


def slow_things(state: dict) -> None:
    """Two or three times per second: the water, and your friend."""
    world = state["world"]
    if state["water"]:
        new = [place for place in mine.flow(world) if place not in world and mine.set_block(world, place, "water")]
        if new:
            changed(state)
        state["water"] = bool(new)
    x, y, z = state["friend"]
    if (x, y, z) in world or (x, y - 1, z) not in world:                # built in, or the ground is gone
        state["friend"] = (x, top_of(world, x, z), z)
    state["friend"] = mine.friend_step(world, state["friend"], (int(state["x"]), int(state["y"]), int(state["z"])))


def press(state: dict, key: str) -> None:
    protected(state, one_key, key)


def one_key(state: dict, key: str) -> None:
    if key == "c":
        if mine.crafts:
            state["workshop"] = not state["workshop"]
        else:
            say(state, "the workshop needs milestones 5 and 6")
    elif key == "m":
        state["map"] = not state["map"]
    elif key == "k":
        save(state)
    elif key == "l":
        load(state)
    elif key.isdecimal() and state["workshop"]:
        if 1 <= int(key) <= len(blocks.RECIPES):
            make_something(state, blocks.RECIPES[int(key) - 1])
    elif key.isdecimal():
        if 1 <= int(key) <= blocks.SLOTS:
            state["slot"] = int(key) - 1
    elif key == "tab" and mine.collects:
        state["slot"] = mine.next_slot(state["bag"], state["slot"], 1)
    elif key == "f" and not state["workshop"]:
        dig(state)
    elif key == "e" and not state["workshop"]:
        build(state)


def mouse(state: dict, x: int, y: int, first: bool) -> None:
    """Hold the left button and drag: that turns your head."""
    if not first and state["mouse"]:
        state["view"] = (state["view"] + (x - state["mouse"][0]) * 0.8) % 360
        state["tilt"] = max(-89.0, min(89.0, state["tilt"] - (y - state["mouse"][1]) * 0.8))
    state["mouse"] = (x, y)


# ---------------- dig, build, make ----------------
def aim(state: dict) -> tuple[Place, str, float] | None:
    """What's in the middle of the picture, and near enough? (place, side, distance), or None. Water doesn't stop you."""
    if not mine.first_person:
        return None
    return mine.cast(state["dry"], (state["x"], state["y"] + EYE, state["z"]), mine.direction(state["view"], state["tilt"]), blocks.REACH)


def dig(state: dict) -> None:
    hit = aim(state)
    if hit is None:
        say(state, "nothing in reach" if mine.first_person else "digging needs milestone 2")
        return
    block = mine.dig(state["world"], hit[0])
    if block is None:
        say(state, "that can't be dug" if "m4_dig" in problems and mine.builds else "digging needs milestone 4")
    elif mine.collects and not mine.add(state["bag"], block):
        say(state, "your bag is full")
    else:
        mine.set_block(state["world"], hit[0], "air")
        changed(state)


def build(state: dict) -> None:
    hit = aim(state)
    if not (mine.builds and mine.first_person):
        say(state, "building needs milestones 2 and 4")
        return
    if hit is None:
        say(state, "nothing in reach")
        return
    place = mine.place_in_front(hit[0], hit[1], mine.direction(state["view"], state["tilt"]))
    if not mine.can_build(state["world"], place, (state["x"], state["y"], state["z"])):
        say(state, "there's no room")
        return
    block = mine.take(state["bag"], state["slot"]) if mine.collects else "stone"        # without a bag: stones without an end
    if block is None:
        say(state, "this slot is empty")
        return
    mine.set_block(state["world"], place, block)
    changed(state)


def make_something(state: dict, recipe: dict) -> None:
    new = mine.craft(state["bag"], recipe, mine.add)
    if new is not None:
        state["bag"] = new
        say(state, f"{recipe['many']} {recipe['makes']}")
    elif mine.missing(state["bag"], recipe["needs"]):
        say(state, "something is missing")
    else:
        say(state, "no room in your bag")


# ---------------- save and load ----------------
def save(state: dict) -> None:
    if not mine.saves:
        say(state, "saving needs milestone 7")
        return
    you = tuple(round(state[part], 3) for part in "xyz")
    text = mine.to_text({"seed": state["seed"], "you": you, "bag": state["bag"], "blocks": mine.changes(state["start"], state["world"])})
    (HERE / FILE).write_text(text, encoding="utf-8")
    say(state, f"saved: {FILE}")


def load(state: dict) -> None:
    if not mine.saves:
        say(state, "loading needs milestone 7")
        return
    try:
        saved = mine.from_text((HERE / FILE).read_text(encoding="utf-8"), set(blocks.BLOCKS))
    except FileNotFoundError:
        say(state, "nothing saved yet")
        return
    except ValueError as error:                         # also UnicodeDecodeError: that isn't text at all
        print(f"{FILE}: {error}")
        say(state, f"broken file, {str(error)[:34]}", 6)
        return
    fresh = new_state(saved["seed"])
    for place, block in saved["blocks"].items():
        mine.set_block(fresh["world"], place, block)
    fresh["x"], fresh["y"], fresh["z"] = saved["you"]
    fresh["bag"] = saved["bag"]
    while mine.walks and fresh["y"] < blocks.TALL and not mine.is_free(fresh["world"], fresh["x"], fresh["y"], fresh["z"]):
        fresh["y"] = math.floor(fresh["y"]) + 1.0       # somebody wrote a place inside of a block: up, until there's room
    fresh.update(view=state["view"], tilt=state["tilt"], pixels=state["pixels"], time=state["time"])
    changed(fresh)
    say(fresh, "loaded")
    state.update(fresh)


# ---------------- the picture ----------------
def load_pictures() -> dict[str, canvas.Picture]:
    names = {name for three in blocks.BLOCKS.values() for name in three} | {"friend"}
    pictures = {name: canvas.load(HERE / "pictures" / f"{name}.bmp") for name in names}
    for name, picture in pictures.items():
        if len(picture) != 16 or len(picture[0]) != 16:
            raise canvas.Stop(f"pictures/{name}.bmp should have 16 x 16 pixels.")
    return pictures


def mix(first: Sequence[float], second: Sequence[float], part: float) -> canvas.Color:
    red, green, blue = [int(a + (b - a) * part) for a, b in zip(first, second)]
    return red, green, blue


def paint(state: dict, block: str, side: str, down: bool, fade: int) -> list[canvas.Color]:
    """The 256 colors of one side of a block, with light and haze. Each kind is made once, and then only looked up."""
    top, wall, bottom = blocks.BLOCKS[block]
    picture = state["pictures"][wall if side != "y" else top if down else bottom]
    bright = 1.0 if block in blocks.GLOWS else mine.light(side, -1 if down else 1) * state["day"]
    if fade == FADES:                                   # the block that you aim at
        return [(min(int(r * bright + 34), 255), min(int(g * bright + 34), 255), min(int(b * bright + 34), 255)) for row in picture for r, g, b in row]
    haze = max(0.0, (fade + 0.5) / FADES - 0.45) / 0.55
    sky = mix(NIGHT, SKY, state["day"])
    return [mix([part * bright for part in color], sky, haze) for row in picture for color in row]


def draw(state: dict) -> canvas.Picture:
    return protected(state, one_picture) or []


def one_picture(state: dict) -> canvas.Picture:
    if mine.first_person and not state["map"]:
        frame = view(state)
    else:
        frame = bird_view(state)
    on_top(frame, state)
    return frame


def view(state: dict) -> canvas.Picture:
    """One ray for each pixel. The arrow for it: ahead, and a bit to the right, and a bit up."""
    cast, face_uv, world = mine.cast, mine.face_uv, state["world"]
    size = state["pixels"]
    width, height = WIDTH // size, HEIGHT // size
    zoom = width * 0.72
    eye = ex, ey, ez = state["x"], state["y"] + EYE, state["z"]
    ax, ay, az = mine.direction(state["view"], state["tilt"])
    rx, _, rz = mine.direction(state["view"] + 90, 0)
    ux, uy, uz = mine.direction(state["view"], state["tilt"] + 90)
    if state["paint"].get("day") != state["day"]:
        state["paint"] = {"day": state["day"]}
    colors, far, fades = state["paint"], blocks.FAR, FADES / blocks.FAR
    sky = [mix(NIGHT, mix((228, 238, 244), SKY, min(i / 12, 1)), state["day"]) for i in range(40)]
    under = mix(NIGHT, SKY, state["day"])
    room = max(state["highest"] - ey, 0) + 0.001        # above the highest block, there's only sky: no need to fly farther
    hit = aim(state)
    target = hit[0] if hit else None
    dive = world.get((math.floor(ex), math.floor(ey), math.floor(ez))) == "water"
    if dive:                                            # with your eyes in the water, you see through it
        world = state["dry"]
    rows, depths = [], []
    for j in range(height):
        up = (height / 2 - j - 0.5) / zoom
        bx, by, bz = ax + ux * up, ay + uy * up, az + uz * up
        row, depth = [], []
        for i in range(width):
            right = (i + 0.5 - width / 2) / zoom
            dx, dz = bx + rx * right, bz + rz * right
            way = (dx, by, dz)
            found = cast(world, eye, way, min(far, room / by) if by > 0 else far)
            if found is None:
                row.append(sky[min(int(by * 40), 39)] if by > 0 else under)
                depth.append(99.0)
                continue
            place, side, distance = found
            u, v = face_uv((ex + dx * distance, ey + by * distance, ez + dz * distance), side)
            key = (world[place], side, by < 0, FADES if place == target else int(distance * fades))
            if key not in colors:
                colors[key] = paint(state, *key)
            row.append(colors[key][int(v * 16) % 16 * 16 + int(u * 16) % 16])
            depth.append(distance)
        rows.append(row)
        depths.append(depth)
    draw_friend(state, rows, depths, (ax, ay, az), (rx, 0, rz), (ux, uy, uz), zoom)
    if dive:
        rows = [[(r // 3, g // 2, min(b // 2 + 70, 255)) for r, g, b in row] for row in rows]
    if size == 1:
        return rows
    frame = []
    for row in rows:                                    # each ray becomes a small square of size x size pixels
        wide = [color for color in row for _ in range(size)]
        frame.extend(wide[:] for _ in range(size))
    return frame


def draw_friend(state: dict, rows: canvas.Picture, depths: list[list[float]], ahead: Point3D, right: Point3D, up: Point3D, zoom: float) -> None:
    """As the crystal in L14: where is it, seen from you? And then pixel by pixel: is it nearer than the block there?"""
    x, y, z = state["friend"]
    way = (x + 0.5 - state["x"], y + 0.45 + 0.08 * abs(math.sin(state["time"] * 5)) - state["y"] - EYE, z + 0.5 - state["z"])
    deep, aside, high = (sum(a * b for a, b in zip(way, arrow)) for arrow in (ahead, right, up))
    if deep < 0.3 or deep > blocks.FAR * 0.8:
        return
    height, width = len(rows), len(rows[0])
    size = max(round(zoom * 0.9 / deep), 1)
    left, top = round(width / 2 + zoom * aside / deep - size / 2), round(height / 2 - zoom * high / deep - size / 2)
    picture = state["pictures"]["friend"]
    for j in range(max(top, 0), min(top + size, height)):
        for i in range(max(left, 0), min(left + size, width)):
            color = picture[(j - top) * 16 // size][(i - left) * 16 // size]
            if color != (255, 0, 255) and deep < depths[j][i]:
                rows[j][i] = tuple(int(part * max(state["day"], 0.4)) for part in color)


def bird_view(state: dict) -> canvas.Picture:
    """The map: the highest block of each column. Higher ground is brighter."""
    if state["map_picture"] is None:
        tops, world = {}, state["world"]
        for (x, y, z), block in world.items():
            if y > tops.get((x, z), (-1, ""))[0]:
                tops[x, z] = (y, block)
        plain = {name: state["pictures"][three[0]] for name, three in blocks.BLOCKS.items()}
        plain = {name: [sum(color[k] for row in picture for color in row) // 256 for k in range(3)] for name, picture in plain.items()}
        frame, left = [[DARK] * WIDTH for _ in range(HEIGHT)], WIDTH // 2 - blocks.WIDE
        for (x, z), (y, block) in tops.items():
            color = tuple(min(int(part * (0.5 + y / 18)), 255) for part in plain[block])
            for i in range(4):
                frame[4 + z * 2 + i // 2][left + x * 2 + i % 2] = color
        state["map_picture"] = frame
    frame = [row[:] for row in state["map_picture"]]
    left = WIDTH // 2 - blocks.WIDE
    x, z = left + state["x"] * 2, 4 + state["z"] * 2
    cos, sin = math.cos(math.radians(state["view"])), math.sin(math.radians(state["view"]))
    for step in range(9):                               # you: a line in the direction where you look
        dot(frame, int(x + cos * step), int(z + sin * step), YELLOW)
    for i in range(9):
        dot(frame, int(x) - 1 + i % 3, int(z) - 1 + i // 3, WHITE)
    dot(frame, left + state["friend"][0] * 2, 4 + state["friend"][2] * 2, (255, 120, 90))
    return frame


def dot(frame: canvas.Picture, x: int, y: int, color: canvas.Color) -> None:
    if 0 <= y < HEIGHT and 0 <= x < WIDTH:
        frame[y][x] = color


# ---------------- texts and slots ----------------
# letters of 3 x 5 pixels: each number is one row, and its three bits are the three pixels
LETTERS = {letter: [int(row) for row in rows] for letter, rows in {
    "a": "25755", "b": "65656", "c": "34443", "d": "65556", "e": "74647", "f": "74644", "g": "34553", "h": "55755", "i": "72227", "j": "11152", "k": "55655",
    "l": "44447", "m": "57755", "n": "65555", "o": "25552", "p": "65644", "q": "25563", "r": "65655", "s": "34216", "t": "72222", "u": "55557", "v": "55552",
    "w": "55775", "x": "55255", "y": "55222", "z": "71247", "0": "75557", "1": "26227", "2": "71747", "3": "71317", "4": "55711", "5": "74717", "6": "74757",
    "7": "71122", "8": "75757", "9": "75717", ":": "02020", ",": "00024", ".": "00002", "-": "00700", "'": "22000", "_": "00007", "+": "02720", "=": "07070"}.items()}


def write(frame: canvas.Picture, x: int, y: int, text: str, color: canvas.Color = WHITE) -> None:
    box(frame, x - 1, y - 1, len(text) * 4 + 1, 7, DARK)
    for letter in text.lower():
        for j, bits in enumerate(LETTERS.get(letter, [0] * 5)):
            for i in range(3):
                if bits >> (2 - i) & 1:
                    dot(frame, x + i, y + j, color)
        x += 4


def box(frame: canvas.Picture, left: int, top: int, width: int, height: int, color: canvas.Color) -> None:
    left, width = max(left, 0), min(left + width, WIDTH) - max(left, 0)
    for y in range(top, top + height):
        frame[y][left:left + width] = [color] * width


def icon(frame: canvas.Picture, state: dict, name: str, x: int, y: int, size: int = 8) -> None:
    picture = state["pictures"][blocks.BLOCKS[name][0 if name == "grass" else 1]]
    for j in range(size):
        for i in range(size):
            dot(frame, x + i, y + j, picture[j * 16 // size][i * 16 // size])


def on_top(frame: canvas.Picture, state: dict) -> None:
    text, until = state["say"]
    if state["time"] < until:
        write(frame, 4, 4, text)
    if state["workshop"]:
        workshop(frame, state)
    elif mine.first_person and not state["map"]:
        for i in range(-3, 4):
            if i:
                dot(frame, WIDTH // 2 + i, HEIGHT // 2, WHITE)
                dot(frame, WIDTH // 2, HEIGHT // 2 + i, WHITE)
        hit = aim(state)
        if hit:
            name = state["world"][hit[0]]
            write(frame, WIDTH // 2 - len(name) * 2, HEIGHT - 24, name)
    if mine.collects:
        for number, slot in enumerate(state["bag"]):
            left = 8 + number * 22
            box(frame, left, HEIGHT - 16, 21, 13, WHITE if number == state["slot"] else GRAY)
            box(frame, left + 1, HEIGHT - 15, 19, 11, (52, 56, 68))
            if slot is not None:
                icon(frame, state, slot[0], left + 2, HEIGHT - 14)
                write(frame, left + 12, HEIGHT - 12, str(slot[1]))


def workshop(frame: canvas.Picture, state: dict) -> None:
    box(frame, 12, 12, 168, 84, (34, 38, 50))
    write(frame, 18, 17, "workshop: press a number. c: close", YELLOW)
    for number, recipe in enumerate(blocks.RECIPES):
        top, gone = 28 + number * 16, mine.missing(state["bag"], recipe["needs"])
        color = GRAY if gone else WHITE
        write(frame, 18, top, f"{number + 1}", color)
        icon(frame, state, recipe["makes"], 26, top - 2)
        needs = " + ".join(f"{many} {name}" for name, many in recipe["needs"].items())
        write(frame, 38, top, f"{recipe['many']} {recipe['makes']} = {needs}", color)
        if gone:
            write(frame, 38, top + 7, "missing: " + ", ".join(f"{many} {name}" for name, many in gone.items()), (232, 120, 96))


if __name__ == "__main__":
    print(__doc__)
    canvas.run("MiloCraft", make, draw, update, press, mouse)
