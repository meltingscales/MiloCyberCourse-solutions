"""Generate the quizzes and the pictures of L18 (jump), L21 (hills) and L22 (digger) of trackL.

    python tools/gen_trackL_bridge_a.py ../MiloCyberCourse              # quizzes into both repos, pictures into the course repo
    python tools/gen_trackL_bridge_a.py ../MiloCyberCourse --play L22   # opens the finished game

The code (rules, play.py, demo.py) is written by hand. finished.svg is a real picture of each game, played with the reference rules. FACTS calculates the answers of the quizzes.
"""
import contextlib
import io
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "tools"))
from gen_course01 import answers_file, write  # noqa: E402
from gen_trackL_pictures import BLUE, COURSE, GREEN, GREY, INK, LINE, RED, SOFT_BLUE, SOFT_GREEN, SOFT_RED, SOFT_YELLOW, SOL, Diagram, arcade  # noqa: E402

T = "courses/trackL-gamesAndGraphics"
FOLDERS = {"L18": "L18_jump", "L21": "L21_hills", "L22": "L22_digger"}
RULES = {"L18": "jump", "L21": "hills", "L22": "digger"}


def play(lesson):
    return arcade.load_game(COURSE / FOLDERS[lesson], SOL / FOLDERS[lesson])


# ---------------------------------------------------------------- the quizzes
def code(intro: str, text: str) -> str:
    return intro + "\n" + "\n".join("     " + line for line in text.strip().splitlines())


L18_SPEED = '''
speed = 0
for picture in range(4):
    speed = min(speed + 4, 10)
print(speed)
'''
L21_POP = '''
world = {(2, 1): "rock"}
world.pop((2, 1), None)
world.pop((5, 5), None)
print(len(world), world.get((2, 1), "air"))
'''
L22_ANGLES = '''
import math
down = math.radians(-90)
left = math.radians(180)
print(round(math.sin(down)), round(math.cos(left)))
'''

QUIZ = {
    "L18": [
        ("q1", code("What does this print?", L18_SPEED), "10", "The idea, part 1: which of the two numbers does min take in the third round, and in the fourth?"),
        ("q2", "You jump: your speed is -5 now (y grows down, so you go up). GRAVITY is 30. What's your speed 0.1 seconds later?", "-2 | -2.0", "The idea, part 1: gravity adds 30 in a whole second. How much is that in a tenth?"),
        ("q3", "A box begins at x = 6.8 and is 0.7 wide. Which columns does it touch? Write them like  1, 2", "6, 7 | 6,7 | 6 and 7 | 6 7 | [6, 7] | [6,7]", "The idea, part 2: where does the box end? Then math.floor of both ends."),
        ("q4", "How many numbers are in   range(math.floor(2.5), math.floor(5.5) + 1)   ?", "4 | four", "The idea, part 2: the first one is 2. What's the last one, if the end of a range isn't included?"),
        ("q5", "You fall along a wall, and hold the key that runs INTO the wall. What happens with a step in two parts?\n  a) you hang in the air   b) you go on falling   c) you fly through the wall", "b", "The idea, part 3: which of the two parts has room?"),
        ("q6", "Something falls with 12 cells per second. The game makes 5 pictures per second, and only one step for each. How many cells long is one step?", "2.4", "The idea, part 4: speed times time. One picture takes a fifth of a second."),
    ],
    "L21": [
        ("q1", code("What does this print? (two things, with a space between them)", L21_POP), "0 air", "The idea, part 4: what does pop do if the key isn't there? And what does get give then?"),
        ("q2", "The post on the left is 8 high, the one on the right 16. How high is the ground a quarter of the way to the right?", "10 | 10.0 | ten", "The idea, part 2: the left one has the weight 0.75, the right one 0.25."),
        ("q3", "There's a post every 8 blocks, and the first one (number 0) is at column 0. Which number does the post to the left of column 19 have?", "2 | two", "The idea, part 2: which sign gives you how often 8 fits into 19?"),
        ("q4", "On a map, the two posts above you are 4 and 8 high, and the two below you 12 and 16. You're exactly in the middle of the four. How high is it?", "10 | 10.0 | ten", "The idea, part 3: mix the two above, then the two below. Then mix the results."),
        ("q5", "A friend has the same program, and should see the same hills. What's the least that you have to send?\n  a) a picture   b) the dictionary with all blocks   c) the seed", "c", "The idea, part 1: where do the random numbers come from?"),
        ("q6", "How often is \"rock\" in layers(9)?", "7 | seven", "The idea, part 4: 9 names, and the top two aren't rock."),
    ],
    "L22": [
        ("q1", code("What does this print? (two numbers, with a space between them)", L22_ANGLES), "-1 -1", "The idea, part 2: where does the arrow point at -90 degrees, and where at 180?"),
        ("q2", "A world is 10 blocks high, from y = 0 to y = 9, and y grows up. The screen counts its rows from the top, and the first one is 0. In which row of the screen are the blocks with y = 0?", "9 | nine", "The idea, part 1: where's the ground in the picture?"),
        ("q3", "A ray flies in the direction (-0.6, 0.8), and meets the block (4, 7) through the side \"x\". Which is the free place in front of it? Write it like (1, 2).", "(5, 7) | (5,7) | 5, 7 | 5,7 | 5 7", "The idea, part 4: only x changes. dx is below 0, so where did the ray come from?"),
        ("q4", "You take the line with `far` out of look. Then you look into the empty sky. What happens?\n  a) None comes back   b) the loop never ends   c) an error at once", "b", "The idea, part 3: what stops a ray that never meets a block?"),
        ("q5", "In space: the next x line is 2.4 away, the next z line 1.9, and next_y is math.inf. Which line comes first? (x, y or z)", "z", "The idea, part 5: which of the three numbers is the smallest?"),
        ("q6", "A beam is 10 meters long and points straight up (lift = 90). How many meters are left for the ground?", "0 | 0.0 | zero | none", "The idea, part 6: the cosine of 90 degrees."),
    ],
}


def printed(text: str) -> str:
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        exec(text, {"__name__": "quiz"})
    return out.getvalue().strip()


def check_facts() -> None:
    jump, hills, digger = (getattr(play(lesson), RULES[lesson]) for lesson in FOLDERS)
    facts = {
        ("L18", "q1"): printed(L18_SPEED), ("L18", "q2"): f"{jump.fall(-5, 0.1):g}", ("L18", "q3"): str(jump.cells(6.8, 0.7)), ("L18", "q4"): len(jump.cells(2.5, 3)), ("L18", "q6"): f"{12 / 5:g}",
        ("L21", "q1"): printed(L21_POP), ("L21", "q2"): f"{hills.mix(8, 16, 0.25):g}", ("L21", "q3"): 19 // 8, ("L21", "q4"): f"{hills.map_height([[4, 8], [12, 16]], 1, 1, 2):g}", ("L21", "q6"): hills.layers(9).count("rock"),
        ("L22", "q1"): printed(L22_ANGLES), ("L22", "q2"): 10 - 1 - 0, ("L22", "q3"): str(digger.in_front((4, 7), "x", (-0.6, 0.8))), ("L22", "q5"): digger.nearest(2.4, math.inf, 1.9),
        ("L22", "q6"): f"{abs(round(digger.beam(0, 90, 10)[0], 6)):g}",
    }
    answers = {(lesson, q[0]): [a.strip() for a in q[2].split("|")] for lesson, questions in QUIZ.items() for q in questions}
    for key, value in facts.items():
        assert str(value) in answers[key], (key, value, answers[key])


# ---------------------------------------------------------------- the games
def game_l18():
    game = play("L18").Play(1)
    for keys in ("R" * 7, "RJ", "R" * 9, "RJ", "R" * 6):        # over the two pits, with a coin
        if keys.endswith("J"):
            game.key("space")
        game.key("right")
        for _ in range(4 * len(keys.rstrip("J"))):
            game.tick(0.02)
    return game, "Jump: ground with two pits, small islands above it, coins, and a flag at the top on the right"


def game_l21():
    return play("L21").Play(7), "Hills from the side, with grass and one white top. Below them a map from above, with lakes, beaches, meadows and white mountains"


def game_l22():
    module = play("L22")
    game = module.Play(1)

    def wait(many=40):
        for _ in range(many):
            game.tick(0.02)

    def click(x, y, button="left"):
        game.click(int((x + 0.5) * module.SIZE), int((module.digger.ROWS - y - 0.5) * module.SIZE), button)

    wait(80)
    game.key("d")
    wait(38)
    game.key_up("d")
    wait()
    here = math.floor(game.x + 0.35)
    for _ in range(3):
        click(here, round(game.y) - 1)
        wait(30)
    click(here + 1, round(game.y))
    click(here + 2, round(game.y))
    click(here + 1, round(game.y) + 1)
    click(here + 2, round(game.y) + 1)
    click(here + 3, round(game.y), "right")
    game.said = ""
    game.angle = -12
    return game, "Digger: a hill from the side with gems in it. The yellow player has dug a shaft and a small cave, and aims at a brick on the right"


# ---------------------------------------------------------------- the diagrams
def l18_cells():
    d = Diagram(720, 330, "A body that is 0.7 wide and 0.9 high touches one, two or four cells")
    size = 74
    for number, (x, y, title) in enumerate(((0.15, 0.05, "1 cell"), (0.6, 0.05, "2 cells"), (0.6, 0.45, "4 cells"))):
        left, top = 48 + number * 230, 62
        for row in range(2):
            for column in range(2):
                hit = column in range(math.floor(x), math.floor(x + 0.7) + 1) and row in range(math.floor(y), math.floor(y + 0.9) + 1)
                d.rect(left + column * size, top + row * size, size, size, SOFT_YELLOW if hit else "#ffffff", GREY)
        for i in range(2):
            d.text(left + (i + 0.5) * size, top - 10, 4 + i, 14, GREY)
            d.text(left - 14, top + (i + 0.5) * size + 5, 7 + i, 14, GREY)
        d.rect(left + x * size, top + y * size, 0.7 * size, 0.9 * size, "#6bb7e0", BLUE, 2)
        d.text(left + size, top + 2 * size + 28, title, 17, INK, bold=True)
        d.text(left + size, top + 2 * size + 52, f"x: {4 + x:g} to {4.7 + x:g}", 14, GREY)
        d.text(left + size, top + 2 * size + 72, f"y: {7 + y:g} to {7.9 + y:g}", 14, GREY)
    d.text(360, 24, "Columns on top, rows on the left. Yellow: touched", 15, GREY)
    return d


def l18_slices():
    d = Diagram(720, 370, "One long step jumps over the floor, many short steps stop on it")
    size, top = 44, 50
    for left, title, places, color in ((60, "one step of 3.2", (1.0, 4.2), RED), (410, "steps of 0.3", (1.0, 1.3, 1.6, 1.9), GREEN)):
        d.text(left + 120, 28, title, 17, color, bold=True)
        for row in range(6):
            solid = row == 3
            d.rect(left, top + row * size, 240, size, "#d8c8b4" if solid else "#ffffff", LINE)
            d.text(left - 16, top + row * size + 27, row, 14, GREY)
        d.text(left + 195, top + 3 * size + 27, "floor", 15, INK)
        for number, y in enumerate(places):
            last = number == len(places) - 1
            d.rect(left + 60, top + y * size, 0.7 * size, 0.9 * size, "#6bb7e0" if last else "#e3edf6", BLUE if last else GREY, 2 if last else 1, "" if last else "4 3")
    d.line(135, top + 1.45 * size, 135, top + 4.5 * size, RED, 3, True)
    d.text(180, 345, "never in the floor, so nobody noticed", 15, RED)
    d.text(530, 345, "the next step is refused: you stand", 15, GREEN)
    return d


def l21_posts():
    d = Diagram(720, 340, "Random heights only at the posts, and mixed heights between them")
    heights, wide, base = [4.0, 9.0, 3.0], 38, 280
    mixed = [heights[x // 8] * (1 - x % 8 / 8) + heights[min(x // 8 + 1, 2)] * (x % 8 / 8) for x in range(17)]
    for x, height in enumerate(mixed):
        post = x % 8 == 0
        left = 36 + x * wide
        d.rect(left, base - int(height) * 24, wide - 4, int(height) * 24, "#f2c14e" if post else SOFT_GREEN, GREEN)
        d.text(left + 17, base + 20, x, 13, INK if post else GREY, bold=post)
    for number, height in enumerate(heights):
        d.text(36 + number * 8 * wide + 17, base - int(height) * 24 - 10, f"post {number}", 14, INK, bold=True)
        d.text(36 + number * 8 * wide + 17, base - 14, f"{height:g}", 17, INK, bold=True)
    d.text(30, 40, "column 2: a quarter of the way", 15, RED, "start", True)
    d.text(30, 62, "0.75 x 4 + 0.25 x 9 = 5.25", 15, RED, "start")
    d.line(36 + 2 * wide + 17, 72, 36 + 2 * wide + 17, base - 5 * 24 - 6, RED, 2, True)
    d.text(360, 326, "Yellow: random. Green: mixed from the two posts next to it, and int cuts off the decimals", 15, GREY)
    return d


def l21_four():
    d = Diagram(720, 400, "Between four posts: mix the top, mix the bottom, then mix both")
    left, top, size = 170, 70, 240
    d.rect(left, top, size, size, SOFT_GREEN, GREEN, 2)
    for x, y, height, anchor, dx in ((0, 0, 6, "end", -14), (1, 0, 10, "start", 14), (0, 1, 12, "end", -14), (1, 1, 4, "start", 14)):
        d.circle(left + x * size, top + y * size, 8, "#f2c14e", GREY)
        d.text(left + x * size + dx, top + y * size + 6, height, 19, INK, anchor, True)
    x = left + size * 0.75
    d.line(x, top, x, top + size, BLUE, 2, dash="5 4")
    for y, height in ((0, "9"), (1, "6")):
        d.circle(x, top + y * size, 6, BLUE)
        d.text(x, top + y * size + (-16 if y == 0 else 28), height, 17, BLUE, bold=True)
    d.circle(x, top + size / 3, 7, RED)
    d.text(x - 14, top + size / 3 + 6, "8", 19, RED, "end", True)
    for y, title, line, color in ((100, "1. top", "0.25 x 6 + 0.75 x 10 = 9", BLUE), (180, "2. bottom", "0.25 x 12 + 0.75 x 4 = 6", BLUE), (260, "3. both", "2/3 x 9 + 1/3 x 6 = 8", RED)):
        d.text(480, y, title, 16, color, "start", True)
        d.text(480, y + 24, line, 16, INK, "start")
    d.text(360, 385, "The point is three quarters of the way to the right, and a third of the way down", 15, GREY)
    return d


def l22_up():
    d = Diagram(720, 330, "The same blocks: in the world, y counts from the bottom, on the screen the rows count from the top")
    size, blocks = 44, {(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (3, 1), (4, 1), (4, 2)}
    for left, title, up in ((70, "in the world: y grows up", True), (430, "on the screen: rows grow down", False)):
        d.text(left + 110, 28, title, 17, INK, bold=True)
        for y in range(5):
            row = 4 - y
            for x in range(5):
                chosen = (x, y) == (3, 1)
                d.rect(left + x * size, 48 + row * size, size, size, SOFT_RED if chosen else "#d8c8b4" if (x, y) in blocks else "#ffffff", RED if chosen else LINE, 2 if chosen else 1)
            d.text(left - 18, 48 + row * size + 28, y if up else row, 15, BLUE, bold=True)
        d.line(left - 44, 48 + (212 if up else 8), left - 44, 48 + (8 if up else 212), BLUE, 3, True)
    d.text(180, 300, "the red block is (3, 1)", 15, RED)
    d.text(540, 300, "it's in row 5 - 1 - 1 = 3", 15, RED)
    return d


def l22_front():
    d = Diagram(720, 330, "The ray crosses grid lines, meets a block through a side, and the free place is in front of that side")
    size, bottom = 52, 290
    sy = lambda y: bottom - y * size  # noqa: E731
    for x in range(8):
        for y in range(5):
            fill = "#d8c8b4" if y == 0 or (x, y) in ((6, 1), (6, 2), (7, 1), (7, 2), (7, 3)) else SOFT_GREEN if (x, y) == (5, 2) else "#ffffff"
            d.rect(40 + x * size, sy(y + 1), size, size, fill, LINE)
    d.rect(40 + 6 * size, sy(3), size, size, SOFT_RED, RED, 3)
    eye, way = (1.5, 3.6), (0.95, -0.2)
    far = (6 - eye[0]) / way[0]
    lines = sorted([((x - eye[0]) / way[0], BLUE) for x in range(2, 7)] + [((3 - eye[1]) / way[1], RED)])
    d.line(40 + eye[0] * size, sy(eye[1]), 40 + 6 * size, sy(eye[1] + way[1] * far), INK, 3)
    d.circle(40 + eye[0] * size, sy(eye[1]), 7, "#f2c14e", INK, 2)
    for distance, color in lines:
        d.circle(40 + (eye[0] + way[0] * distance) * size, sy(eye[1] + way[1] * distance), 5, color)
    for y, title, line, color in ((80, "dig here: (6, 2)", "the block that the ray met", RED), (150, "build here: (5, 2)", "the last free place before it", GREEN), (220, "the side is \"x\"", "the last line was a blue one", BLUE)):
        d.text(480, y, title, 17, color, "start", True)
        d.text(480, y + 24, line, 15, GREY, "start")
    d.text(40 + 1.5 * size, sy(3.6) - 18, "eye", 15, INK)
    d.text(248, 316, "blue dots: x lines.   red dot: a y line", 14, GREY)
    return d


def l22_mast():
    d = Diagram(740, 340, "First the lift shares the beam into up and ground, then the turn shares the ground into east and north")
    # from the side
    d.text(180, 28, "1. from the side: lift", 17, INK, bold=True)
    x0, y0, long = 70, 270, 250
    end = (x0 + long * math.cos(math.radians(50)), y0 - long * math.sin(math.radians(50)))
    d.line(x0, y0, end[0], end[1], INK, 4)
    d.line(x0, y0, end[0], y0, GREEN, 4)
    d.line(end[0], y0, end[0], end[1], RED, 4)
    d.circle(x0, y0, 8, "#f2c14e", INK, 2)
    d.text(x0 + 58, y0 - 14, "50°", 15, INK)
    d.text(x0 + 50, y0 - 124, "10 long", 16, INK, bold=True)
    d.text(end[0] + 10, (y0 + end[1]) / 2, "up: 7.7", 16, RED, "start", True)
    d.text((x0 + end[0]) / 2, y0 + 26, "ground: 6.4", 16, GREEN, bold=True)
    d.text(180, 322, "10 x sin(50) and 10 x cos(50)", 15, GREY)
    # from above
    d.text(550, 28, "2. from above: turn", 17, INK, bold=True)
    x0, ground = 440, long * math.cos(math.radians(50)) * 1.25
    end = (x0 + ground * math.cos(math.radians(30)), y0 - ground * math.sin(math.radians(30)))
    d.line(x0, y0, end[0], end[1], GREEN, 4)
    d.line(x0, y0, end[0], y0, BLUE, 4)
    d.line(end[0], y0, end[0], end[1], BLUE, 4)
    d.circle(x0, y0, 8, "#f2c14e", INK, 2)
    d.text(x0 + 66, y0 - 12, "30°", 15, INK)
    d.text(x0 + 66, y0 - 68, "ground: 6.4", 16, GREEN, bold=True)
    d.text(end[0] + 10, (y0 + end[1]) / 2 + 5, "north: 3.2", 16, BLUE, "start", True)
    d.text((x0 + end[0]) / 2, y0 + 26, "east: 5.6", 16, BLUE, bold=True)
    d.text(550, 322, "6.4 x cos(30) and 6.4 x sin(30)", 15, GREY)
    return d


PICTURES = {"L18": {"finished": game_l18, "cells": l18_cells, "slices": l18_slices}, "L21": {"finished": game_l21, "posts": l21_posts, "four": l21_four},
            "L22": {"finished": game_l22, "up": l22_up, "front": l22_front, "mast": l22_mast}}


def main() -> None:
    if "--play" in sys.argv:
        return arcade.run(play(sys.argv[-1].upper()).Play())
    check_facts()
    for lesson, questions in QUIZ.items():
        for root, reference in ((COURSE.parents[1], False), (HERE, True)):
            write(root, f"{T}/{FOLDERS[lesson]}/quiz.txt", answers_file(lesson, questions, reference))
    for lesson, pictures in PICTURES.items():
        for name, draw in pictures.items():
            if name == "finished":
                game, title = draw()
                machine = arcade.Machine(game)
                text = machine.picture().svg(title)
                assert not machine.problem, machine.problem
            else:
                text = draw().svg()
            (COURSE / FOLDERS[lesson] / f"{name}.svg").write_bytes(text.encode("utf-8"))
    print(f"wrote {len(QUIZ)} quizzes and {sum(map(len, PICTURES.values()))} pictures")


if __name__ == "__main__":
    main()
