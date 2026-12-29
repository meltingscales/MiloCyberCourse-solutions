"""Generate the question files of trackL's lessons L8 to L15 (graphics). L1 to L7: gen_trackL_games.py. The pictures: gen_trackL_pictures.py.

    python tools/gen_trackL_graphics.py ../MiloCyberCourse        # writes the learner copies there, and the references here

In an accepted answer, | separates alternatives. computed() holds the answers that the reference functions give: they're checked on each run.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parents[1]
T = "courses/trackL-gamesAndGraphics"
sys.path[:0] = [str(HERE / "tools"), str(HERE / T)]
import canvas  # noqa: E402
from gen_course01 import answers_file, write  # noqa: E402

QUIZ = {
    "L8_pixels": [
        ("q1", "Which pixel is frame[3][7]?\n  a) column 3 of row 7   b) column 7 of row 3   c) the 21st pixel", "b", "The idea, part 1: which of the two lists do you open first?"),
        ("q2", "You go one pixel DOWN on the screen. Which number changes, and how?\n  a) y gets 1 bigger   b) y gets 1 smaller   c) x gets 1 bigger", "a", "The idea, part 1: where is row 0?"),
        ("q3", "row = [0, 0]   frame = [row, row, row]   frame[1][0] = 5   How many fives do you see when you print the frame?", "3 | three", "The idea, part 2: how many lists are there really?"),
        ("q4", "A line goes from (2, 10) to (8, 13), both ends included. How many pixels does it have?", "7 | seven", "The idea, part 4: the longer way counts, and don't forget the first pixel."),
        ("q5", "A BMP file has 24 bits per pixel, and your picture is 5 pixels wide. How many bytes does one row take in the file, with the extra ones?", "16 | sixteen", "The idea, part 5: three bytes per pixel, and then up to a number that can be divided by 4."),
        ("q6", "You rename photo.bmp to photo.txt. Is it still a BMP picture inside? (yes or no)", "yes", "The idea, part 5: where does it say what kind of file it is?"),
    ],
    "L9_textures": [
        ("q1", "A texture is 40 pixels wide. In which column is u = 0.2?", "8 | eight | column 8", "The idea, part 2: u times the width."),
        ("q2", "And in which column is u = 3.5?", "20 | twenty | column 20", "The idea, part 3: throw away the whole turns first."),
        ("q3", "What is -0.25 % 1 in Python?\n  a) -0.25   b) 0.25   c) 0.75", "c", "The idea, part 3: the answer is never below 0. Which number is as far from the next whole number?"),
        ("q4", "A picture with 10 x 10 pixels becomes 30 x 30 with resize. How many pixels of the new picture get the color of ONE old pixel?", "9 | nine", "The idea, part 4: three times as wide, and three times as high."),
        ("q5", "The color (90, 160, 20) times 2. What comes out? Write it like (1, 2, 3).", "(180, 255, 40) | (180,255,40) | 180, 255, 40 | 180,255,40 | 180 255 40", "The idea, part 5: what's the biggest number that a color may have?"),
        ("q6", "Why does resize ask for the MIDDLE of each pixel, with + 0.5?\n  a) it's faster   b) the picture gets sharper   c) so that no side of the picture gets more than the other", "c", "The idea, part 4: look at the strip of four pixels that becomes one of two."),
    ],
    "L10_wire_cube": [
        ("q1", "cos of an angle is 1 and sin is 0. Which angle is it?\n  a) 0 degrees   b) 90 degrees   c) 180 degrees", "a", "The idea, part 2: where is the tip of the hand, if it only goes to the right?"),
        ("q2", "turn(0, 1, 90): the point (0, 1) makes a quarter turn. Where is it now?\n  a) (1, 0)   b) (-1, 0)   c) (0, -1)", "b", "The idea, part 2: put a = 0, b = 1, cos = 0 and sin = 1 into the two lines."),
        ("q3", "You turn a point around the y axis. Which of its three numbers stays the same?", "y | the y | y stays", "The idea, part 3: which way does the pole of a merry-go-round point?"),
        ("q4", "A tree is 60 pixels high on the screen. You go back until it's three times as far away. How many pixels high is it now?", "20 | twenty | 20 pixels", "The idea, part 4: three times as far, and ...?"),
        ("q5", "A screen is 200 x 100 pixels, zoom is 50. Where is the point (4, 1, 2) on it? Write x and y like (1, 2).", "(200, 25) | (200,25) | 200, 25 | 200,25 | 200 25 | (200.0, 25.0)", "The idea, part 4: calculate x / z and y / z first. And y goes the other way."),
        ("q6", "Are the corners (1, 1, -1) and (1, -1, 1) of the cube joined by an edge? (yes or no)", "no", "The idea, part 5: how many of the three numbers are different?"),
    ],
    "L11_textured_cube": [
        ("q1", "A cube has 6 sides. How many triangles do you need for the whole cube?", "12 | twelve", "The idea, part 1: how many triangles make a square?"),
        ("q2", "Two of the three weights are 0.2 and 0.5. What's the third one?", "0.3 | .3 | 0,3", "The idea, part 3: what do they make together?"),
        ("q3", "At a point, the weights are 1.1, 0.1 and -0.2. Is the point inside of the triangle? (yes or no)", "no", "The idea, part 3: what does a weight below 0 say?"),
        ("q4", "The weights are 0.5, 0.25 and 0.25. The three corners have u = 0, u = 1 and u = 0. What is u at this point?", "0.25 | .25 | 0,25 | 1/4", "The idea, part 4: each corner's u times its weight."),
        ("q5", "How many sides of a cube can you see at the same time, at most?", "3 | three", "The idea, part 5: turn a box in your hand. Which sides look at you?"),
        ("q6", "Half way between a corner that's near and one that's far away, on the screen. Which corner is this place closer to, on the real cube? (near or far)", "near | the near one | the near corner", "The idea, part 6: the road in the picture. Where was the middle really?"),
    ],
    "L12_planet": [
        ("q1", "What is the dot product of (1, 2, 3) and (4, 0, -1)?", "1 | one", "The idea, part 2: three products, added up."),
        ("q2", "Two arrows of length 1 have the dot product 0. How do they stand?\n  a) they point the same way   b) at a right angle   c) opposite ways", "b", "The idea, part 2: the table with the three cases."),
        ("q3", "unit((0, 3, 4)): what comes out? Write it like (1, 2, 3).", "(0, 0.6, 0.8) | (0,0.6,0.8) | 0, 0.6, 0.8 | (0.0, 0.6, 0.8) | (0, .6, .8)", "The idea, part 3: the length is the root of 3 * 3 + 4 * 4."),
        ("q4", "A ball has radius 5. Your ray passes its center at a distance of 3. How long is the part of the ray from the edge of the ball to the place nearest to the center?", "4 | four", "The idea, part 4: a right triangle with the long side 5 and one short side 3."),
        ("q5", "You look at the planet from the front. Which v has its equator?", "0.5 | .5 | 0,5 | 1/2 | half", "The idea, part 5: 0 is one pole, 1 is the other."),
        ("q6", "Why is one half of the planet nearly black?\n  a) its places look away from the sun   b) it's farther away   c) the map is dark there", "a", "The idea, part 6: what does a dot product below 0 say?"),
    ],
    "L13_maze_rays": [
        ("q1", "The screen is 320 pixels wide. How many rays do you need for one picture?", "320", "The idea, part 1: one for each ...?"),
        ("q2", "You're at x = 4.4, and dx is 0.2. How far do you fly until the next x line?", "3 | 3.0 | three", "The idea, part 2: how far is line 5 in x, and how much of that do you do per 1 of flying?"),
        ("q3", "You're at x = 4.4 again, and dx is -0.8. How far now?", "0.5 | .5 | 0,5 | half", "The idea, part 2: which line comes next, if you fly to the left?"),
        ("q4", "next_x is 2.7 and next_y is 2.1. Which kind of line do you cross first? (x or y)", "y | y line | a y line", "The idea, part 3: the nearer one."),
        ("q5", "A wall looks 80 pixels high. Then you walk until it's only a quarter as far away. How high does it look now?", "320 | 320 pixels", "The idea, part 4: four times as near, and ...?"),
        ("q6", "What goes wrong if you use the distance along the ray for the height, and not the distance ahead?\n  a) far walls get too dark   b) straight walls look bent   c) you can walk through walls", "b", "The idea, part 5: look at the two pictures."),
    ],
    "L14_maze_textures": [
        ("q1", "The ray hits a wall at (6.0, 3.25), side is \"x\", and dx is above 0. What is u?", "0.25 | .25 | 0,25", "The idea, part 1: along which of the two directions does this wall stand?"),
        ("q2", "The same place, but the ray came from the other side: dx is below 0. What is u now?", "0.75 | .75 | 0,75", "The idea, part 1: what has to happen, so that the picture isn't mirrored?"),
        ("q3", "You walk towards a wall that's to your right and ahead (45 degrees). With slide, you ...\n  a) stop   b) go along the wall   c) bounce back", "b", "The idea, part 3: the two halves of a step."),
        ("q4", "`place` gives ahead = -2 for a crystal. Where is it?\n  a) on your left   b) below the floor   c) behind you", "c", "The idea, part 4: what do the two numbers mean?"),
        ("q5", "A crystal is 5 ahead and covers columns 40 to 43. The walls there are 7, 7, 3 and 3 ahead. In how many of these columns do you see it?", "2 | two", "The idea, part 5: compare in each column."),
        ("q6", "In an online game, the server sends you the places of ALL players, also of those behind walls, and your computer hides them. Can a changed program show them? (yes or no)", "yes", "The idea, part 5: who decides what's hidden, and on whose computer?"),
    ],
    "L15_doom": [
        ("q1", "You paint three things on top of each other: a tree 9 m away, a car 4 m away, a house 20 m away. Which one do you paint first?", "house | the house", "The idea, part 2: what may be covered by the others?"),
        ("q2", "A wall goes from (0, 0) to (10, 0), and y grows down the map. Is the point (5, 3) in front of it or behind it? (front or behind)", "front | in front | in front of it", "The idea, part 3: walk from start to end. What's on your right?"),
        ("q3", "The two ends of a wall have the numbers 6 and -2 from `side`. What part of the way from start to end is the cut?\n  a) 1/4   b) 1/2   c) 3/4", "c", "The idea, part 4: s / (s - e), and minus a minus is plus."),
        ("q4", "You build a tree from 5 walls, and one of them gets cut into two on the way. How many walls are in the tree?", "6 | six", "The idea, part 5: every part is in the tree, exactly once."),
        ("q5", "You stand BEHIND the first wall of the tree. What do you paint first?\n  a) everything in front of that wall   b) the wall   c) everything behind it", "a", "The idea, part 6: on which side are you NOT?"),
        ("q6", "When is the tree built?\n  a) for each picture   b) each time you turn   c) once, before the game starts", "c", "The idea, part 5: what changes when you walk, the walls or your eye?"),
    ],
}


def computed():
    """Answers that the references calculate."""
    pixels, textures = canvas.lesson("L8_pixels/pixels.py"), canvas.lesson("L9_textures/textures.py")
    wire, triangles = canvas.lesson("L10_wire_cube/wire.py"), canvas.lesson("L11_textured_cube/triangles.py")
    planet, rays = canvas.lesson("L12_planet/planet.py"), canvas.lesson("L13_maze_rays/rays.py")
    walls, bsp = canvas.lesson("L14_maze_textures/walls.py"), canvas.lesson("L15_doom/bsp.py")
    row = [0, 0]
    shared = [row, row, row]
    shared[1][0] = 5
    yield "L8_pixels", "q3", sum(line.count(5) for line in shared)
    frame = pixels.new_frame(20, 20, 0)
    pixels.draw_line(frame, 2, 10, 8, 13, 1)
    yield "L8_pixels", "q4", sum(map(sum, frame))
    yield "L8_pixels", "q5", len(pixels.bmp_pixels(pixels.new_frame(5, 1, (1, 2, 3))))
    ruler = [list(range(40))]
    yield "L9_textures", "q1", textures.pick(ruler, 0.2, 0)
    yield "L9_textures", "q2", textures.pick(ruler, 3.5, 0)
    assert -0.25 % 1 == 0.75
    big = textures.resize([[y * 10 + x for x in range(10)] for y in range(10)], 30, 30)
    yield "L9_textures", "q4", sum(line.count(47) for line in big)
    yield "L9_textures", "q5", textures.shade((90, 160, 20), 2)
    assert [round(v) for v in wire.turn(0, 1, 90)] == [-1, 0]
    yield "L10_wire_cube", "q4", round(60 / 3)
    yield "L10_wire_cube", "q5", wire.project((4, 1, 2), 200, 100, 50)
    assert wire.edges([(1, 1, -1), (1, -1, 1)]) == []
    yield "L11_textured_cube", "q4", triangles.mix((0.5, 0.25, 0.25), [(0, 0), (1, 0), (0, 0)])[0]
    yield "L12_planet", "q1", planet.dot((1, 2, 3), (4, 0, -1))
    yield "L12_planet", "q3", planet.unit((0, 3, 4))
    yield "L12_planet", "q4", round(10 - planet.hit_ball((0, 0, 1), (3, 0, 10), 5))
    yield "L12_planet", "q5", planet.to_uv((0, 0, -1))[1]
    yield "L13_maze_rays", "q2", round(rays.to_next_line(4.4, 0.2), 9)
    yield "L13_maze_rays", "q3", round(rays.to_next_line(4.4, -0.8), 9)
    yield "L13_maze_rays", "q5", rays.wall_height(0.25, 80)
    yield "L14_maze_textures", "q1", walls.wall_u(6.0, 3.25, "x", 0.9, 0.1)
    yield "L14_maze_textures", "q2", walls.wall_u(6.0, 3.25, "x", -0.9, 0.1)
    yield "L14_maze_textures", "q5", len(walls.seen_columns(0, 3, 5, [7, 7, 3, 3]))
    assert bsp.side(((0, 0), (10, 0), ""), (5, 3)) > 0
    assert 6 / (6 - -2) == 3 / 4


def main() -> None:
    course = Path(sys.argv[1]).resolve()
    for name, key, value in computed():
        accepted = next(q[2] for q in QUIZ[name] if q[0] == key)
        assert str(value) in [a.strip() for a in accepted.split("|")], f"{name} {key}: calculated {value}, accepted {accepted}"
    for root, reference in ((course, False), (HERE, True)):
        for folder, questions in QUIZ.items():
            write(root, f"{T}/{folder}/quiz.txt", answers_file(folder.split("_")[0], questions, reference))
    print(f"wrote {len(QUIZ)} quizzes into {course} and {HERE}")


if __name__ == "__main__":
    main()
