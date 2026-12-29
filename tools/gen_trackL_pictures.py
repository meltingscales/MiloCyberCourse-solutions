"""Draw the pictures of trackL's games (L1 to L7) into the course repo, or play the solved games.

    python tools/gen_trackL_pictures.py ../MiloCyberCourse            # writes the .svg files next to the lessons
    python tools/gen_trackL_pictures.py ../MiloCyberCourse --play L5  # opens the window of a game, with the rules from this repo

finished.svg is a real picture of each game: play.py plays some moves with the reference rules, and arcade.py's Scene saves what's on the screen.
The other pictures are diagrams, drawn below.
"""
import math
import random
import sys
from html import escape
from pathlib import Path

SOL = Path(__file__).resolve().parents[1] / "courses/trackL-gamesAndGraphics"
COURSE = Path(sys.argv[1]).resolve() / "courses/trackL-gamesAndGraphics"
sys.path.insert(0, str(COURSE))
import arcade  # noqa: E402

FOLDERS = {f"L{n}": name for n, name in enumerate(("L1_tic_tac_toe", "L2_never_loses", "L3_crates", "L4_mines", "L5_falling_blocks", "L6_bricks", "L7_life"), 1)}
INK, GREY, BLUE, RED, GREEN = "#16232f", "#5a6975", "#33506b", "#b3400e", "#2e7d4f"
LINE, SOFT_BLUE, SOFT_RED, SOFT_GREEN, SOFT_YELLOW = "#c4ced8", "#e3edf6", "#fde8dc", "#ddf0e2", "#fdf3d0"


def play(lesson):
    return arcade.load_game(COURSE / FOLDERS[lesson], SOL / FOLDERS[lesson])


# ---------------------------------------------------------------- the games themselves
def game_l1():
    game = play("L1").Play()
    for square in (4, 1, 0, 8, 6, 2, 3):
        game.click(square % 3 * 120 + 50, square // 3 * 120 + 50, "left")
    return game, "Tic-tac-toe: X has the three squares of the left column, and they are green"


def game_l2():
    game = play("L2").Play(1)
    game.key("3")
    game.key("v")
    for square in (0, 1):
        game.click(square % 3 * 120 + 50, square // 3 * 120 + 50, "left")
    return game, "The board after two moves each, with a forecast in each free square: draw or you lose"


def game_l3():
    game = play("L3").Play(1)
    for step in "rurrrd":
        game.key({"l": "left", "r": "right", "u": "up", "d": "down"}[step])
    return game, "The second level of Crates: a room with a wall in the middle, two crates, two goals and the player"


def game_l4():
    game = play("L4").Play(5)
    game.click(200, 200, "left")
    for x, y in ((0, 7), (0, 9), (6, 9), (3, 0)):
        game.click(x * 36 + 9, y * 36 + 9, "right")
    return game, "The mines game: a large open area with numbers at its border, and four flags"


def game_l5():
    """A simple player: it tries every turn and column, and takes the place that's lowest and leaves the fewest holes."""
    module = play("L5")
    game = module.Play(4)
    rules = module.blocks
    for _ in range(26):
        best = None
        cells = game.cells
        for turns in range(4):
            for x in range(-2, 10):
                if not rules.fits(game.well, rules.moved(cells, x, game.y)):
                    continue
                y = game.y
                while rules.fits(game.well, rules.moved(cells, x, y + 1)):
                    y += 1
                place = rules.moved(cells, x, y)
                holes = sum(1 for cx, cy in place for below in range(cy + 1, 20) if (cx, below) not in place and game.well[below][cx] == "")
                mark = (4 * holes - sum(cy for _, cy in place), turns, x)
                if best is None or mark < best[0]:
                    best = (mark, cells, x)
            cells = rules.turn(cells, game.size)
        _, game.cells, game.x = best
        game.key("space")
    for _ in range(5):
        game.key("down")
    return game, "Falling blocks: some rows at the bottom, a block on its way down, and on the right the next one and the points"


def game_l6():
    game = play("L6").Play()
    game.key("space")
    for n in range(1500):
        off = game.x + 6 - (game.paddle + 45 + 20 * math.sin(n))
        game.held = {"right"} if off > 5 else {"left"} if off < -5 else set()
        game.tick(0.016)
    return game, "Bricks: rows of colored bricks with gaps, the ball below them, and the paddle at the bottom"


def game_l7():
    game = play("L7").Play()
    game.key("4")
    for _ in range(100):
        game.step()
    return game, "Life: a pattern of small groups at the top, and three gliders that fly away from it to the bottom right"


# ---------------------------------------------------------------- the diagrams
class Diagram:
    def __init__(self, width, height, title):
        self.width, self.height, self.title, self.out = width, height, title, []

    def add(self, text):
        self.out.append("  " + text)

    def rect(self, x, y, w, h, fill="#ffffff", stroke=LINE, thick=1, dash="", round_=0):
        self.add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{round_}" fill="{fill}" stroke="{stroke}" stroke-width="{thick}"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")

    def text(self, x, y, text, size=15, color=INK, anchor="middle", bold=False):
        self.add(f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" fill="{color}" font-size="{size}"' + (' font-weight="bold"' if bold else "") + f">{escape(str(text))}</text>")

    def line(self, x1, y1, x2, y2, color=BLUE, thick=2, arrow=False, dash=""):
        self.add(f'<path d="M{x1:g} {y1:g} L{x2:g} {y2:g}" stroke="{color}" stroke-width="{thick}" fill="none"' + (f' marker-end="url(#{ {BLUE: "blue", RED: "red", GREEN: "green"}[color]})"' if arrow else "")
                 + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")

    def circle(self, x, y, r, fill, stroke="none", thick=1):
        self.add(f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{fill}" stroke="{stroke}" stroke-width="{thick}"/>')

    def svg(self):
        heads = "".join(f'<marker id="{name}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{color}"/></marker>'
                        for name, color in (("blue", BLUE), ("red", RED), ("green", GREEN)))
        return "\n".join([f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.width} {self.height}" width="{self.width}" height="{self.height}" font-family="Segoe UI, Arial, sans-serif">',
                          f"  <title>{escape(self.title)}</title>", f"  <defs>{heads}</defs>", f'  <rect width="{self.width}" height="{self.height}" fill="#ffffff"/>', *self.out, "</svg>", ""])


def mini_board(d, x, y, size, board, new=None):
    """A small tic-tac-toe board. new: the square that was just played."""
    for square in range(9):
        left, top = x + square % 3 * size, y + square // 3 * size
        d.rect(left, top, size, size, SOFT_YELLOW if square == new else "#ffffff", GREY)
        if board[square] != " ":
            d.text(left + size / 2, top + size * 0.72, board[square], size * 0.7, RED if board[square] == "X" else BLUE, bold=True)


def l1_board():
    d = Diagram(720, 260, "The numbers of the nine squares, and three of the lines that win: a row, a column and a diagonal")
    for part, (name, line) in enumerate((("the numbers", ()), ("a row: (3, 4, 5)", (3, 4, 5)), ("a column: (1, 4, 7)", (1, 4, 7)), ("a diagonal: (0, 4, 8)", (0, 4, 8)))):
        left = 20 + 175 * part
        for square in range(9):
            x, y = left + square % 3 * 50, 30 + square // 3 * 50
            d.rect(x, y, 50, 50, SOFT_GREEN if square in line else "#ffffff", GREEN if square in line else GREY, 2 if square in line else 1)
            d.text(x + 25, y + 32, square, 20, INK if not line or square in line else GREY)
        d.text(left + 75, 210, name, 15)
    d.text(360, 242, "The square in row r and column c has the number 3 * r + c, if you count rows and columns from 0.", 15, GREY)
    return d


def l2_tree():
    d = Diagram(860, 520, "A tree of boards. X can play three squares. After each one, O answers. The values go back up: minus 1, 0 and 1, and X takes the 1")
    start = ["X", "O", "X", "O", "O", "X", " ", " ", " "]

    def put(board, square, player):
        return [player if n == square else old for n, old in enumerate(board)]

    d.text(20, 50, "X's turn:", 15, RED, "start", True)
    d.text(20, 70, "take the best", 15, RED, "start")
    mini_board(d, 385, 24, 28, start)
    d.text(500, 60, "best of -1, 0 and 1", 15, RED, "start")
    d.text(500, 84, "value 1", 19, RED, "start", True)
    d.text(20, 210, "O's turn:", 15, BLUE, "start", True)
    d.text(20, 230, "take the worst", 15, BLUE, "start")
    d.text(20, 250, "one for X", 15, BLUE, "start")
    for x, square, words, value in ((190, 6, "worst of -1 and 0", "value -1"), (460, 7, "worst of 1 and 0", "value 0"), (735, 8, "X has won", "value 1")):
        d.line(427, 112, x + 42, 176, GREY, 1.5)
        mini_board(d, x, 180, 28, put(start, square, "X"), square)
        d.text(x + 42, 284, words, 15, GREY)
        d.text(x + 42, 306, value, 19, GREEN if value == "value 1" else RED if value == "value -1" else INK, bold=True)
    for parent, first, x, square, words, value in ((232, 6, 130, 7, "O has won", "value -1"), (232, 6, 270, 8, "in the end: draw", "value 0"),
                                                   (502, 7, 410, 6, "in the end: X wins", "value 1"), (502, 7, 560, 8, "in the end: draw", "value 0")):
        d.line(parent, 314, x + 36, 366, GREY, 1.5)
        mini_board(d, x, 370, 24, put(put(start, first, "X"), square, "O"), square)
        d.text(x + 36, 464, words, 14, GREY)
        d.text(x + 36, 484, value, 17, GREEN if value == "value 1" else RED if value == "value -1" else INK, bold=True)
    d.text(430, 510, "The new mark is yellow. The values travel from the bottom to the top.", 15, GREY)
    return d


def l3_push():
    d = Diagram(760, 330, "Four cases for one step to the right: free floor, a wall, a crate with free floor behind it, and a crate with a wall behind it")
    rows = [("free floor", ["p", "", ""], "yes", GREEN), ("a wall", ["p", "w", ""], "no", RED),
            ("a crate, and free floor behind it", ["p", "c", ""], "yes, and the crate moves too", GREEN),
            ("a crate, and a wall or another crate behind it", ["p", "c", "w"], "no", RED)]
    d.text(118, 26, "player", 14, GREY)
    d.text(178, 26, "front", 14, GREY)
    d.text(238, 26, "behind", 14, GREY)
    for n, (what, cells, answer, color) in enumerate(rows):
        y = 38 + 70 * n
        for m, cell in enumerate(cells):
            x = 88 + 60 * m
            d.rect(x, y, 56, 56, {"w": "#8a99a6", "c": SOFT_YELLOW}.get(cell, "#ffffff"), {"c": "#b9803f"}.get(cell, LINE), 2 if cell == "c" else 1)
            if cell == "c":
                d.line(x + 10, y + 10, x + 46, y + 46, "#b9803f")
                d.line(x + 46, y + 10, x + 10, y + 46, "#b9803f")
            if cell == "p":
                d.circle(x + 28, y + 28, 16, "#6bb7e0")
        d.text(300, y + 24, what, 16, INK, "start")
        d.text(300, y + 46, answer, 16, color, "start", True)
    return d


def l3_undo():
    d = Diagram(760, 250, "Above: three states that share one set of crates, so all three show the last place. Below: each state has a set of its own")
    for n, (name, places, color, note) in enumerate((("without a copy", ("(4, 2)", "(4, 2)", "(4, 2)"), RED, "undo shows the crate where it is now"),
                                                     ("with a copy", ("(2, 2)", "(3, 2)", "(4, 2)"), GREEN, "undo shows the crate where it was"))):
        y = 30 + 110 * n
        d.text(20, y + 34, name, 16, color, "start", True)
        d.text(20, y + 56, "history", 14, GREY, "start")
        for m, place in enumerate(places):
            x = 170 + 95 * m
            d.rect(x, y + 10, 85, 56, SOFT_RED if n == 0 else SOFT_GREEN, color, 1.5, round_=6)
            d.text(x + 42, y + 33, f"state {m}", 14)
            d.text(x + 42, y + 54, place, 15)
        d.text(475, y + 43, note, 15, INK, "start")
    return d


def l4_around():
    d = Diagram(760, 270, "Three boards. A cell in the middle has 8 neighbors, a cell at the edge has 5, and a cell in the corner has 3")
    for part, (cell, name) in enumerate((((2, 1), "in the middle: 8"), ((4, 2), "at an edge: 5"), ((0, 3), "in a corner: 3"))):
        left = 40 + 245 * part
        for y in range(4):
            for x in range(5):
                near = max(abs(x - cell[0]), abs(y - cell[1])) == 1
                d.rect(left + 40 * x, 40 + 40 * y, 40, 40, SOFT_YELLOW if (x, y) == cell else SOFT_BLUE if near else "#ffffff", GREY)
        d.text(left + 40 * cell[0] + 20, 40 + 40 * cell[1] + 26, f"{cell[0]},{cell[1]}", 15, bold=True)
        for x in range(5):
            d.text(left + 40 * x + 20, 32, x, 13, GREY)
        for y in range(4):
            d.text(left - 10, 65 + 40 * y, y, 13, GREY)
        d.text(left + 100, 230, name, 16)
    d.text(380, 257, "x goes from 0 to 4, and y from 0 to 3. What would be outside doesn't count.", 15, GREY)
    return d


def l4_flood():
    """The same steps as open_cells, with a small board: a mine at (4, 0) and one at (0, 2)."""
    d = Diagram(800, 300, "Four moments of the opening. The list of cells to look at grows and shrinks, until it's empty")
    rules = play("L4").rules
    width, height, mines, start = 5, 3, {(4, 0), (0, 2)}, (2, 0)
    opened, todo, moments = {start}, [start], []
    moments.append((set(opened), list(todo), "start"))
    while todo:
        x, y = todo.pop()
        if rules.count_mines(mines, x, y, width, height) == 0:
            for cell in rules.neighbors(x, y, width, height):
                if cell not in opened:
                    opened.add(cell)
                    todo.append(cell)
        moments.append((set(opened), list(todo), f"after looking at {(x, y)}"))
    chosen = [moments[0], moments[1], next(m for m in moments[2:] if len(m[0]) > len(moments[1][0])), moments[-1]]
    for part, (cells, todo, name) in enumerate(chosen):
        left = 22 + 197 * part
        for y in range(height):
            for x in range(width):
                number = rules.count_mines(mines, x, y, width, height)
                d.rect(left + 33 * x, 50 + 33 * y, 33, 33, SOFT_YELLOW if (x, y) in todo else "#ffffff" if (x, y) in cells else LINE, GREY)
                if (x, y) in mines:
                    d.circle(left + 33 * x + 16, 50 + 33 * y + 16, 6, RED)
                elif (x, y) in cells:
                    d.text(left + 33 * x + 16, 50 + 33 * y + 23, number, 16)
        d.text(left + 82, 34, name, 14)
        d.text(left + 82, 176, "on the list: " + str(len(todo)), 15, bold=True)
    d.rect(150, 205, 22, 22, LINE, GREY)
    d.text(182, 222, "closed", 15, INK, "start")
    d.rect(280, 205, 22, 22, SOFT_YELLOW, GREY)
    d.text(312, 222, "open, and still on the list", 15, INK, "start")
    d.rect(520, 205, 22, 22, "#ffffff", GREY)
    d.text(552, 222, "open, and done", 15, INK, "start")
    d.circle(161, 258, 6, RED)
    d.text(182, 263, "a mine (the player doesn't see it)", 15, INK, "start")
    return d


def l5_turn():
    d = Diagram(760, 300, "A shape of four cells in a box of 3 by 3, before and after a quarter turn. The cell (0, 0) goes to (2, 0)")
    cells = [(0, 0), (0, 1), (1, 1), (2, 1)]
    after = play("L5").blocks.turn(cells, 3)
    for left, shape, name in ((70, cells, "before"), (450, after, "after turn(cells, 3)")):
        for y in range(3):
            for x in range(3):
                here = (x, y) in shape
                number = shape.index((x, y)) if here else None
                d.rect(left + 64 * x, 50 + 64 * y, 64, 64, [SOFT_YELLOW, SOFT_BLUE, SOFT_GREEN, SOFT_RED][number] if here else "#ffffff", BLUE if here else LINE, 2 if here else 1)
                if here:
                    d.text(left + 64 * x + 32, 50 + 64 * y + 38, f"{x}, {y}", 17, bold=True)
        for n in range(3):
            d.text(left + 64 * n + 32, 42, n, 14, GREY)
            d.text(left - 14, 50 + 64 * n + 38, n, 14, GREY)
        d.text(left + 96, 272, name, 16)
    d.line(290, 146, 415, 146, BLUE, 3, True)
    d.text(352, 130, "(x, y) becomes", 14)
    d.text(352, 172, "(2 - y, x)", 16, bold=True)
    return d


def l5_rows():
    d = Diagram(760, 270, "Left: two places of a list lead to the same row, so a color shows up twice. Right: two rows, and the color is only in one")
    for left, shared, name, color in ((30, True, "[row] * 2: one row, twice", RED), (410, False, "two rows of their own", GREEN)):
        d.text(left + 160, 30, name, 17, color, bold=True)
        for n in range(2):
            d.rect(left, 60 + 70 * n, 84, 40, "#ffffff", GREY)
            d.text(left + 42, 85 + 70 * n, f"well[{n}]", 15)
            target = 104 + 22 * n if shared else 80 + 70 * n
            d.line(left + 84, 80 + 70 * n, left + 142, target, BLUE, 2, True)
        for n in ([0.5] if shared else [0, 1]):
            for x in range(4):
                filled = x == 1 and n != 1
                d.rect(left + 150 + 40 * x, 60 + 70 * n, 40, 40, "#6bb7e0" if filled else "#ffffff", BLUE, 1.5)
        d.text(left + 160, 212, "well[0][1] = \"blue\"", 15)
        d.text(left + 160, 236, "changes both" if shared else "changes only the first", 15, color)
    return d


def l6_sticks():
    d = Diagram(760, 260, "The ball sticks out of the left wall. Turning around each time makes it shake. Taking abs lets it fly away")
    for left, name, words, color in ((30, "vx = -vx", ("picture 1: turns to the right", "picture 2: still outside,", "so it turns to the left again"), RED),
                                     (410, "vx = abs(vx)", ("picture 1: to the right", "picture 2: still outside,", "and it goes on to the right"), GREEN)):
        d.text(left + 160, 30, name, 18, color, bold=True)
        d.rect(left + 40, 50, 12, 110, "#8a99a6", "none")
        d.text(left + 46, 178, "x = 0", 14, GREY)
        for n in range(2):
            x, y = left + 42 + 8 * n, 62 + 50 * n
            d.rect(x, y, 26, 26, SOFT_YELLOW, INK, 1.5)
            to_right = n == 0 or color == GREEN
            if to_right:
                d.line(x + 32, y + 13, x + 72, y + 13, GREEN, 3, True)
            else:
                d.line(x - 6, y + 13, x - 40, y + 13, RED, 3, True)
            d.text(left + 140, y + 18, words[n], 15, INK, "start")
        d.text(left + 140, 150, words[2], 15, INK, "start")
    d.text(380, 215, "In between, it has moved a bit, but not enough to be inside again.", 15, GREY)
    return d


def l6_overlap():
    d = Diagram(760, 250, "Three pairs of boxes: side by side, touching, and overlapping with a shared piece")
    pairs = (((40, 60, 70, 50), (140, 80, 80, 60), "a is completely left of b", "False", RED), ((290, 60, 70, 50), (360, 80, 80, 60), "they only touch", "False", RED),
             ((560, 60, 90, 60), (610, 80, 90, 60), "they share a piece", "True", GREEN))
    for a, b, name, answer, color in pairs:
        d.rect(*a, SOFT_BLUE, BLUE, 2)
        d.rect(*b, SOFT_YELLOW, "#b9803f", 2)
        middle = (a[0] + b[0] + b[2]) / 2
        if answer == "True":
            d.rect(610, 80, 40, 40, "#8fd0a5", GREEN, 2)
        d.text(a[0] + 20, a[1] + 26, "a", 17, BLUE, bold=True)
        d.text(b[0] + b[2] - 16, b[1] + b[3] - 12, "b", 17, "#8a5a20", bold=True)
        d.text(middle, 175, name, 15)
        d.text(middle, 200, answer, 18, color, bold=True)
    d.text(380, 236, "A shared piece that's higher than it's wide: the ball came from the side. Otherwise from above or below.", 14, GREY)
    return d


def l6_angles():
    d = Diagram(880, 340, "Left: an arrow with the length 1 at 40 degrees from straight up. It goes 0.64 to the right, that's the sine, and 0.77 up, that's the cosine. Right: the paddle with five angles")
    x0, y0, size, angle = 70, 260, 190, math.radians(40)
    x1, y1 = x0 + size * math.sin(angle), y0 - size * math.cos(angle)
    d.line(x0, y0, x0, y0 - size - 10, GREY, 1, dash="5 4")
    d.add(f'<path d="M{x0} {y0 - size} A{size} {size} 0 0 1 {x1:.1f} {y1:.1f}" stroke="{LINE}" stroke-width="1.5" fill="none"/>')
    d.add(f'<path d="M{x0} {y0 - 60} A60 60 0 0 1 {x0 + 60 * math.sin(angle):.1f} {y0 - 60 * math.cos(angle):.1f}" stroke="{INK}" stroke-width="1.5" fill="none"/>')
    d.text(x0 + 26, y0 - 72, "40°", 15)
    d.line(x0, y0, x1, y1, BLUE, 3, True)
    d.line(x1, y1, x1, y0, GREEN, 2.5)
    d.line(x0, y0, x1, y0, RED, 2.5)
    d.text(x1 + 10, (y0 + y1) / 2 + 5, "up: cos = 0.77", 15, GREEN, "start")
    d.text((x0 + x1) / 2 + 20, y0 + 22, "to the right: sin = 0.64", 15, RED)
    d.text(x0 + 62, y0 - 112, "length 1", 15, BLUE)
    d.text(170, 318, "an arrow with the length 1", 15, GREY)
    left, width, top = 500, 200, 260
    d.rect(left, top, width, 16, BLUE, "none")
    for part, name, place in ((0, "60° left", "-1"), (0.25, "30°", "-0.5"), (0.5, "0°", "0"), (0.75, "30°", "0.5"), (1, "60° right", "1")):
        x = left + width * part
        a = math.radians(60 * (2 * part - 1))
        length = 120 if part in (0, 0.5, 1) else 105
        d.line(x, top - 4, x + length * math.sin(a), top - 4 - length * math.cos(a), GREEN, 2.5, True)
        d.text(x + (length + 20) * math.sin(a), top - 12 - (length + 6) * math.cos(a), name, 14)
        d.text(x, top + 36, place, 14, GREY)
    d.text(left + 100, 318, "the place on the paddle, from -1 to 1", 15, GREY)
    return d


def l7_rules():
    d = Diagram(760, 240, "Four small boards. A cell with 1 neighbor dies, with 2 it lives on, with 4 it dies, and an empty cell with 3 comes to life")
    cases = ((True, [(0, 1)], "1 neighbor", "dies: too few"), (True, [(0, 0), (2, 1)], "2 neighbors", "lives on"),
             (True, [(0, 0), (1, 0), (2, 2), (0, 2)], "4 neighbors", "dies: too many"), (False, [(0, 0), (1, 0), (2, 1)], "empty, 3 neighbors", "comes to life"))
    for part, (alive, cells, name, result) in enumerate(cases):
        left = 35 + 185 * part
        for y in range(3):
            for x in range(3):
                middle = (x, y) == (1, 1)
                d.rect(left + 44 * x, 30 + 44 * y, 44, 44, "#7ddf9a" if (x, y) in cells or (middle and alive) else "#ffffff", GREY)
        d.rect(left + 44, 74, 44, 44, "none", RED, 3)
        d.text(left + 66, 190, name, 15)
        d.text(left + 66, 214, result, 16, GREEN if result in ("lives on", "comes to life") else RED, bold=True)
    return d


def l7_wrap():
    d = Diagram(560, 330, "A board that's 6 wide and 4 high. The cell (5, 1) at the right edge has three neighbors in column 0")
    width, height, cell = 6, 4, (5, 1)
    near = set(play("L7").life.around(*cell, width, height))
    left, top = 90, 60
    for y in range(height):
        for x in range(width):
            d.rect(left + 52 * x, top + 52 * y, 52, 52, SOFT_YELLOW if (x, y) == cell else SOFT_RED if (x, y) in near and x == 0 else SOFT_BLUE if (x, y) in near else "#ffffff", GREY)
            if (x, y) == cell or (x, y) in near:
                d.text(left + 52 * x + 26, top + 52 * y + 32, f"{x}, {y}", 15, bold=(x, y) == cell)
    for x in range(width):
        d.text(left + 52 * x + 26, top - 10, x, 14, GREY)
    for y in range(height):
        d.text(left - 14, top + 52 * y + 31, y, 14, GREY)
    y = top + 78
    d.line(left + 312, y, left + 352, y, RED, 3, True)
    d.text(left + 360, y - 12, "column 6", 15, RED, "start")
    d.text(left + 360, y + 8, "6 % 6 is 0", 15, RED, "start", True)
    d.line(left - 72, y, left - 30, y, RED, 3, True)
    d.text(280, 305, "What goes out on the right comes in on the left.", 15, GREY)
    return d


PICTURES = {
    "L1": {"finished": game_l1, "board": l1_board}, "L2": {"finished": game_l2, "tree": l2_tree}, "L3": {"finished": game_l3, "push": l3_push, "undo": l3_undo},
    "L4": {"finished": game_l4, "around": l4_around, "flood": l4_flood}, "L5": {"finished": game_l5, "turn": l5_turn, "rows": l5_rows},
    "L6": {"finished": game_l6, "sticks": l6_sticks, "overlap": l6_overlap, "angles": l6_angles}, "L7": {"finished": game_l7, "rules": l7_rules, "wrap": l7_wrap},
}


def main():
    if "--play" in sys.argv:
        return arcade.run(play(sys.argv[-1].upper()).Play())
    random.seed(1)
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


if __name__ == "__main__":
    main()
