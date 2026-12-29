"""Prove that the grader catches typical wrong solutions of trackL's L8 to L15, one at a time, and show the message the learner gets.

    python tools/prove_trackL_graphics.py ../MiloCyberCourse          # needs pytest; exit code 1 if a wrong solution passes

Each case takes the right file, changes one thing (at its last place: the first one may be in the docstring), and runs one test on it.
"""
import shutil
import sys
import tempfile
from pathlib import Path

import pytest

SOL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(sys.argv[1]).resolve() / "grader"))
import helpers  # noqa: E402

helpers.SOLUTIONS = SOL
import test_trackL_graphics as T  # noqa: E402

turn_y, turn_x = (lambda: T.test_L10_turn_in_space("turn_y")), (lambda: T.test_L10_turn_in_space("turn_x"))

CASES = [  # (file, what's wrong, the right text, the wrong text, the test)
    (T.PIXELS, "all rows are the same list", "    frame = []\n    for y in range(height):\n        row = []\n        for x in range(width):\n            row.append(color)\n        frame.append(row)\n    return frame",
     "    return [[color] * width] * height", T.test_L8_new_frame),
    (T.PIXELS, "width and height swapped", "    for y in range(height):\n        row = []\n        for x in range(width):", "    for y in range(width):\n        row = []\n        for x in range(height):", T.test_L8_new_frame),
    (T.PIXELS, "forgets return", "        frame.append(row)\n    return frame", "        frame.append(row)", T.test_L8_new_frame),
    (T.PIXELS, "x first", "frame[y][x] = color", "frame[x][y] = color", T.test_L8_set_pixel),
    (T.PIXELS, "no check below 0", "0 <= y < len(frame) and 0 <= x < len(frame[0])", "y < len(frame) and x < len(frame[0])", T.test_L8_set_pixel),
    (T.PIXELS, "one too far", "0 <= x < len(frame[0])", "0 <= x <= len(frame[0])", T.test_L8_set_pixel),
    (T.PIXELS, "the last pixel is missing", "range(steps + 1)", "range(steps)", T.test_L8_draw_line),
    (T.PIXELS, "only the way in x counts", "steps = max(abs(x1 - x0), abs(y1 - y0))", "steps = abs(x1 - x0)", T.test_L8_draw_line),
    (T.PIXELS, "forgets abs", "max(abs(x1 - x0), abs(y1 - y0))", "max(x1 - x0, y1 - y0)", T.test_L8_draw_line),
    (T.PIXELS, "a line of one pixel", "    if steps == 0:\n        set_pixel(frame, x0, y0, color)\n        return\n", "", T.test_L8_draw_line),
    (T.PIXELS, "int in place of round", "y = round(y0 + (y1 - y0) * i / steps)", "y = int(y0 + (y1 - y0) * i / steps)", T.test_L8_draw_line),
    (T.PIXELS, "top row first", "in reversed(frame)", "in frame", T.test_L8_bmp_pixels),
    (T.PIXELS, "turns the picture itself", "    for row in reversed(frame):", "    frame.reverse()\n    for row in frame:", T.test_L8_bmp_pixels),
    (T.PIXELS, "red first", "            data.append(blue)\n            data.append(green)\n            data.append(red)", "            data.append(red)\n            data.append(green)\n            data.append(blue)", T.test_L8_bmp_pixels),
    (T.PIXELS, "no zeros", "        while len(data) % 4 != 0:\n            data.append(0)\n", "", T.test_L8_bmp_pixels),
    (T.PIXELS, "zeros at the end only", "        while len(data) % 4 != 0:\n            data.append(0)\n", "    while len(data) % 4 != 0:\n        data.append(0)\n", T.test_L8_bmp_pixels),
    (T.TEXTURES, "stripes", "(x // cell + y // cell) % 2", "(x // cell) % 2", T.test_L9_checkerboard),
    (T.TEXTURES, "the other color first", "% 2 == 0", "% 2 == 1", T.test_L9_checkerboard),
    (T.TEXTURES, "cells of one pixel", "x // cell + y // cell", "x + y", T.test_L9_checkerboard),
    (T.TEXTURES, "no repeating", "int(u % 1 * width)", "int(u * width)", T.test_L9_pick),
    (T.TEXTURES, "exactly 1.0", "min(int(u % 1 * width), width - 1)", "int(u % 1 * width)", T.test_L9_pick),
    (T.TEXTURES, "rounds", "min(int(u % 1 * width), width - 1)", "min(round(u % 1 * width), width - 1)", T.test_L9_pick),
    (T.TEXTURES, "u and v swapped", "return texture[y][x]", "return texture[min(x, height - 1)][min(y, width - 1)]", T.test_L9_pick),
    (T.TEXTURES, "times width - 1", "int(u % 1 * width)", "int(u % 1 * (width - 1))", T.test_L9_pick),
    (T.TEXTURES, "the corner, not the middle", "(x + 0.5) / width, (y + 0.5) / height", "x / width, y / height", T.test_L9_resize),
    (T.TEXTURES, "divides by the old size", "pick(texture, (x + 0.5) / width", "pick(texture, (x + 0.5) / len(texture[0])", T.test_L9_resize),
    (T.TEXTURES, "above 255", "min(int(red * brightness), 255)", "int(red * brightness)", T.test_L9_shade),
    (T.TEXTURES, "decimals", "min(int(blue * brightness), 255)", "min(blue * brightness, 255)", T.test_L9_shade),
    (T.WIRE, "degrees", "math.cos(math.radians(angle)), math.sin(math.radians(angle))", "math.cos(angle), math.sin(angle)", T.test_L10_turn),
    (T.WIRE, "the other way round", "return a * cos - b * sin, a * sin + b * cos", "return a * cos + b * sin, b * cos - a * sin", T.test_L10_turn),
    (T.WIRE, "uses the new a", "return a * cos - b * sin, a * sin + b * cos", "a = a * cos - b * sin\n    b = a * sin + b * cos\n    return a, b", T.test_L10_turn),
    (T.WIRE, "the wrong axis", "x, z = turn(x, z, angle)", "y, z = turn(y, z, angle)", turn_y),
    (T.WIRE, "z and y swapped", "y, z = turn(y, z, angle)", "z, y = turn(z, y, angle)", turn_x),
    (T.WIRE, "upside down", "height / 2 - zoom", "height / 2 + zoom", T.test_L10_project),
    (T.WIRE, "behind you", "    if z < 0.1:\n        return None\n", "", T.test_L10_project),
    (T.WIRE, "not in the middle", "return width / 2 + zoom * x / z, height / 2 - zoom", "return zoom * x / z, -zoom", T.test_L10_project),
    (T.WIRE, "no perspective", "zoom * x / z, height / 2 - zoom * y / z", "zoom * x, height / 2 - zoom * y", T.test_L10_project),
    (T.WIRE, "each edge twice", "range(i + 1, len(corners))", "range(len(corners))", T.test_L10_edges),
    (T.WIRE, "at least one different", "different == 1", "different >= 1", T.test_L10_edges),
    (T.WIRE, "stops at the first one", "                pairs.append((i, j))\n    return pairs", "                pairs.append((i, j))\n        return pairs", T.test_L10_edges),
    (T.TRIANGLES, "the sign", "return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])", "return (b[1] - a[1]) * (p[0] - a[0]) - (b[0] - a[0]) * (p[1] - a[1])", T.test_L11_edge),
    (T.TRIANGLES, "no check for outside", "    if of_a < -TINY or of_b < -TINY or of_c < -TINY:\n        return None\n", "", T.test_L11_weights),
    (T.TRIANGLES, "crack", "of_a < -TINY or of_b < -TINY or of_c < -TINY", "of_a < 0 or of_b < 0 or of_c < 0", T.test_L11_weights),
    (T.TRIANGLES, "not divided", "edge(b, c, p) / whole, edge(c, a, p) / whole, edge(a, b, p) / whole", "edge(b, c, p), edge(c, a, p), edge(a, b, p)", T.test_L11_weights),
    (T.TRIANGLES, "the next corner", "edge(b, c, p) / whole, edge(c, a, p) / whole, edge(a, b, p) / whole", "edge(a, b, p) / whole, edge(b, c, p) / whole, edge(c, a, p) / whole", T.test_L11_weights),
    (T.TRIANGLES, "no area", "    if whole == 0:\n        return None\n", "", T.test_L11_weights),
    (T.TRIANGLES, "looks away", "edge(a, b, c) > 0", "edge(a, b, c) < 0", T.test_L11_faces_you),
    (T.TRIANGLES, "from the side", "edge(a, b, c) > 0", "edge(a, b, c) >= 0", T.test_L11_faces_you),
    (T.TRIANGLES, "u and v swapped", "    return u, v\n", "    return v, u\n", T.test_L11_mix),
    (T.TRIANGLES, "return in the loop", "        v += share * corner_v\n    return u, v", "        v += share * corner_v\n        return u, v", T.test_L11_mix),
    (T.TRIANGLES, "without depth", "share / depth for", "share for", T.test_L11_mix_deep),
    (T.TRIANGLES, "doesn't make 1", "part / together for", "part for", T.test_L11_mix_deep),
    (T.TRIANGLES, "far counts more", "share / depth for", "share * depth for", T.test_L11_mix_deep),
    (T.PLANET, "forgets z", " + a[2] * b[2]", "", T.test_L12_dot),
    (T.PLANET, "no root", "math.sqrt(dot(a, a))", "dot(a, a)", T.test_L12_unit),
    (T.PLANET, "the far side", "return along - math.sqrt", "return along + math.sqrt", T.test_L12_hit_ball),
    (T.PLANET, "the ball behind you", "along < 0 or beside", "beside", T.test_L12_hit_ball),
    (T.PLANET, "radius not squared", "beside > radius * radius", "beside > radius", T.test_L12_hit_ball),
    (T.PLANET, "never misses", "if along < 0 or beside > radius * radius:", "if along < 0:", T.test_L12_hit_ball),
    (T.PLANET, "mirrored", "math.atan2(x, -z)", "math.atan2(-x, -z)", T.test_L12_to_uv),
    (T.PLANET, "the back side", "math.atan2(x, -z)", "math.atan2(x, z)", T.test_L12_to_uv),
    (T.PLANET, "upside down", "0.5 - math.asin", "0.5 + math.asin", T.test_L12_to_uv),
    (T.PLANET, "y above 1", "    y = min(max(y, -1), 1)\n", "", T.test_L12_to_uv),
    (T.PLANET, "too dark", "max(dot(normal, to_sun), 0.05)", "max(dot(normal, to_sun), 0)", T.test_L12_light),
    (T.PLANET, "no lower end", "max(dot(normal, to_sun), 0.05)", "dot(normal, to_sun)", T.test_L12_light),
    (T.RAYS, "column first", "return maze[row][column] != \".\"", "return maze[column][row] != \".\"", T.test_L13_is_wall),
    (T.RAYS, "only #", "!= \".\"", "== \"#\"", T.test_L13_is_wall),
    (T.RAYS, "outside from the other end", "row < 0 or row >= len(maze) or column < 0 or", "row >= len(maze) or", T.test_L13_is_wall),
    (T.RAYS, "int in place of floor", "    column, row = math.floor(x), math.floor(y)\n    if", "    column, row = int(x), int(y)\n    if", T.test_L13_is_wall),
    (T.RAYS, "direction 0", "    if direction == 0:\n        return math.inf\n", "", T.test_L13_to_next_line),
    (T.RAYS, "always the line on the right", "    return (math.floor(position) - position) / direction", "    return (math.floor(position) + 1 - position) / abs(direction)", T.test_L13_to_next_line),
    (T.RAYS, "not divided", "return (math.floor(position) + 1 - position) / direction", "return math.floor(position) + 1 - position", T.test_L13_to_next_line),
    (T.RAYS, "always to the right", "column += 1 if dx > 0 else -1", "column += 1", T.test_L13_cast),
    (T.RAYS, "never ends", "            next_x += 1 / abs(dx)\n", "", T.test_L13_cast),
    (T.RAYS, "the farther one first", "if next_x < next_y:", "if next_x > next_y:", T.test_L13_cast),
    (T.RAYS, "sides swapped", 'distance, side = next_x, "x"', 'distance, side = next_x, "y"', T.test_L13_cast),
    (T.RAYS, "the distance after the step", "        if is_wall(maze, column, row):\n            return distance, side", "        if is_wall(maze, column, row):\n            return min(next_x, next_y), side", T.test_L13_cast),
    (T.RAYS, "degrees", "math.cos(math.radians(angle))", "math.cos(angle)", T.test_L13_height),
    (T.RAYS, "divided", "distance * math.cos", "distance / math.cos", T.test_L13_height),
    (T.RAYS, "not a whole number", "round(zoom / ahead)", "zoom / ahead", T.test_L13_height),
    (T.WALLS, "mirrored", "return 1 - u if dx < 0 else u", "return u", T.test_L14_wall_u),
    (T.WALLS, "the wrong decimals", "        u = y % 1\n", "        u = x % 1\n", T.test_L14_wall_u),
    (T.WALLS, "min and max", "max(1 - ahead / 12, 0.15)", "min(1 - ahead / 12, 0.15)", T.test_L14_brightness),
    (T.WALLS, "stuck", "    if room(maze, x + step_x, y):\n        x += step_x\n    if room(maze, x, y + step_y):\n        y += step_y\n    return x, y", "    if room(maze, x + step_x, y + step_y):\n        return x + step_x, y + step_y\n    return x, y", T.test_L14_slide),
    (T.WALLS, "through walls", "    if room(maze, x, y + step_y):\n        y += step_y", "    y += step_y", T.test_L14_slide),
    (T.WALLS, "both tests from the old place", "    if room(maze, x + step_x, y):\n        x += step_x\n    if room(maze, x, y + step_y):\n        y += step_y\n    return x, y", "    a = x + step_x if room(maze, x + step_x, y) else x\n    b = y + step_y if room(maze, x, y + step_y) else y\n    return a, b", T.test_L14_slide),
    (T.WALLS, "left and right", "way_y * cos - way_x * sin", "way_x * sin - way_y * cos", T.test_L14_place),
    (T.WALLS, "from the thing to you", "thing_x - x, thing_y - y", "x - thing_x, y - thing_y", T.test_L14_place),
    (T.WALLS, "degrees", "math.cos(math.radians(view)), math.sin(math.radians(view))", "math.cos(view), math.sin(view)", T.test_L14_place),
    (T.WALLS, "the last column", "min(last, len(walls) - 1) + 1", "min(last, len(walls) - 1)", T.test_L14_seen_columns),
    (T.WALLS, "through walls", "if ahead < walls[column]:", "if True:", T.test_L14_seen_columns),
    (T.WALLS, "behind you", "    if ahead < 0.1:\n        return []\n", "", T.test_L14_seen_columns),
    (T.WALLS, "columns below 0", "range(max(first, 0),", "range(first,", T.test_L14_seen_columns),
    (T.WALLS, "columns beyond the screen", "min(last, len(walls) - 1) + 1", "last + 1", T.test_L14_seen_columns),
    (T.BSP, "the sign", "return 0 if -TINY < number < TINY else number", "return 0 if -TINY < number < TINY else -number", T.test_L15_side),
    (T.BSP, "no TINY", "return 0 if -TINY < number < TINY else number", "return number", T.test_L15_side),
    (T.BSP, "parts swapped", "(first, second) if s > 0 else (second, first)", "(first, second)", T.test_L15_split),
    (T.BSP, "never cuts", "    if s <= 0 and e <= 0:\n        return None, wall\n", "    return None, wall\n", T.test_L15_split),
    (T.BSP, "cut at the wrong place", "part = s / (s - e)", "part = s / (s + e) if s + e else 0", T.test_L15_split),
    (T.BSP, "cuts when it only touches", "if s >= 0 and e >= 0:", "if s > 0 and e > 0:", T.test_L15_split),
    (T.BSP, "a part runs backwards", "second = (start, cut, picture), (cut, end, picture)", "second = (start, cut, picture), (end, cut, picture)", T.test_L15_split),
    (T.BSP, "never ends", "    for wall in walls[1:]:", "    for wall in walls:", T.test_L15_build),
    (T.BSP, "no empty list", "    if not walls:\n        return None\n", "", T.test_L15_build),
    (T.BSP, "front and back swapped", '"front": build(front), "back": build(back)', '"front": build(back), "back": build(front)', T.test_L15_build),
    (T.BSP, "lists, not trees", '"back": build(back)', '"back": back', T.test_L15_build),
    (T.BSP, "takes the wall out of the list", "cutter, front, back = walls[0], [], []\n    for wall in walls[1:]:", "cutter, front, back = walls.pop(0), [], []\n    for wall in walls:", T.test_L15_build),
    (T.BSP, "near to far", "eye) >= 0:", "eye) < 0:", T.test_L15_far_to_near),
    (T.BSP, "always the same side", "    if side(tree[\"wall\"], eye) >= 0:\n", "    if True:\n", T.test_L15_far_to_near),
    (T.BSP, "forgets the wall itself", "return front + [tree[\"wall\"]] + back", "return front + back", T.test_L15_far_to_near),
]


def main() -> int:
    passed = []
    for rel, what, right, *_ in CASES:
        assert right in (SOL / rel).read_text(encoding="utf-8"), f"{rel}, {what}: the text to change isn't there"
    with tempfile.TemporaryDirectory() as temp:
        helpers.ROOT = Path(temp)
        shutil.copytree(SOL / T.P, helpers.ROOT / T.P)
        for rel, what, right, wrong, test in CASES:
            path, text = helpers.ROOT / rel, (SOL / rel).read_text(encoding="utf-8")
            path.write_text(wrong.join(text.rsplit(right, 1)), encoding="utf-8")
            try:
                test()
            except (AssertionError, pytest.fail.Exception) as err:
                print(f"{Path(rel).name}, {what}\n    {str(err).splitlines()[0]}")
            else:
                passed.append(f"{rel}: {what}")
                print(f"{Path(rel).name}, {what}\n    NOT CAUGHT")
            path.write_text(text, encoding="utf-8")
    print(f"{len(CASES)} wrong solutions, {len(passed)} not caught", *passed, sep="\n")
    return bool(passed)


if __name__ == "__main__":
    sys.exit(main())
