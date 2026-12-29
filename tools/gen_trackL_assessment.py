"""Generate the questions and the two pictures of trackL's assessment, L17. The code of the two games is written by hand.

    python tools/gen_trackL_assessment.py ../MiloCyberCourse              # writes the learner copies there, and the references here
    python tools/gen_trackL_assessment.py ../MiloCyberCourse --play a     # play a finished game (a or b)

Question number n is about the same lesson in both versions. computed() calculates the answers with the reference functions of the lessons.
In an accepted answer, | separates alternatives.
"""
import random
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parents[1]
COURSE = Path(sys.argv[1]).resolve()
T = "courses/trackL-gamesAndGraphics"
SOL = HERE / T
L17 = "L17_assessment"
sys.path[:0] = [str(HERE / "tools"), str(COURSE / T)]
import arcade  # noqa: E402
from gen_course01 import answers_file, write  # noqa: E402

MAP_A = """..#.
.##.
..#."""
MAP_B = """.#..
.##.
..#."""


def with_map(before, rows, after):
    return before + "\n" + "\n".join("     " + row for row in rows.splitlines()) + "\n" + after


FLOOD = "This is a map: a dot is free, and # is a wall. You start in the {} corner, and you can go left, right, up and down."
COUNT = "How many free places can you get to? The place where you start counts, too."

ASSESSMENT = {
    "a": [
        ("q1", "A board is 5 squares wide. Its squares have the numbers 0, 1, 2, ... row by row, as in tic-tac-toe. In which row is square 13? (The first row is row 0.)",
         "2 | two | row 2", "L1: divide by the width. How often do 5 squares fit in front of it?"),
        ("q2", "Undo: the list `history` has 4 states in it. You press undo twice, and then you make one move. How many states are in the list now?",
         "3 | three", "L3: undo takes the last state away, and a move puts one at the end."),
        ("q3", with_map(FLOOD.format("top left"), MAP_A, COUNT), "5 | five", "L4: not over a corner. Draw it, and put a cross on each place that you get to."),
        ("q4", "You open an area with a to-do list, and now the list is empty. What do you know?\n  a) the board has no closed cells any more   b) every cell that you can get to was visited   c) there was a mistake in the loop",
         "b", "L4: each visited cell has put its neighbors on the list. What does it mean if nothing is left?"),
        ("q5", "Falling blocks: 3 full rows are taken out of the well. What do you have to do so that the well has its old height again?\n"
               "  a) add 3 empty rows at the bottom   b) add 3 empty rows at the top   c) nothing, a list keeps its length",
         "b", "L5: what was above the full rows comes down. Where is there room then?"),
        ("q6", "You want to turn a piece a quarter turn to the LEFT, but you only have a function that turns it to the right. How often do you call it?",
         "3 | three", "L5: how many quarters make a whole turn?"),
        ("q7", "A ball flies 160 pixels per second to the right. How many seconds does it need for 480 pixels?", "3 | three | 3 seconds | 3.0", "L6: the way is speed times time. Which of the three numbers is missing here?"),
        ("q8", "Two boxes are at the same height. The first one starts at x = 10 and is 30 pixels wide. The second one starts at x = 40 and is 20 wide. Do they overlap, with the rule of the lesson? (yes or no)",
         "no", "L6: where does the first one end? Touching isn't overlapping."),
        ("q9", "A board without an edge is 12 cells wide. You're in column 11, and you go 3 to the right. In which column are you now?", "2 | two | column 2", "L7: the remainder. 11 + 3 is 14, and then?"),
        ("q10", "Life: four living cells make a square, 2 by 2, and everything around it is empty. How many cells are alive after 100 generations?", "4 | four", "L7: count the neighbors of each living cell, and then of an empty one next to the square."),
        ("q11", "A BMP picture with 24 bits per pixel is 6 pixels wide and 2 pixels high. How many bytes do its two rows take together, with the extra bytes?",
         "40 | 40 bytes", "L8: first one row, 3 bytes per pixel. Then up to a number that can be divided by 4."),
        ("q12", "A texture is 16 pixels wide, and it's stretched over a wall that is 64 pixels wide. From which column of the texture does pixel 40 of the wall get its color?",
         "10 | ten | column 10", "L9: how far is it from the left edge (u)? Then u times the width of the texture, and cut off the rest."),
        ("q13", "A lamp post is 90 pixels high on the screen, and it's 2 meters away. How many meters away is it when it's 30 pixels high?", "6 | six | 6 meters | 6 m", "L10: a third as high means ... as far?"),
        ("q14", "The corners of a triangle have the colors (200, 0, 0), (0, 200, 0) and (0, 0, 200). At one point, the weights are 0.5, 0.5 and 0. Which color is there? Write it like (1, 2, 3).",
         "(100, 100, 0) | (100,100,0) | 100, 100, 0 | 100,100,0 | 100 100 0", "L11: mix each of the three parts by itself: each corner's number times its weight."),
        ("q15", "A planet: at one place, the arrow that points straight up from the ground is (0.6, 0.8, 0). The arrow to the sun is (0, 1, 0). How bright is it there, from 0 to 1?",
         "0.8 | .8 | 0,8", "L12: light is the dot product of the two arrows."),
        ("q16", "A ray starts at y = 6.75, and it goes UP on the map: dy is -0.5. How far does it fly until the next y line?", "1.5 | 1,5 | 1 1/2", "L13: which whole number comes next if y gets smaller? The way to it, divided by how much you do per 1 of flying."),
        ("q17", "You stand at (2, 3) on the map and look to the right (+x). y grows down. A crystal is at (5, 2). Where is it, seen from you?\n  a) 3 ahead and 1 to the left   b) 3 ahead and 1 to the right   c) 1 ahead and 3 to the left",
         "a", "L14: draw the map, and turn the paper until you look up. y = 2 is above y = 3."),
        ("q18", "A tree of walls: A is at the top, B is in front of A, and C is behind A. You stand in FRONT of A. In which order are the three painted? Write three letters.",
         "CAB | C A B | C, A, B | C,A,B", "L15: what's far comes first. Which side of A is far away from you?"),
    ],
    "b": [
        ("q1", "A board is 6 squares wide. Its squares have the numbers 0, 1, 2, ... row by row, as in tic-tac-toe. In which column is square 15? (The first column is column 0.)",
         "3 | three | column 3", "L1: go through the numbers row by row. What's left when the full rows are gone?"),
        ("q2", "Undo: the list `history` has only the first state in it. You press undo twice, and then you make two moves. How many states are in the list now?",
         "3 | three", "L3: what happens to the first state when somebody presses undo?"),
        ("q3", with_map(FLOOD.format("bottom left"), MAP_B, COUNT), "4 | four", "L4: not over a corner. Draw it, and put a cross on each place that you get to."),
        ("q4", "You open an area with a to-do list, and two neighbors have put the same cell on the list. What should happen when it comes out the second time?\n"
               "  a) skip it, because it was visited   b) visit it again, and put its neighbors on the list again   c) stop the loop",
         "a", "L4: why does your function remember which cells it has visited?"),
        ("q5", "Falling blocks: the well has 20 rows. 2 full rows are taken out, and somebody forgets to add new ones. What does well[18] give now?\n"
               "  a) an empty row   b) the lowest row   c) an IndexError",
         "c", "L5: how long is the list now, and what's the number of its last row?"),
        ("q6", "You turn a piece to the right, again and again. After how many quarter turns does EVERY piece look as it did at the beginning?",
         "4 | four", "L5: how many quarters make a whole turn?"),
        ("q7", "A game shows 60 pictures per second, and a ball moves 5 pixels from each picture to the next. How many pixels per second is that?", "300 | 300 pixels", "L6: speed is the way in ONE second. How many pictures are in it?"),
        ("q8", "Two boxes are at the same height. The first one starts at x = 20 and is 40 pixels wide. The second one starts at x = 59 and is 10 wide. Do they overlap, with the rule of the lesson? (yes or no)",
         "yes", "L6: where does the first one end, and where does the second one start?"),
        ("q9", "A board without an edge is 12 cells wide. You're in column 2, and you go 5 to the left. In which column are you now?", "9 | nine | column 9", "L7: the remainder. 2 - 5 is -3, and then?"),
        ("q10", "Life: three living cells stand in a row, side by side, and everything around them is empty. How many cells are alive in the next generation?", "3 | three", "L7: the two at the ends have one neighbor each. And which empty cells have three?"),
        ("q11", "A BMP picture with 24 bits per pixel is 7 pixels wide and 3 pixels high. How many bytes do its three rows take together, with the extra bytes?",
         "72 | 72 bytes", "L8: first one row, 3 bytes per pixel. Then up to a number that can be divided by 4."),
        ("q12", "A texture is 8 pixels wide, and it's stretched over a wall that is 40 pixels wide. From which column of the texture does pixel 17 of the wall get its color?",
         "3 | three | column 3", "L9: how far is it from the left edge (u)? Then u times the width of the texture, and cut off the rest."),
        ("q13", "A door is 40 pixels high on the screen, and it's 6 meters away. You go nearer, until it's 2 meters away. How many pixels high is it now?", "120 | 120 pixels", "L10: a third as far means ... as high?"),
        ("q14", "The corners of a triangle have the colors (200, 0, 0), (0, 200, 0) and (0, 0, 200). At one point, the weights are 0.5, 0 and 0.5. Which color is there? Write it like (1, 2, 3).",
         "(100, 0, 100) | (100,0,100) | 100, 0, 100 | 100,0,100 | 100 0 100", "L11: mix each of the three parts by itself: each corner's number times its weight."),
        ("q15", "A planet: at one place, the arrow that points straight up from the ground is (0, 0.8, 0.6). The arrow to the sun is (0, 0, 1). How bright is it there, from 0 to 1?",
         "0.6 | .6 | 0,6", "L12: light is the dot product of the two arrows."),
        ("q16", "A ray starts at x = 8.5, and it goes to the LEFT: dx is -0.2. How far does it fly until the next x line?", "2.5 | 2,5 | 2 1/2", "L13: which whole number comes next if x gets smaller? The way to it, divided by how much you do per 1 of flying."),
        ("q17", "You stand at (2, 3) on the map and look DOWN the map (+y). y grows down. A crystal is at (4, 7). Where is it, seen from you?\n  a) 4 ahead and 2 to the right   b) 4 ahead and 2 to the left   c) 2 ahead and 4 to the left",
         "b", "L14: draw the map, and turn the paper until you look up. On which side is the bigger x then?"),
        ("q18", "A tree of walls: A is at the top, B is in front of A, and C is behind A. You stand BEHIND A. In which order are the three painted? Write three letters.",
         "BAC | B A C | B, A, C | B,A,C", "L15: what's far comes first. Which side of A is far away from you?"),
    ],
}


def lesson(path):
    """One reference file of the track as a module, without a trace in sys.modules."""
    import importlib.util
    folder = str((SOL / path).parent)
    sys.path[:0] = [folder, str(SOL)]
    try:
        spec = importlib.util.spec_from_file_location("lesson_" + Path(path).stem, SOL / path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module
    finally:
        sys.path.remove(folder)
        sys.path.remove(str(SOL))


def computed():
    """(version, question, answer), calculated with the functions of the lessons."""
    crates, bricks, life = lesson("L3_crates/crates.py"), lesson("L6_bricks/bricks.py"), lesson("L7_life/life.py")
    blocks, pixels, textures = lesson("L5_falling_blocks/blocks.py"), lesson("L8_pixels/pixels.py"), lesson("L9_textures/textures.py")
    triangles, planet, rays = lesson("L11_textured_cube/triangles.py"), lesson("L12_planet/planet.py"), lesson("L13_maze_rays/rays.py")
    walls, bsp, trails = lesson("L14_maze_textures/walls.py"), lesson("L15_doom/bsp.py"), lesson(f"{L17}/b_trails/trails.py")
    yield "a", "q1", 13 // 5
    yield "b", "q1", 15 % 6
    for version, states, moves in (("a", 4, 1), ("b", 1, 2)):
        history = [{"player": (n, 0), "crates": set()} for n in range(states)]
        crates.undo(history)
        crates.undo(history)
        history += [{}] * moves
        yield version, "q2", len(history)
    for version, rows, start in (("a", MAP_A, (0, 0)), ("b", MAP_B, (0, 2))):
        stones = [(x, y) for y, row in enumerate(rows.splitlines()) for x, sign in enumerate(row) if sign == "#"]
        yield version, "q3", trails.room(start, {"you": stones, "computer": []}, 4, 3)
    piece = [(1, 0), (1, 1), (2, 1), (0, 2)]
    turned, shapes = piece, []
    for _ in range(4):
        turned = blocks.turn(turned, 3)
        shapes.append(sorted(turned))
    left = sorted((y, 3 - 1 - x) for x, y in piece)
    yield "a", "q6", shapes.index(left) + 1
    yield "b", "q6", shapes.index(sorted(piece)) + 1
    assert bricks.fly(0, 0, 160, 0, 3)[0] == 480 and bricks.fly(0, 0, 300, 0, 1 / 60)[0] == 5
    assert not bricks.overlap((10, 0, 30, 10), (40, 0, 20, 10)) and bricks.overlap((20, 0, 40, 10), (59, 0, 10, 10))
    yield "a", "q9", (11 + 3) % 12
    yield "b", "q9", (2 - 5) % 12
    alive = {(5, 5), (6, 5), (5, 6), (6, 6)}
    for _ in range(100):
        alive = life.next_generation(alive, 12, 12)
    yield "a", "q10", len(alive)
    yield "b", "q10", len(life.next_generation({(4, 5), (5, 5), (6, 5)}, 12, 12))
    yield "a", "q11", len(pixels.bmp_pixels(pixels.new_frame(6, 2, (1, 2, 3))))
    yield "b", "q11", len(pixels.bmp_pixels(pixels.new_frame(7, 3, (1, 2, 3))))
    yield "a", "q12", textures.resize([list(range(16))], 64, 1)[0][40]
    yield "b", "q12", textures.resize([list(range(8))], 40, 1)[0][17]
    yield "a", "q13", 90 * 2 // 30
    yield "b", "q13", 40 * 6 // 2
    corners = [(200, 0, 0), (0, 200, 0), (0, 0, 200)]
    for version, weights in (("a", (0.5, 0.5, 0)), ("b", (0.5, 0, 0.5))):
        yield version, "q14", tuple(round(triangles.mix(weights, [(corner[part], 0) for corner in corners])[0]) for part in range(3))
    yield "a", "q15", planet.light((0.6, 0.8, 0), (0, 1, 0))
    yield "b", "q15", planet.light((0, 0.8, 0.6), (0, 0, 1))
    yield "a", "q16", round(rays.to_next_line(6.75, -0.5), 9)
    yield "b", "q16", round(rays.to_next_line(8.5, -0.2), 9)
    assert [round(v) for v in walls.place(2, 3, 0, 5, 2)] == [3, -1]
    assert [round(v) for v in walls.place(2, 3, 90, 4, 7)] == [4, -2]
    front, back = ((0, 5), (10, 5), "B"), ((0, -5), (10, -5), "C")
    tree = bsp.build([((0, 0), (10, 0), "A"), front, back])
    for version, eye in (("a", (5, 9)), ("b", (5, -9))):
        yield version, "q18", "".join(wall[2] for wall in bsp.far_to_near(tree, eye))


# ---------------- the pictures: the finished games ----------------
def finished_a():
    game = arcade.load_game(COURSE / T / L17 / "a_bubbles", SOL / L17 / "a_bubbles").Play(17)
    rng = random.Random(3)
    while game.left() > 38:
        game.click(rng.randrange(game.width), rng.randrange(432), "left")
    return game, "The game Bubbles: red, blue and yellow bubbles at the bottom, and behind them a picture of a beach with a palm tree"


def finished_b():
    game = arcade.load_game(COURSE / T / L17 / "b_trails", SOL / L17 / "b_trails").Play()
    turns = {0: "down", 6: "right", 16: "up", 20: "right"}
    for step in range(23):
        if step in turns:
            game.key(turns[step])
        for _ in range(3):
            game.tick(0.05)
    assert game.winner is None
    return game, "The game Trails: a yellow and a blue trail with corners on a dark field, and in front of each driver a strip of light"


def joined(scene):
    """The picture behind the bubbles is made of thousands of small squares. Squares side by side with the same color become one."""
    shapes = []
    for shape in scene.shapes:
        last = shapes[-1] if shapes else None
        if last and shape[0] == last[0] == "rect" and shape[2] == last[2] and shape[4:] == last[4:] and last[1] + last[3] == shape[1]:
            shapes[-1] = ("rect", last[1], last[2], last[3] + shape[3], *last[4:])
        else:
            shapes.append(shape)
    scene.shapes = shapes
    return scene


GAMES = {"a": finished_a, "b": finished_b}


def main() -> None:
    if "--play" in sys.argv:
        folder = {"a": "a_bubbles", "b": "b_trails"}[sys.argv[-1]]
        return arcade.run(arcade.load_game(COURSE / T / L17 / folder, SOL / L17 / folder).Play())
    for version, key, value in computed():
        accepted = next(q[2] for q in ASSESSMENT[version] if q[0] == key)
        assert str(value) in [a.strip() for a in accepted.split("|")], f"{version} {key}: calculated {value}, accepted {accepted}"
    lessons = {version: [hint.split(":")[0] for *_, hint in questions] for version, questions in ASSESSMENT.items()}
    assert lessons["a"] == lessons["b"] and len(lessons["a"]) == 18
    assert set(lessons["a"]) == {f"L{n}" for n in range(1, 16)} - {"L2"}      # L2 is optional
    for root, reference in ((COURSE, False), (HERE, True)):
        for version, questions in ASSESSMENT.items():
            write(root, f"{T}/{L17}/quiz_{version}.txt", answers_file("L17", questions, reference))
    for version, finished in GAMES.items():
        game, title = finished()
        machine = arcade.Machine(game)
        text = joined(machine.picture()).svg(title)
        assert not machine.problem, machine.problem
        write(COURSE, f"{T}/{L17}/finished_{version}.svg", text)
    print(f"wrote 2 versions of the assessment into {COURSE} and {HERE}, and 2 pictures")


if __name__ == "__main__":
    main()
