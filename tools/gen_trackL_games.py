"""Generate the quizzes of trackL's games (L1 to L7).

    python tools/gen_trackL_games.py ../MiloCyberCourse        # writes the learner copies there, and the references here

The code (rules, play.py, arcade.py, demo.py) is written by hand. Questions about a piece of code or a number are checked below: CHECKS runs them.
In an accepted answer, | separates alternatives.
"""
import contextlib
import io
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
COURSE = Path(sys.argv[1]).resolve()
T = "courses/trackL-gamesAndGraphics"
sys.path.insert(0, str(HERE / "tools"))
from gen_course01 import answers_file, write  # noqa: E402


def code(intro: str, text: str) -> str:
    """A question with a piece of code under it."""
    return intro + "\n" + "\n".join("     " + line for line in text.strip().splitlines())


L1_LOOP = '''
def find(row):
    for a, b in [(0, 1), (1, 2), (2, 3)]:
        if row[a] == row[b]:
            return a
    return None

print(find(["X", " ", " ", "O"]))
'''
L2_CALLS = '''
def f(n):
    if n == 0:
        return 0
    return n + f(n - 1)

print(f(4))
'''
L3_COPY = '''
a = {1, 2}
b = a
c = set(a)
a.add(3)
print(len(b), len(c))
'''
L4_TODO = '''
goes_to = {"a": ["b", "c"], "b": [], "c": ["b", "d"], "d": [], "e": ["a"]}
seen = {"a"}
todo = ["a"]
while todo:
    here = todo.pop()
    for other in goes_to[here]:
        if other not in seen:
            seen.add(other)
            todo.append(other)
print(len(seen))
'''
L5_TABLE = '''
well = [["", "red", ""], ["blue", "", "green"]]
print(well[1][2])
'''
L6_ABS = '''
vx = -80
for picture in range(3):
    vx = abs(vx)
print(vx)
'''
L7_OR = '''
count = 7
if count == 2 or 3:
    print("lives")
else:
    print("dies")
'''

QUIZ = {
    "L1_tic_tac_toe": [
        ("q1", code("What does this print?", L1_LOOP), "1", "The idea, part 3: when are two entries \"the same\", although nobody has played there?"),
        ("q2", "The squares have the numbers 0 to 8, from the top left. Which number has the square in row 2 and column 0? (Rows and columns count from 0.)", "6", "The idea, part 1: how far do the numbers go up from one row to the next?"),
        ("q3", "Why should   is_legal   check the number of the square BEFORE it looks into the list?\n  a) it's faster   b) with a wrong number, the list gives an error, or another square   c) the order doesn't matter", "b", "The idea, part 2: what happens with board[9], and what with board[-1]?"),
        ("q4", "The ninth mark fills the last free square, and it makes three in a line. What is it?\n  a) a draw   b) a win   c) both", "b", "The idea, part 4: a draw has two conditions."),
        ("q5", "Two people play over the internet. Where must the program check if a move is allowed?\n  a) on the player's computer is enough   b) on the server   c) nowhere, the players know the rules", "b", "The idea, part 2: who can change the copy on a player's computer?"),
    ],
    "L2_never_loses": [
        ("q1", code("What does this print?", L2_CALLS), "10", "The idea, part 2: write down what each call gives back, and start with f(0)."),
        ("q2", "It's MY turn. My three moves lead to boards that are worth -1, 0 and -1 for me. What's this board worth?", "0", "The idea, part 3: whose turn is it, and what will that player choose?"),
        ("q3", "It's the OTHER one's turn. Their moves lead to boards that are worth 1, 0 and 1 for me. What's this board worth for me?", "0", "The idea, part 3: whose turn is it, and what will that player choose?"),
        ("q4", "A function calls itself, but has no case where it stops. What happens?\n  a) Python gives a RecursionError   b) it gives back None   c) Python doesn't allow you to write it", "a", "Look at the first row of \"Common mistakes\", and at The idea, part 2."),
        ("q5", "You try a move on the board, to look what happens. What must you do before you give back the answer?\n  a) nothing   b) take the mark away again   c) change the player", "b", "The idea, part 1: there's only one board."),
        ("q6", "Why doesn't a chess program do the same, until the end of the game?\n  a) chess has no winner   b) there are far too many possible games   c) chess programs don't use recursion", "b", "The idea, part 5: how did the number of boards grow here?"),
    ],
    "L3_crates": [
        ("q1", code("What does this print? (two numbers)", L3_COPY), "3 2 | 3, 2 | 3 and 2", "The idea, part 4: which line makes a copy, and which only a second name?"),
        ("q2", "The player stands at (5, 2) and goes up. What's the new place? (like   (1, 1)   )", "(5, 1) | 5, 1", "The idea, part 1: in which direction does y grow?"),
        ("q3", "The player at (1, 4) goes right. There's a crate at (2, 4). Which other place must be free?", "(3, 4) | 3, 4", "The idea, part 2: the place behind the crate."),
        ("q4", "Undo brings the player back, but the crates stay where they are. What's the reason?\n  a) the history is empty   b) all states share one set of crates   c) the crate stood on a goal", "b", "The idea, part 4: look at the upper half of the picture."),
        ("q5", "Which of these belongs into   state   , and not into   level   ?\n  a) the walls   b) the goals   c) the place of the player", "c", "The idea, part 3: what changes from step to step?"),
    ],
    "L4_mines": [
        ("q1", code("What does this print?", L4_TODO), "4", "The idea, part 4: play it on paper, with the list todo. Is there a way to e?"),
        ("q2", "A board is 9 wide and 9 high. How many neighbors has the cell (8, 3)?", "5", "The idea, part 2: is column 8 in the middle, or at an edge?"),
        ("q3", "The board is 9 wide. Which question is right for   x   ?\n  a) 0 < x and x < 9   b) 0 <= x and x <= 9   c) 0 <= x and x < 9", "c", "The idea, part 2: what's the first column, and what's the last?"),
        ("q4", "In   open_cells   , you forget to ask if a neighbor is open already. What happens?\n  a) too few cells open   b) the loop never ends   c) an IndexError", "b", "The idea, part 4: what would two neighbors with a zero do?"),
        ("q5", "You need 15 DIFFERENT cells by chance. What do you use?\n  a) 15 times rng.choice(cells)   b) rng.sample(cells, 15)   c) cells[0:15]", "b", "The idea, part 5: which one can take the same cell twice?"),
        ("q6", "A cell has the number 2, and exactly two closed cells next to it. All its other neighbors are open. What do you know?\n  a) one of the two is a mine   b) both are mines   c) nothing", "b", "The idea, part 3: what does the number count?"),
    ],
    "L5_falling_blocks": [
        ("q1", code("What does this print?", L5_TABLE), "green", "The idea, part 1: first the row, then the place in the row. Both count from 0."),
        ("q2", "The cell (1, 2) is in a box of size 3. The box makes a quarter turn to the right. Where is the cell now? (like   (2, 2)   )", "(0, 1) | 0, 1", "The idea, part 5: the new x is size - 1 - y, and the new y is the old x."),
        ("q3", "And (1, 2) in a box of size 4?", "(1, 1) | 1, 1", "The idea, part 5: the same rule, but with another size."),
        ("q4", "well = [[\"\"] * 10] * 20      Then you color one cell. What do you see?\n  a) one colored cell   b) a colored cell in all 20 rows   c) an error", "b", "The idea, part 4: how many rows did this really make?"),
        ("q5", "How does the game know that a block has landed?\n  a) it's at y = 19   b) it wouldn't fit one row further down   c) after 20 steps", "b", "The idea, part 3: the last paragraph."),
        ("q6", "A cell of a block is above the well, at y = -1. Why must   fits   not look into   well[y][x]   ?\n  a) that's an IndexError   b) it would look at the bottom row   c) it would be too slow", "b", "The idea, part 3: what's the index -1 for a list?"),
    ],
    "L6_bricks": [
        ("q1", code("What does this print?", L6_ABS), "80", "The idea, part 2: what does abs do with a number that's positive already?"),
        ("q2", "x = 50, and vx = -120 (pixels per second). Where's the ball after 0.25 seconds? (one number)", "20 | 20.0", "The idea, part 1: speed times time, and what does the minus mean?"),
        ("q3", "\"Two pixels per picture\": what goes wrong?\n  a) it only works to the right   b) on a faster computer, the ball is faster   c) nothing", "b", "The idea, part 1: do all computers show equally many pictures?"),
        ("q4", "A box goes from left = 20 to right = 50, another one from left = 40 to right = 90. How wide is the piece that they share?", "10", "The idea, part 4: from the bigger left side to the smaller right side."),
        ("q5", "The shared piece of ball and brick is 2 wide and 9 high. What turns around?\n  a) vx   b) vy   c) both", "a", "The idea, part 4: narrow and high. Where did the ball come from?"),
        ("q6", "An arrow with the length 1 points straight up, so its angle is 0. How much of it goes to the side: what's the sine of 0?", "0 | 0.0", "The idea, part 5: the list under the picture."),
    ],
    "L7_life": [
        ("q1", code("What does this print?", L7_OR), "lives", "The idea, part 1: how does Python read   count == 2 or 3   ?"),
        ("q2", "What's   (0 - 1) % 8   in Python?", "7", "The idea, part 3: the column before 0, on a board that's 8 wide."),
        ("q3", "An empty cell has 2 living neighbors. Does it live in the next generation? (yes or no)", "no", "The idea, part 1: the table has two rows for dead cells."),
        ("q4", "A living cell has 3 living neighbors. Does it live in the next generation? (yes or no)", "yes", "The idea, part 1: the second row of the table."),
        ("q5", "Why does   next_generation   fill a new set?\n  a) sets can't be changed   b) every cell has to count its neighbors on the old board   c) to save memory", "b", "The idea, part 2: what would the later cells see?"),
        ("q6", "On a board with wrap-around, how many neighbors has a cell in a corner?", "8", "The idea, part 3: is there still an edge?"),
    ],
}

CHECKS = {("L1_tic_tac_toe", "q1"): L1_LOOP, ("L2_never_loses", "q1"): L2_CALLS, ("L3_crates", "q1"): L3_COPY, ("L4_mines", "q1"): L4_TODO,
          ("L5_falling_blocks", "q1"): L5_TABLE, ("L6_bricks", "q1"): L6_ABS, ("L7_life", "q1"): L7_OR}


def solved(folder: str, module: str) -> dict:
    space: dict = {"__file__": str(HERE / T / folder / f"{module}.py"), "__name__": module}
    exec((HERE / T / folder / f"{module}.py").read_text(encoding="utf-8"), space)
    return space


def check_facts() -> None:
    answers = {(folder, q[0]): [a.strip() for a in q[2].split("|")] for folder, questions in QUIZ.items() for q in questions}
    for key, text in CHECKS.items():
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            exec(text, {"__name__": "quiz"})
        assert out.getvalue().strip() in answers[key], (key, out.getvalue(), answers[key])
    mines, blocks, bricks, life = solved("L4_mines", "mines"), solved("L5_falling_blocks", "blocks"), solved("L6_bricks", "bricks"), solved("L7_life", "life")
    facts = {("L4_mines", "q2"): len(mines["neighbors"](8, 3, 9, 9)), ("L5_falling_blocks", "q2"): blocks["turn"]([(1, 2)], 3)[0],
             ("L5_falling_blocks", "q3"): blocks["turn"]([(1, 2)], 4)[0], ("L6_bricks", "q2"): bricks["fly"](50, 0, -120, 0, 0.25)[0],
             ("L7_life", "q2"): (0 - 1) % 8, ("L7_life", "q3"): "yes" if life["lives_next"](False, 2) else "no",
             ("L7_life", "q4"): "yes" if life["lives_next"](True, 3) else "no", ("L7_life", "q6"): len(set(life["around"](0, 0, 9, 9)))}
    for key, value in facts.items():
        assert str(value) in answers[key], (key, value, answers[key])


def main() -> None:
    check_facts()
    for root, reference in ((COURSE, False), (HERE, True)):
        for folder, questions in QUIZ.items():
            write(root, f"{T}/{folder}/quiz.txt", answers_file(folder.split("_")[0], questions, reference))
    print(f"wrote {len(QUIZ)} quizzes into {COURSE} and {HERE}")


if __name__ == "__main__":
    main()
