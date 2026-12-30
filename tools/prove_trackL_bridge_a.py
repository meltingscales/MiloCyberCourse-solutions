"""Prove that the grader catches typical wrong solutions of L18 (jump), L21 (hills) and L22 (digger), one at a time, and show the message the learner gets.

    python tools/prove_trackL_bridge_a.py ../MiloCyberCourse          # needs pytest; exit code 1 if a wrong solution passes

Each case takes the finished file, changes one thing (at its last place: the first one may be in the docstring), and runs that lesson's tests on it.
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
import test_trackL_bridge_a as T  # noqa: E402

FALL, STEP = "return min(speed + GRAVITY * seconds, FASTEST)", "    if has_room(level, x + dx, y):\n        x = x + dx\n    if has_room(level, x, y + dy):\n        y = y + dy\n"
CASES = {  # file: (tests, [(what's wrong, the right text, the wrong text)])
    T.JUMP: ((T.test_L18_fall_cells, T.test_L18_has_room, T.test_L18_step), [
        ("no highest speed", FALL, "return speed + GRAVITY * seconds"),
        ("max", FALL, "return max(speed + GRAVITY * seconds, FASTEST)"),
        ("no time", "GRAVITY * seconds", "GRAVITY"),
        ("falls up", "speed + GRAVITY", "speed - GRAVITY"),
        ("forgets the old speed", FALL, "return min(GRAVITY * seconds, FASTEST)"),
        ("no + 1", "math.floor(start + size) + 1", "math.floor(start + size)"),
        ("int", "range(math.floor(start), math.floor(start + size) + 1)", "range(int(start), int(start + size) + 1)"),
        ("only a range", "list(range(math.floor(start), math.floor(start + size) + 1))", "range(math.floor(start), math.floor(start + size) + 1)"),
        ("only the ends", "list(range(math.floor(start), math.floor(start + size) + 1))", "sorted({math.floor(start), math.floor(start + size)})"),
        ("looks at one cell", "for column in cells(x, WIDE):", "for column in [math.floor(x)]:"),
        ("no feet", "for row in cells(y, HIGH):", "for row in [math.floor(y)]:"),
        ("x and y swapped", "level[row][column] ==", "level[column % len(level)][row] =="),
        ("no wall on the left", "column < 0 or ", ""),
        ("no wall on the right", "        if column < 0 or column >= len(level[0]):\n            return False\n", "        if column < 0:\n            return False\n"),
        ("crash below the level", "0 <= row < len(level) and", "0 <= row and"),
        ("the last row from above", "0 <= row < len(level) and", "row < len(level) and"),
        ("closed at the top", "            if 0 <= row < len(level) and", "            if row < 0:\n                return False\n            if row < len(level) and"),
        ("return True in the loop", "                return False\n    return True", "                return False\n        return True"),
        ("sticks", STEP, "    if has_room(level, x + dx, y + dy):\n        x, y = x + dx, y + dy\n"),
        ("through walls", STEP, "    x, y = x + dx, y + dy\n"),
        ("both from the old place", STEP, "    old = x\n    if has_room(level, x + dx, y):\n        x = x + dx\n    if has_room(level, old, y + dy):\n        y = y + dy\n"),
        ("y first", STEP, "    if has_room(level, x, y + dy):\n        y = y + dy\n    if has_room(level, x + dx, y):\n        x = x + dx\n"),
        ("the other way round", "return not has_room(level, x, y + 0.05)", "return has_room(level, x, y + 0.05)"),
        ("above", "return not has_room(level, x, y + 0.05)", "return not has_room(level, x, y - 0.05)"),
        ("where you are", "return not has_room(level, x, y + 0.05)", "return not has_room(level, x, y)"),
        ("only the middle", "return not has_room(level, x, y + 0.05)", "return level[min(math.floor(y + HIGH + 0.05), len(level) - 1)][math.floor(x + WIDE / 2)] == \"#\""),
    ]),
    T.HILLS: ((T.test_L21_hill, T.test_L21_map, T.test_L21_world), [
        ("a new generator each time", "heights.append(rng.uniform(low, high))", "heights.append(random.Random(seed).uniform(low, high))"),
        ("no seed", "random.Random(seed)", "random.Random()"),
        ("whole numbers", "rng.uniform(low, high)", "rng.randint(int(low), int(high))"),
        ("always the same limits", "rng.uniform(low, high)", "rng.uniform(3, 17)"),
        ("the weights are swapped", "return a * (1 - part) + b * part", "return a * part + b * (1 - part)"),
        ("the middle", "return a * (1 - part) + b * part", "return (a + b) / 2"),
        ("decimals", "return int(mix(heights[left], heights[left + 1], part))", "return mix(heights[left], heights[left + 1], part)"),
        ("rounds", "return int(mix(heights[left], heights[left + 1], part))", "return round(mix(heights[left], heights[left + 1], part))"),
        ("only the post on the left", "return int(mix(heights[left], heights[left + 1], part))", "return int(heights[left])"),
        ("not divided", "    part = x % gap / gap\n", "    part = x % gap\n"),
        ("always 8", "    left = x // gap\n", "    left = x // 8\n"),
        ("x and y swapped", "table[row][column], table[row][column + 1], right)\n    bottom = mix(table[row + 1][column], table[row + 1][column + 1], right)", "table[column % len(table)][row], table[column % len(table)][row + 1], right)\n    bottom = mix(table[row + 1][column], table[row + 1][column + 1], right)"),
        ("no bottom", "return mix(top, bottom, down)", "return top"),
        ("bottom first", "return mix(top, bottom, down)", "return mix(bottom, top, down)"),
        ("right in place of down", "return mix(top, bottom, down)", "return mix(top, bottom, right)"),
        ("cuts off", "return mix(top, bottom, down)", "return int(mix(top, bottom, down))"),
        ("top first", 'return ["rock"] * (height - 2) + ["soil", top]', 'return [top, "soil"] + ["rock"] * (height - 2)'),
        ("no snow", "if height >= SNOW:", "if False:"),
        ("snow one too high", "if height >= SNOW:", "if height > SNOW:"),
        ("two too many", "(height - 2)", "height"),
        ("stores air", "    if name == \"air\":\n        world.pop(place, None)\n    else:\n        world[place] = name", "    world[place] = name"),
        ("crash with air on air", "world.pop(place, None)", "del world[place]"),
        ("asks too late", "    return before", "    return world.get(place, \"air\")"),
        ("no return", "    return before", "    return None"),
        ("crash at a free place", "world.get(place, \"air\")", "world[place]"),
        ("None, not air", "world.get(place, \"air\")", "world.get(place)"),
    ]),
    T.DIGGER: ((T.test_L22_look, T.test_L22_build, T.test_L22_three), [
        ("degrees", "    turned = math.radians(angle)\n", "    turned = angle\n"),
        ("a minus, as on the screen", "return math.cos(turned), math.sin(turned)", "return math.cos(turned), -math.sin(turned)"),
        ("dx and dy swapped", "return math.cos(turned), math.sin(turned)", "return math.sin(turned), math.cos(turned)"),
        ("never ends", "        if distance > far:\n            return None\n", ""),
        ("stops too early", "if distance > far:", "if distance >= far - 1:"),
        ("looks at the start", "    while True:\n", "    if (x, y) in world:\n        return (x, y), \"x\", 0\n    while True:\n"),
        ("the farther line", "if next_x < next_y:", "if next_x > next_y:"),
        ("always to the right", "x += 1 if dx > 0 else -1", "x += 1"),
        ("no abs", "next_y += 1 / abs(dy)", "next_y += 1 / dy"),
        ("the distance after the step", "        if distance > far:", "        distance = min(next_x, next_y)\n        if distance > far:"),
        ("the wrong side", 'distance, side = next_y, "y"', 'distance, side = next_y, "x"'),
        ("two answers", "return (x, y), side, distance", "return (x, y), side"),
        ("False, not None", "            return None\n", "            return False\n"),
        ("behind the block", "return (x - 1, y) if dx > 0 else (x + 1, y)", "return (x + 1, y) if dx > 0 else (x - 1, y)"),
        ("always above", "return (x, y - 1) if dy > 0 else (x, y + 1)", "return (x, y + 1)"),
        ("both numbers", "return (x, y - 1) if dy > 0 else (x, y + 1)", "return (x - 1, y - 1) if dy > 0 else (x - 1, y + 1)"),
        ("no end of the world", "    if not (0 <= x < COLUMNS and 0 <= y < ROWS):\n        return False\n", ""),
        ("one too far", "0 <= x < COLUMNS", "0 <= x <= COLUMNS"),
        ("on top of a block", "    if world.get(place, \"air\") != \"air\":\n        return False\n", ""),
        ("into yourself", "    return not inside", "    return True"),
        ("touching counts", "y < your_y + HIGH and your_y < y + 1", "y <= your_y + HIGH and your_y <= y + 1"),
        ("or", "your_x < x + 1 and y <", "your_x < x + 1 or y <"),
        ("the other way round", "    return not inside", "    return inside"),
        ("forgets z", "if next_x <= next_y and next_x <= next_z:", "if next_x <= next_y:"),
        ("ties", "if next_x <= next_y and next_x <= next_z:", "if next_x < next_y and next_x < next_z:"),
        ("the number", '    return "z"', "    return next_z"),
        ("too long", "    ground = length * math.cos(lifted)\n", "    ground = length\n"),
        ("always 1 long", "    ground = length * math.cos(lifted)\n", "    length = 1\n    ground = length * math.cos(lifted)\n"),
        ("the wrong order", "return ground * math.cos(turned), length * math.sin(lifted), ground * math.sin(turned)", "return ground * math.cos(turned), ground * math.sin(turned), length * math.sin(lifted)"),
        ("lift in degrees", "turned, lifted = math.radians(turn), math.radians(lift)", "turned, lifted = math.radians(turn), lift"),
    ]),
}


def main() -> int:
    passed, number = [], 0
    with tempfile.TemporaryDirectory() as temp:
        helpers.ROOT = Path(temp)
        shutil.copytree(SOL / T.P, helpers.ROOT / T.P)
        for rel, (tests, wrongs) in CASES.items():
            path, text = helpers.ROOT / rel, (SOL / rel).read_text(encoding="utf-8")
            for what, right, wrong in wrongs:
                assert right in text, f"{rel}, {what}: the text to change isn't there"
                number += 1
                path.write_text(wrong.join(text.rsplit(right, 1)), encoding="utf-8")
                try:
                    for test in tests:
                        test()
                except (AssertionError, pytest.fail.Exception) as err:
                    print(f"{path.name}, {what}\n    {str(err).splitlines()[0]}")
                else:
                    passed.append(f"{rel}: {what}")
                    print(f"{path.name}, {what}\n    NOT CAUGHT")
            path.write_text(text, encoding="utf-8")
    print(f"{number} wrong solutions, {len(passed)} not caught", *passed, sep="\n")
    return bool(passed)


if __name__ == "__main__":
    sys.exit(main())
