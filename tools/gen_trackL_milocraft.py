"""Generate L16 (MiloCraft) of trackL: the quiz, the small pictures of the blocks, and the pictures for the page (drawn by the finished game).

    python tools/gen_trackL_milocraft.py ../MiloCyberCourse      # writes all of them into both repos

All pictures of blocks are made here, by calculation. None of them comes from another game.
"""
import random
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parents[1]
T = "courses/trackL-gamesAndGraphics"
L = f"{T}/L16_milocraft"
sys.path[:0] = [str(HERE / "tools"), str(HERE / T), str(HERE / L)]
import canvas  # noqa: E402
from gen_course01 import answers_file, write  # noqa: E402

pixels = canvas.lesson("L8_pixels/pixels.py")

QUIZ = [
    ("q1", "Milestone 1. The corners of a piece of ground are 4 high on the left and 12 high on the right (at the top and at the bottom of the map).\n  How high is the ground a quarter of the way to the right?", "6 | six | 6.0", "The idea, part 2: three quarters of the left corner, and one quarter of the right one."),
    ("q2", "Milestone 1. You tell a friend only the number of your world. They start the same program with it. Do they see the same hills? (yes or no)", "yes", "The idea, part 1: where do the random numbers come from?"),
    ("q3", "Milestone 2 and 4. Your ray flies in the direction (0.2, -0.3, 0.9). It meets the block (10, 3, 6) through the side \"z\".\n  Which is the free place in front of it? Write it like (1, 2, 3).", "(10, 3, 5) | (10,3,5) | 10, 3, 5 | 10,3,5 | 10 3 5", "The idea, part 4: only z changes. And dz is above 0, so where did you come from?"),
    ("q4", "Milestone 3. A stone falls with 15 blocks per second. The game draws 5 pictures per second, and moves the stone once for each picture.\n  How many blocks does it move at once?", "3 | three | 3.0", "The idea, part 3: speed times time. One picture takes a fifth of a second."),
    ("q5", "Milestone 5. A slot holds 25. bag = [[\"earth\", 24], None, [\"earth\", 10]]   You add earth three times. What's in the slot in the middle then?\n  a) nothing   b) 1 earth   c) 2 earth", "a", "The idea, part 5: is there still room next to other earth?"),
    ("q6", "Milestone 5. A bag has 6 slots, and you're at slot 1. You go 3 slots to the left. Which number does the slot have?", "4 | four", "The idea, part 5: 1 - 3 is -2. What does the remainder make of that?"),
    ("q7", "Milestone 6. Why does craft work on a copy of the bag?\n  a) it's faster   b) if there's no room at the end, the old bag is still complete   c) a list can't be changed", "b", "The idea, part 6: what would you have lost in the middle of the work?"),
    ("q8", "Milestone 7. Somebody opens my_world.txt in an editor and writes 25 lamps into their own bag. Every line follows the rules. Does your program notice? (yes or no)", "no", "The idea, part 7: what can a check find out, and what can't it?"),
]


def computed():
    """The answers of the finished functions."""
    lessons = {name: canvas.lesson(f"L16_milocraft/{name}.py") for name in ("m1_world", "m4_dig", "m5_bag")}
    bag = [["earth", 24], None, ["earth", 10]]
    for _ in range(3):
        lessons["m5_bag"].add(bag, "earth")
    return {"q1": lessons["m1_world"].height_at([[4, 12], [4, 12]], 2, 3), "q3": lessons["m4_dig"].place_in_front((10, 3, 6), "z", (0.2, -0.3, 0.9)),
            "q4": 15 / 5, "q5": "a" if bag[1] is None else "b", "q6": lessons["m5_bag"].next_slot([None] * 6, 1, -3)}


def paint(seed, function, dirt=8):
    """A picture of 16 x 16 pixels, with the same small dirt on every run."""
    rng = random.Random(seed)
    return [[tuple(min(max(int(part + spot), 0), 255) for part in color) for color, spot in ((function(x, y), rng.uniform(-dirt, dirt)) for x in range(16))] for y in range(16)]


def wall(x, y, stone, gap):
    """Rows of bricks: every second row is moved by half a brick."""
    along = (x + (4 if y // 4 % 2 else 0)) % 8
    return gap if y % 4 == 3 or along == 7 else stone


def friend(x, y):
    """A small round robot with two eyes and an antenna. (255, 0, 255) means: nothing here."""
    middle = ((x - 7.5) / 6.6) ** 2 + ((y - 9) / 6) ** 2
    if y < 4 and x in (7, 8):
        return (240, 214, 90) if y < 2 else (90, 96, 112)
    if middle > 1:
        return (255, 0, 255)
    if y in (7, 8) and x in (4, 5, 10, 11):
        return (24, 30, 44)
    if y == 11 and 5 <= x <= 10 or y == 10 and x in (4, 11):
        return (24, 30, 44)
    return (236, 126, 84) if middle < 0.72 else (190, 90, 60)


def pictures():
    spots = random.Random(3)
    seeds = {(spots.randrange(16), spots.randrange(16)) for _ in range(34)}
    edge = [spots.choice((2, 3, 3, 4)) for _ in range(16)]
    grass, earth, stone = (96, 158, 66), (134, 96, 64), (128, 130, 136)
    out = {
        "grass": paint(1, lambda x, y: (112, 178, 76) if (x, y) in seeds else grass, 12),
        "grass_side": paint(2, lambda x, y: grass if y < edge[x] else (112, 80, 54) if (x, y) in seeds else earth),
        "earth": paint(3, lambda x, y: (112, 80, 54) if (x, y) in seeds else earth),
        "stone": paint(4, lambda x, y: (104, 106, 114) if (x, y) in seeds or (x * 3 + y * 7) % 23 == 0 else stone),
        "sand": paint(5, lambda x, y: (208, 190, 136) if (x, y) in seeds else (222, 206, 152), 6),
        "water": paint(6, lambda x, y: (86, 146, 214) if (y + x // 4 % 2 * 2) % 6 == 0 else (56, 112, 190), 5),
        "trunk": paint(7, lambda x, y: (82, 58, 38) if x in (0, 4, 9, 13) else (112, 80, 52), 7),
        "trunk_top": paint(8, lambda x, y: (82, 58, 38) if max(abs(x - 7.5), abs(y - 7.5)) > 7 else (150, 114, 74) if int(max(abs(x - 7.5), abs(y - 7.5))) % 2 else (176, 138, 92), 5),
        "leaves": paint(9, lambda x, y: (38, 88, 40) if (x * 5 + y * 3) % 7 < 2 else (56, 118, 52), 14),
        "crystal": paint(10, lambda x, y: (120, 232, 246) if abs(x - 8) + abs(y - 7) < 5 or abs(x - 3) + abs(y - 12) < 3 or abs(x - 13) + abs(y - 13) < 2 else (104, 108, 118)),
        "base": paint(11, lambda x, y: (52, 50, 62) if (x // 3 + y // 3) % 2 else (34, 32, 42), 10),
        "boards": paint(12, lambda x, y: (128, 92, 54) if y % 4 == 3 or (x == 7 and y // 4 % 2) or (x == 15 and not y // 4 % 2) else (186, 142, 88), 6),
        "bricks": paint(13, lambda x, y: wall(x, y, (168, 78, 60), (196, 186, 174))),
        "tiles": paint(14, lambda x, y: (92, 98, 110) if x % 8 == 7 or y % 8 == 7 else (176, 182, 192) if (x // 8 + y // 8) % 2 else (150, 156, 168), 4),
        "lamp": paint(15, lambda x, y: (110, 78, 40) if min(x, y, 15 - x, 15 - y) == 0 else (255, 244, 190) if max(abs(x - 7.5), abs(y - 7.5)) < 4 else (250, 208, 110), 4),
    }
    out["friend"] = [[friend(x, y) for x in range(16)] for y in range(16)]
    return out


# ---------------- the pictures for the page ----------------
def scenes():
    import play
    sys.argv = ["play.py"]
    play.print = lambda *words: None                       # the report about the milestones isn't needed here

    def quiet(state):
        state["say"] = ("", 0)
        return play.draw(state)

    state = play.make()
    built(state)
    play.changed(state)
    out = {"scene.png": (quiet(state), 4)}

    # the same place with 0, 1, a half 2, and all milestones
    stages, mine = [], play.mine
    table = {name: standin for _, functions in play.standins.MILESTONES.values() for name, standin, *_ in functions}
    keep = {name: getattr(mine, name) for name in table}

    def only(*names):
        for name in table:
            setattr(mine, name, keep[name] if name in names else table[name])
        mine.first_person = bool(mine.direction and mine.cast)
        mine.collects = False

    first = ("corner_heights", "height_at", "column", "tree", "set_block")
    for names in ((), first, first + ("direction", "cast"), first + ("direction", "cast", "face_uv", "light")):
        only(*names)
        fresh = play.new_state(3)
        fresh.update(friend=(1, 1, 1))
        stages.append(quiet(fresh))
    gap = [(255, 255, 255)] * 6
    rows = [a + gap + b for a, b in zip(stages[0], stages[1])] + [[(255, 255, 255)] * 390] * 6 + [a + gap + b for a, b in zip(stages[2], stages[3])]
    out["stages.png"] = rows, 2
    for name, function in keep.items():
        setattr(mine, name, function)
    mine.first_person = mine.collects = True
    state = play.make()
    state["bag"] = [["trunk", 3], ["earth", 12], ["sand", 1], ["boards", 2], None, None, None, None]
    state["workshop"] = True
    out["workshop.png"] = quiet(state), 3
    return out


def built(state):
    """A little house, for the first picture."""
    world, (x, z) = state["world"], HOUSE
    for i in range(-1, 6):
        for j in range(-1, 6):
            for y in range(8, 20):
                world.pop((x + i, y, z + j), None)
    for i in range(5):
        for j in range(5):
            world[x + i, 7, z + j] = "tiles"
            for up in range(3):
                if i in (0, 4) or j in (0, 4):
                    world[x + i, 8 + up, z + j] = "trunk" if i in (0, 4) and j in (0, 4) else "bricks" if up == 0 else "boards"
            world[x + i, 11, z + j] = "bricks"
    for up in range(2):
        world.pop((x, 8 + up, z + 2))                       # the door
    world.pop((x + 2, 9, z))                                # and a window
    world[x, 11, z + 2] = "lamp"
    state.update(EYE)
    state["bag"] = [["boards", 14], ["bricks", 7], ["tiles", 3], ["lamp", 1], ["earth", 25], None, None, None]


HOUSE = (26, 25)
EYE = {"x": 22.1, "y": 9.0, "z": 21.1, "view": 42.0, "tilt": -8.0, "friend": (24, 8, 25)}


def main() -> None:
    course = Path(sys.argv[1]).resolve()
    for key, value in computed().items():
        accepted = next(answer for name, _, answer, _ in QUIZ if name == key).split(" | ")
        assert str(value) in accepted, f"{key}: the finished function says {value}"
    roots = (HERE, course)
    for root in roots:
        write(root, f"{L}/quiz.txt", answers_file("L16", QUIZ, root == HERE))
    for name, picture in pictures().items():
        data = pixels.bmp_pixels(picture)
        for root in roots:
            (root / L / "pictures").mkdir(parents=True, exist_ok=True)
            (root / L / "pictures" / f"{name}.bmp").write_bytes(pixels.bmp_header(16, 16, len(data)) + data)
    for name, (frame, scale) in scenes().items():
        data = canvas.to_png(frame, scale)
        assert len(data) < 60_000, f"{name}: {len(data):,} bytes"
        for root in roots:
            (root / L / name).write_bytes(data)
        print(f"{name}: {len(data):,} bytes")


if __name__ == "__main__":
    main()
