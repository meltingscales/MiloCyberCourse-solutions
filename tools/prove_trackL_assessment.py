"""Prove that the grader catches typical wrong solutions of trackL's assessment (L17), one at a time, and show the message the learner gets.

    python tools/prove_trackL_assessment.py ../MiloCyberCourse          # needs pytest; exit code 1 if a wrong solution passes

Each case takes the right file, changes one thing, and runs the check of its version on it.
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
import test_trackL_assessment as T  # noqa: E402

A, B = "    if you_crash and computer_crash:\n        return \"draw\"\n", "        if not (0 <= x < width and 0 <= y < height) or (x, y) in blocked:\n            return lit\n        lit.append((x, y))"
CASES = {
    (T.A_RULES, T.rules_a): [       # what's wrong, the right text, the wrong text
        ("group: forgets the bubble itself", "board[y][x], {(x, y)}, [(x, y)]", "board[y][x], set(), [(x, y)]"),
        ("group: goes over the right edge", "0 <= place[0] < len(board[0])", "0 <= place[0] <= len(board[0])"),
        ("group: goes over the left edge", "0 <= place[0] < len(board[0]) and", "place[0] < len(board[0]) and"),
        ("group: width and height mixed up", "0 <= place[0] < len(board[0]) and 0 <= place[1] < len(board)", "0 <= place[0] < len(board) and 0 <= place[1] < len(board[0])"),
        ("group: any color", "place not in found and board[place[1]][place[0]] == color", "place not in found and board[place[1]][place[0]]"),
        ("group: only the bubbles next to it", "                todo.append(place)\n", ""),
        ("group: never remembers, never ends", "on_board and place not in found and", "on_board and"),
        ("group: over the corners, too", "for dx, dy in SIDES:", "for dx, dy in SIDES + [(1, 1), (-1, -1), (1, -1), (-1, 1)]:"),
        ("group: a list", "    return found\n", "    return list(found)\n"),
        ("can_pop: -1 is on the board", "if not (0 <= x < len(board[0]) and 0 <= y < len(board)):", "if x >= len(board[0]) or y >= len(board):"),
        ("can_pop: no check at the right edge", "if not (0 <= x < len(board[0]) and 0 <= y < len(board)):", "if x < 0 or y < 0:"),
        ("can_pop: empty places pop", "board[y][x] != \"\" and ", ""),
        ("can_pop: one is enough", "len(group(board, x, y)) >= 2", "len(group(board, x, y)) >= 1"),
        ("can_pop: needs three", "len(group(board, x, y)) >= 2", "len(group(board, x, y)) > 2"),
        ("can_pop: gives back the group", "return board[y][x] != \"\" and len(group(board, x, y)) >= 2", "return board[y][x] and group(board, x, y)"),
        ("fall: falls up", "after[height - len(bubbles) + number][x]", "after[number][x]"),
        ("fall: upside down", "after[height - len(bubbles) + number][x]", "after[height - 1 - number][x]"),
        ("fall: rows that are the same list", "[[\"\"] * width for _ in range(height)]", "[[\"\"] * width] * height"),
        ("fall: changes the old board", "after = [[\"\"] * width for _ in range(height)]", "after = board"),
        ("fall: one step only", "    for x in range(width):\n        bubbles = [board[y][x] for y in range(height) if board[y][x] != \"\"]\n        for number, color in enumerate(bubbles):\n            after[height - len(bubbles) + number][x] = color\n",
         "    after = [list(row) for row in board]\n    for y in range(height - 1, 0, -1):\n        for x in range(width):\n            if after[y][x] == \"\":\n                after[y][x], after[y - 1][x] = after[y - 1][x], \"\"\n"),
        ("pop: a single bubble pops", "    if not can_pop(board, x, y):\n        return board\n    gone", "    if (x, y) == (-1, 0) or not 0 <= y < len(board) or not board[y][x]:\n        return board\n    gone"),
        ("pop: nothing falls", "return fall([[", "return ([["),
        ("pop: falls first", "    gone = group(board, x, y)\n    return fall([[\"\" if (column, row) in gone else color for column, color in enumerate(colors)] for row, colors in enumerate(board)])",
         "    gone = group(board, x, y)\n    return [[\"\" if (column, row) in gone else color for column, color in enumerate(colors)] for row, colors in enumerate(fall(board))]"),
        ("pop: only the bubble itself", "    gone = group(board, x, y)\n", "    gone = {(x, y)}\n"),
        ("pop: changes the old board", "    gone = group(board, x, y)\n", "    gone = group(board, x, y)\n    for column, row in gone:\n        board[row][column] = \"\"\n"),
        ("pop: None if it can't pop", "        return board\n    gone", "        return None\n    gone"),
        ("is_over: only when all are gone", "            if can_pop(board, x, y):", "            if board[y][x]:"),
        ("is_over: looks at the first place only", "                return False\n    return True", "                return False\n            return True\n    return True"),
        ("is_over: True and False mixed up", "                return False\n    return True", "                return True\n    return False"),
        ("is_over: forgets the last row", "for y in range(len(board)):\n        for x", "for y in range(len(board) - 1):\n        for x"),
    ],
    (T.A_PAINT, T.paint_a): [
        ("mix: the wrong way round", "round(a + (b - a) * part)", "round(b + (a - b) * part)"),
        ("mix: doesn't round", "round(a + (b - a) * part)", "a + (b - a) * part"),
        ("mix: cuts off instead of rounding", "round(a + (b - a) * part)", "int(a + (b - a) * part)"),
        ("mix: always the middle", "(b - a) * part", "(b - a) / 2"),
        ("mix: a list", "return tuple(round(a + (b - a) * part) for a, b in zip(first, second))", "return [round(a + (b - a) * part) for a, b in zip(first, second)]"),
        ("mix: adds too much", "round(a + (b - a) * part)", "round(a + b * part)"),
        ("behind: the corner, not the middle", "(x + 0.5) / width, (y + 0.5) / height", "x / width, y / height"),
        ("behind: x and y mixed up", "picture[int(v * len(picture))][int(u * len(picture[0]))]", "picture[int(u * len(picture))][int(v * len(picture[0]))]"),
        ("behind: doesn't stretch", "u, v = (x + 0.5) / width, (y + 0.5) / height\n    return picture[int(v * len(picture))][int(u * len(picture[0]))]", "return picture[y % len(picture)][x % len(picture[0])]"),
        ("behind: the picture is always square", "int(u * len(picture[0]))", "int(u * len(picture))"),
        ("behind: rounds up to the next pixel", "int(u * len(picture[0]))", "min(round(u * len(picture[0])), len(picture[0]) - 1)"),
    ],
    (T.B_RULES, T.rules_b): [
        ("is_free: -1 is on the field", "0 <= x < width and 0 <= y < height", "x < width and y < height"),
        ("is_free: the field is one bigger", "0 <= x < width and 0 <= y < height", "0 <= x <= width and 0 <= y <= height"),
        ("is_free: width and height mixed up", "0 <= x < width and 0 <= y < height", "0 <= x < height and 0 <= y < width"),
        ("is_free: only your own trail", "place not in trails[\"you\"] and place not in trails[\"computer\"]", "place not in trails[\"you\"]"),
        ("is_free: free if one of them wasn't there", "place not in trails[\"you\"] and place not in trails[\"computer\"]", "place not in trails[\"you\"] or place not in trails[\"computer\"]"),
        ("is_free: only looks at the drivers", "place not in trails[\"you\"] and place not in trails[\"computer\"]", "place not in (trails[\"you\"][-1], trails[\"computer\"][-1])"),
        ("room: doesn't look at the first place", "    if not is_free(place, trails, width, height):\n        return 0\n    found", "    found"),
        ("room: doesn't count the first place", "return len(found)", "return len(found) - 1"),
        ("room: only the places next to it", "                todo.append(new)\n", ""),
        ("room: never remembers, never ends", "if new not in found and is_free", "if is_free"),
        ("room: over the corners, too", "for dx, dy in DIRECTIONS.values():\n            new", "for dx, dy in [*DIRECTIONS.values(), (1, 1), (-1, -1), (1, -1), (-1, 1)]:\n            new"),
        ("room: gives back the places", "return len(found)", "return found"),
        ("best_direction: the last of the best", "if size > most:", "if size >= most:"),
        ("best_direction: None if there's no way out", "best, most = None, -1", "best, most = None, 0"),
        ("best_direction: always yours", "x, y = trails[name][-1]\n    best", "x, y = trails[\"you\"][-1]\n    best"),
        ("best_direction: starts at the oldest place", "x, y = trails[name][-1]\n    best", "x, y = trails[name][0]\n    best"),
        ("best_direction: gives back the room", "    return best\n", "    return most\n"),
        ("best_direction: the first free one", "        if size > most:\n", "        if size > 0 and most <= 0 or size > most == -1:\n"),
        ("drive: changes the old trails", "after[name] = trail + [(x + dx, y + dy)]", "trail.append((x + dx, y + dy))\n        after[name] = trail"),
        ("drive: forgets the way behind", "trail + [(x + dx, y + dy)]", "[(x + dx, y + dy)]"),
        ("drive: puts it in front", "trail + [(x + dx, y + dy)]", "[(x + dx, y + dy)] + trail"),
        ("drive: x and y mixed up", "trail + [(x + dx, y + dy)]", "trail + [(x + dy, y + dx)]"),
        ("drive: only you drive", "        after[name] = trail + [(x + dx, y + dy)]", "        after[name] = trail + [(x + dx, y + dy)] if name == \"you\" else trail"),
        ("result: everybody has crashed into himself", "trail[:-1] for name", "trail for name"),
        ("result: no draw", A, ""),
        ("result: winner and loser mixed up", "    if you_crash:\n        return \"computer\"\n    if computer_crash:\n        return \"you\"\n", "    if you_crash:\n        return \"you\"\n    if computer_crash:\n        return \"computer\"\n"),
        ("result: forgets the same place", "    you_crash = you == computer or not is_free(you, before, width, height)\n    computer_crash = you == computer or not", "    you_crash = not is_free(you, before, width, height)\n    computer_crash = not"),
        ("result: only looks at the edge", "is_free(you, before, width, height)", "is_free(you, {\"you\": [], \"computer\": []}, width, height)"),
        ("result: nobody has won yet, so it's a draw", "        return \"you\"\n    return None", "        return \"you\"\n    return \"draw\""),
    ],
    (T.B_PAINT, T.paint_b): [
        ("between: the wrong way round", "return start[0] + (end[0] - start[0]) * part, start[1] + (end[1] - start[1]) * part", "return end[0] + (start[0] - end[0]) * part, end[1] + (start[1] - end[1]) * part"),
        ("between: rounds", "return start[0] + (end[0] - start[0]) * part, start[1] + (end[1] - start[1]) * part", "return round(start[0] + (end[0] - start[0]) * part), round(start[1] + (end[1] - start[1]) * part)"),
        ("between: always the middle", "(end[0] - start[0]) * part", "(end[0] - start[0]) / 2"),
        ("between: a list", "return start[0] + (end[0] - start[0]) * part, start[1] + (end[1] - start[1]) * part", "return [start[0] + (end[0] - start[0]) * part, start[1] + (end[1] - start[1]) * part]"),
        ("between: only x", "start[1] + (end[1] - start[1]) * part", "start[1]"),
        ("headlight: the wall is lit, too", B, "        if not (0 <= x < width and 0 <= y < height):\n            return lit\n        lit.append((x, y))\n        if (x, y) in blocked:\n            return lit"),
        ("headlight: starts with the driver", "lit = []", "lit = [place]"),
        ("headlight: shines through the trails", " or (x, y) in blocked:", ":"),
        ("headlight: shines off the field", "0 <= x < width and 0 <= y < height", "0 <= x <= width and 0 <= y <= height"),
        ("headlight: one place only", "        lit.append((x, y))", "        lit.append((x, y))\n        return lit"),
        ("headlight: always to the right", "x + step[0], y + step[1]", "x + 1, y"),
        ("headlight: never moves, never ends", "x, y = x + step[0], y + step[1]\n        if not (0 <= x < width and 0 <= y < height) or (x, y) in blocked", "x, y = x, y\n        if not (0 <= x < width and 0 <= y < height)"),
        ("headlight: a set", "return lit", "return set(lit)"),
    ],
}


def main() -> int:
    passed, number = [], 0
    with tempfile.TemporaryDirectory() as temp:
        helpers.ROOT = Path(temp).resolve()
        shutil.copytree(SOL / T.L17, helpers.ROOT / T.L17)
        for (rel, check), cases in CASES.items():
            path, text = helpers.ROOT / rel, (SOL / rel).read_text(encoding="utf-8")
            check(rel)                                      # the right one passes
            for what, right, wrong in cases:
                number += 1
                assert text.count(right) == 1, f"{rel}, {what}: the text to change is there {text.count(right)} times"
                path.write_text(text.replace(right, wrong), encoding="utf-8")
                try:
                    T.graded(lambda *_: None, {**T.RULES, **T.PAINT}, check, rel, None, "no version B")
                except (AssertionError, pytest.fail.Exception) as err:
                    print(f"{Path(rel).name}, {what}\n    {str(err).splitlines()[0]}")
                    if f"{what.split(':')[0]}(" not in str(err):
                        passed.append(f"{rel}: {what} (the message is about another function)")
                else:
                    passed.append(f"{rel}: {what}")
                    print(f"{Path(rel).name}, {what}\n    NOT CAUGHT")
            path.write_text(text, encoding="utf-8")
    print(f"{number} wrong solutions, {len(passed)} not caught", *passed, sep="\n")
    return bool(passed)


if __name__ == "__main__":
    sys.exit(main())
