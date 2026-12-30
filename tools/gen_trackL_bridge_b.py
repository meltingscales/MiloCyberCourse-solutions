"""Generate the quizzes and the pictures of trackL's L19 (backpack) and L20 (a saved game).

    python tools/gen_trackL_bridge_b.py ../MiloCyberCourse                # quizzes into both repos, pictures into the course repo
    python tools/gen_trackL_bridge_b.py ../MiloCyberCourse --play L19     # opens the window of a game, with the rules from this repo

The code and the pages are written by hand. finished.svg is a real picture of each game, played with the reference rules.
Questions about a piece of code or a value are checked below: CHECKS runs them, and check_facts asks the reference functions.
In an accepted answer, | separates alternatives.
"""
import contextlib
import io
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "tools"))
from gen_course01 import answers_file, write  # noqa: E402
from gen_trackL_pictures import BLUE, COURSE, GREEN, GREY, INK, LINE, RED, SOFT_BLUE, SOFT_GREEN, SOFT_RED, SOFT_YELLOW, SOL, Diagram, arcade  # noqa: E402

T = "courses/trackL-gamesAndGraphics"
FOLDERS = {"L19": "L19_backpack", "L20": "L20_save_file"}


def load(lesson: str):
    return arcade.load_game(COURSE / FOLDERS[lesson], SOL / FOLDERS[lesson])


# ---------------------------------------------------------------- the quizzes
def code(intro: str, text: str) -> str:
    """A question with a piece of code under it."""
    return intro + "\n" + "\n".join("     " + line for line in text.strip().splitlines())


L19_COPY = '''
box = [["tea", 2], None]
other = box.copy()
other[0][1] = 7
other[1] = ["milk", 1]
print(box[0][1], box[1])
'''
L19_ZERO = '''
number = 0
if number:
    print("there's room")
else:
    print("full")
'''
L20_RAISE = '''
def half(text):
    if text == "":
        raise ValueError("nothing there")
    return int(text) // 2

for text in ["8", "", "6"]:
    try:
        print(half(text), end=" ")
    except ValueError:
        print("no", end=" ")
'''
L20_REST = '''
word, *rest = "paint door dark green".split(" ")
print(len(rest), rest[1])
'''

QUIZ = {
    "L19_backpack": [
        ("q1", code("What does this print?", L19_COPY), "7 None", "The idea, part 4: copy() makes a new outer list. Which of the two changes is inside of a slot?"),
        ("q2", code("What does this print? (find_slot has just found slot number 0.)", L19_ZERO), "full", "The idea, part 1: is 0 true or false behind an if? That's why you ask for None."),
        ("q3", 'A slot has room for 5.   pack = [["rope", 5], None, ["rope", 3], ["bread", 1]]   One more rope comes. Which number does its slot have?', "2",
         "The idea, part 1: first look for a slot with rope that still has room. The first slot is number 0."),
        ("q4", 'pack = [["wood", 5], ["rope", 1], ["wood", 4]]   You take away 7 wood, from the front. How much wood is left in the last slot?', "2 | two",
         "The idea, part 2: how much does the first slot give, and how much do you still need then?"),
        ("q5", "how_many wants to call your function is_food itself. What do you write?\n  a) how_many(pack, is_food())   b) how_many(pack, is_food)   c) how_many(pack, \"is_food\")", "b",
         "The idea, part 3: with the brackets, it would run right here, and not in how_many."),
        ("q6", "A trade gives you 3 wood. Two of them fit in, and then the backpack is full. What does trade give back?\n  a) the copy with 2 wood   b) the old pack with 2 wood in it   c) None, and the old pack is as it was", "c",
         "The idea, part 5: all or nothing."),
    ],
    "L20_save_file": [
        ("q1", code("What does this print? (All in one line, with spaces.)", L20_RAISE), "4 no 3", "The idea, part 1: raise ends the function at once. And after the except block, the loop goes on."),
        ("q2", code("What does this print?", L20_REST), "3 dark", "The idea, part 3: the star collects everything that's left in a list. Its first place is 0."),
        ("q3", "low is 1 and high is 20. How many of these texts are refused?   1   20   21   0   7   x7", "3 | three", "The idea, part 2: low and high themselves are allowed."),
        ("q4", "Somebody opens the file, and writes   coins 9000   into it. Does your read_line refuse that? (yes or no)", "no", "The idea, part 6: does this line follow the rules?"),
        ("q5", "Line 5 of a file is broken, so from_text raises an error. What happens to the garden that you were playing in?\n"
               "  a) it stays as it was   b) it has the beds from the lines before line 5   c) it's empty", "a", "The idea, part 6: from_text makes a new garden. When does it take the place of the old one?"),
        ("q6", 'before = {"A1": 3, "B1": 5, "C1": 2}   after = {"A1": 3, "B1": 6, "D1": 2}   Which key is "gone"?', "C1", "The idea, part 5: what's only in before?"),
    ],
}
CHECKS = {("L19_backpack", "q1"): L19_COPY, ("L19_backpack", "q2"): L19_ZERO, ("L20_save_file", "q1"): L20_RAISE, ("L20_save_file", "q2"): L20_REST}


def refused(function, *values) -> bool:
    try:
        function(*values)
    except ValueError:
        return True
    return False


def check_facts() -> None:
    answers = {(folder, q[0]): [a.strip() for a in q[2].split("|")] for folder, questions in QUIZ.items() for q in questions}
    for key, text in CHECKS.items():
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            exec(text, {"__name__": "quiz"})
        assert out.getvalue().strip() in answers[key], (key, out.getvalue(), answers[key])
    b, s = load("L19").backpack, load("L20").savefile
    wood = [["wood", 5], ["rope", 1], ["wood", 4]]
    b.take_away(wood, "wood", 7)
    full = [["rope", 4], ["bread", 5], ["wood", 3]]
    facts = {("L19_backpack", "q3"): b.find_slot([["rope", 5], None, ["rope", 3], ["bread", 1]], "rope"), ("L19_backpack", "q4"): wood[2][1],
             ("L19_backpack", "q6"): "c" if b.trade(full, ("rope", 1, "wood", 3)) is None and full[2] == ["wood", 3] else "?",
             ("L20_save_file", "q3"): sum(refused(s.number_between, text, 1, 20) for text in ("1", "20", "21", "0", "7", "x7")),
             ("L20_save_file", "q4"): "yes" if refused(s.read_line, "coins 9000") else "no",
             ("L20_save_file", "q6"): s.compare({"A1": 3, "B1": 5, "C1": 2}, {"A1": 3, "B1": 6, "D1": 2})[2][0]}
    for key, value in facts.items():
        assert str(value) in answers[key], (key, value, answers[key])


# ---------------------------------------------------------------- the games themselves
def game_l19():
    game = load("L19").Play()
    for key in [*["space"] * 9, "2", "2", "3", "space", "space", "4"]:
        game.key(key)
    return game, "The market: five sellers with their offers, and under them a backpack with four slots"


def game_l20():
    with tempfile.TemporaryDirectory() as folder:
        shutil.copy(COURSE / FOLDERS["L20"] / "neighbor.txt", folder)
        game = load("L20").Play(Path(folder))
        for day in range(13):
            for x, column in enumerate("ABCD"):
                for y, row in enumerate("123"):
                    while game.x != x:
                        game.key("right")
                    while game.y != y:
                        game.key("down")
                    plant, age = game.garden["beds"].get(column + row, ("", 0))
                    if plant and age >= {"radish": 1, "lettuce": 3, "pumpkin": 6}[plant]:
                        game.key("space")
                    if game.garden["coins"] >= 3:       # sometimes the big ones, sometimes the quick ones
                        game.key("3" if (x + y + day) % 3 == 0 and game.garden["coins"] >= 8 else "2" if (x + day) % 3 else "1")
            game.key("enter")
        game.key("k")
        game.key("b")
    return game, "The garden: beds with plants, the day, the coins, and a message about line 3 of a file"


# ---------------------------------------------------------------- the diagrams
def slot(d: Diagram, x: float, y: float, content: list | None, fill: str = "#ffffff", stroke: str = GREY, thick: float = 1, width: int = 92) -> None:
    d.rect(x, y, width, 44, fill, stroke, thick, round_=4)
    d.text(x + width / 2, y + 28, "None" if content is None else f"{content[0]} {content[1]}", 16, GREY if content is None else INK)


def l19_slots() -> Diagram:
    d = Diagram(760, 300, "Where does one more rope go? Three backpacks: into the slot with rope that has room, into the first empty slot, or nowhere")
    d.text(20, 30, "One more rope. A slot has room for 5.", 17, INK, "start", True)
    rows = ([["rope", 5], None, ["rope", 3], None], 2, "same thing, still room"), ([["rope", 5], ["bread", 1], None, None], 2, "the first empty one"), ([["rope", 5], ["bread", 1], ["wood", 2], ["rope", 5]], None, "no room: None")
    for row, (pack, goal, words) in enumerate(rows):
        y = 74 + 78 * row
        for number, content in enumerate(pack):
            chosen = number == goal
            slot(d, 20 + 104 * number, y, content, SOFT_GREEN if chosen else "#ffffff", GREEN if chosen else GREY, 3 if chosen else 1)
            d.text(66 + 104 * number, y - 7, number, 13, GREY)
        d.text(452, y + 28, words if goal is None else f"slot {goal}: {words}", 16, RED if goal is None else GREEN, "start", True)
    return d


def l19_copy() -> Diagram:
    d = Diagram(800, 330, "Left: the quick copy is a second list that leads to the same slot. Right: the real copy has a slot of its own")
    for left, name, good in ((20, "quick = pack.copy()", False), (420, "a real copy", True)):
        color = GREEN if good else RED
        d.text(left, 30, name, 17, color, "start", True)
        for y, label in ((62, "pack"), (212, "quick" if not good else "real")):
            d.text(left, y + 28, label, 16, INK, "start", True)
            for number in range(2):
                d.rect(left + 60 + 62 * number, y, 62, 44, SOFT_BLUE, BLUE)
                d.text(left + 91 + 62 * number, y + 28, "None" if number else "", 15, GREY)
        if good:
            for y, number in ((62, 3), (212, 99)):
                d.circle(left + 91, y + 22, 4, BLUE)
                d.line(left + 91, y + 22, left + 91, y + (60 if y == 62 else -16), BLUE)
                d.line(left + 91, y + (60 if y == 62 else -16), left + 222, y + (60 if y == 62 else -16), BLUE, arrow=True)
                slot(d, left + 226, y + (38 if y == 62 else -38), ["rope", number], SOFT_GREEN, GREEN, 2)
        else:
            for y in (62, 212):
                d.circle(left + 91, y + 22, 4, BLUE)
                d.line(left + 91, y + 22, left + 91, 142 if y == 62 else 176, BLUE)
                d.line(left + 91, 142 if y == 62 else 176, left + 222, 150 if y == 62 else 168, BLUE, arrow=True)
            slot(d, left + 226, 137, ["rope", 99], SOFT_RED, RED, 2)
        d.text(left, 296, "one slot with two ways to it" if not good else "two slots: 99 is only in the copy", 15, color, "start")
    return d


def l19_trade() -> Diagram:
    d = Diagram(860, 370, "A trade on a copy: pay, then put in. If everything worked, the copy becomes the new pack. If not, it's thrown away")

    def pack(x: int, y: int, slots: list, fill: str, stroke: str) -> None:
        for number, content in enumerate(slots):
            slot(d, x, y + 48 * number, content, fill, stroke, 2, 100)

    d.text(20, 30, "2 shells for 2 bread. The backpack has two slots, with room for 5 each.", 17, INK, "start", True)
    for row, (start, paid, after, good) in enumerate((([["shell", 2], ["bread", 4]], [None, ["bread", 4]], [["bread", 1], ["bread", 5]], True),
                                                      ([["shell", 3], ["bread", 4]], [["shell", 1], ["bread", 4]], [["shell", 1], ["bread", 5]], False))):
        y = 80 + 150 * row
        d.text(70, y - 10, "the old pack", 14, GREY)
        pack(20, y, start, SOFT_BLUE, BLUE)
        d.line(130, y + 46, 196, y + 46, BLUE, arrow=True)
        d.text(163, y + 34, "copy", 14, BLUE)
        d.text(254, y - 10, "paid", 14, GREY)
        pack(204, y, paid, SOFT_YELLOW, GREY)
        d.line(314, y + 46, 380, y + 46, BLUE, arrow=True)
        d.text(347, y + 34, "put in", 14, BLUE)
        d.text(438, y - 10, "both are in" if good else "only one fits", 14, GREEN if good else RED)
        pack(388, y, after, SOFT_GREEN if good else SOFT_RED, GREEN if good else RED)
        d.line(498, y + 46, 556, y + 46, GREEN if good else RED, arrow=True)
        d.text(566, y + 42, "the copy is the new pack" if good else "throw the copy away: None", 16, GREEN if good else RED, "start", True)
        d.text(566, y + 64, "" if good else "The old pack still has 3 shells.", 14, INK, "start")
    return d


def l20_raise() -> Diagram:
    d = Diagram(820, 330, "Four functions call each other. The innermost one raises an error. It goes back through read_line, up to the except in from_text")
    boxes = (("the game", "calls from_text", None), ("from_text", "try: ... except ValueError", GREEN), ("read_line", "no except here", None), ("number_between", "raise ValueError(...)", RED))
    for number, (name, words, color) in enumerate(boxes):
        x, y = 20 + 200 * number, 80
        d.rect(x, y, 160, 84, SOFT_GREEN if color == GREEN else SOFT_RED if color == RED else SOFT_BLUE, color or BLUE, 2, round_=6)
        d.text(x + 80, y + 34, name, 16, bold=True)
        d.text(x + 80, y + 60, words, 12.5, color or GREY)
        if number:
            d.line(x - 38, y + 26, x - 4, y + 26, BLUE, arrow=True)
    d.text(400, 40, "each one calls the next", 15, BLUE)
    d.add(f'<path d="M700 168 C700 250 300 250 300 172" stroke="{RED}" stroke-width="3" fill="none" stroke-dasharray="7 5" marker-end="url(#red)"/>')
    d.text(500, 262, "the error jumps back to the nearest except. read_line ends, too", 15, RED)
    d.text(410, 306, "from_text adds the number of the line, and raises again. The game catches that, and shows it.", 15, GREY)
    return d


def l20_line() -> Diagram:
    d = Diagram(820, 270, "The line lend atlas mia 14 becomes a first word and a list with three texts")
    d.text(20, 34, 'word, *rest = "lend atlas mia 14".split(" ")', 17, INK, "start", True)
    for number, text in enumerate(("lend", "atlas", "mia", "14")):
        x = 60 + 130 * number + (40 if number else 0)
        d.rect(x, 70, 110, 44, SOFT_YELLOW if number == 0 else SOFT_BLUE, GREY)
        d.text(x + 55, 98, f'"{text}"', 17)
        if number:
            d.text(x + 55, 142, f"rest[{number - 1}]", 15, GREY)
    d.text(115, 142, "word", 15, GREY)
    d.rect(222, 62, 386, 60, "none", BLUE, 2, "6 4")
    d.text(630, 98, "len(rest) is 3", 16, BLUE, "start", True)
    d.text(20, 186, "Two questions before you use a part:", 16, INK, "start", True)
    d.text(20, 214, "Is this a word that I know?     Is len(rest) what this word needs?", 16, INK, "start")
    d.text(20, 244, "And the parts are texts, also the 14.", 16, GREY, "start")
    return d


def l20_compare() -> Diagram:
    d = Diagram(760, 300, "Two dictionaries with prices side by side: ink is gone, paper has another value, pens are the same, and tape is new")
    d.text(250, 36, "before", 17, INK, bold=True)
    d.text(430, 36, "after", 17, INK, bold=True)
    rows = (("ink", 9, None, "gone: only in before", RED, SOFT_RED), ("paper", 4, 5, "changed: another value", "#8a5a00", SOFT_YELLOW),
            ("pens", 2, 2, "the same: in no list", GREY, "#ffffff"), ("tape", None, 3, "new: only in after", GREEN, SOFT_GREEN))
    for number, (name, old, now, words, color, fill) in enumerate(rows):
        y = 56 + 56 * number
        d.text(130, y + 28, name, 17, INK, "end", True)
        for x, value in ((175, old), (355, now)):
            d.rect(x, y, 150, 44, fill if value is not None else "#ffffff", GREY if value is not None else LINE, 1, "" if value is not None else "5 4")
            d.text(x + 75, y + 28, value if value is not None else "not there", 16 if value is not None else 14, INK if value is not None else GREY)
        d.text(530, y + 28, words, 16, color, "start", number != 2)
    return d


PICTURES = {"L19": {"finished": game_l19, "slots": l19_slots, "copy": l19_copy, "trade": l19_trade},
            "L20": {"finished": game_l20, "raise": l20_raise, "line": l20_line, "compare": l20_compare}}


def main() -> None:
    if "--play" in sys.argv:
        return arcade.run(load(sys.argv[-1].upper()).Play())
    check_facts()
    for root, reference in ((COURSE.parents[1], False), (HERE, True)):
        for folder, questions in QUIZ.items():
            write(root, f"{T}/{folder}/quiz.txt", answers_file(folder.split("_")[0], questions, reference))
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
