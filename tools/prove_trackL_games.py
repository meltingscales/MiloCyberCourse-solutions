"""Prove that the grader catches typical wrong solutions of trackL's games (L1 to L7), one at a time, and show the message the learner gets.

    python tools/prove_trackL_games.py ../MiloCyberCourse          # needs pytest; exit code 1 if a wrong solution passes

Each case takes the right file, changes one thing, and runs one test on it.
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
import test_trackL_games as T  # noqa: E402

CASES = [  # (file, what's wrong, the right text, the wrong text, the test)
    (T.L1, "counts from 1", "for square in range(9):", "for square in range(1, 9):", T.test_L1_squares),
    (T.L1, "gives the texts, not the numbers", "free.append(square)", "free.append(board[square])", T.test_L1_squares),
    (T.L1, "returns inside the loop", "            free.append(square)\n    return free", "            free.append(square)\n        return free", T.test_L1_squares),
    (T.L1, "-1 is a square", "if square < 0 or square > 8:", "if square > 8:", T.test_L1_squares),
    (T.L1, "9 is a square", "if square < 0 or square > 8:", "if square < 0 or square > 9:", T.test_L1_squares),
    (T.L1, "forgets one diagonal", "[(0, 4, 8), (2, 4, 6)]", "[(0, 4, 8)]", T.test_L1_winner),
    (T.L1, "a typo in a line", "(2, 4, 6)]", "(2, 4, 7)]", T.test_L1_winner),
    (T.L1, "three free squares win", "board[a] != \" \" and ", "", T.test_L1_winner),
    (T.L1, "compares only two", "== board[b] == board[c]", "== board[b]", T.test_L1_winner),
    (T.L1, "looks at the first line only", "            return board[a]\n    return None", "            return board[a]\n        return None", T.test_L1_winner),
    (T.L1, "a full board is always a draw", " and winner(board) is None", "", T.test_L1_draw),
    (T.L1, "prints instead of returning", "    return not free_squares(board) and winner(board) is None", "    print(not free_squares(board) and winner(board) is None)", T.test_L1_draw),
    (T.L2, "doesn't take the mark away", "        won = winner(board) == player\n        board[square] = \" \"\n", "        won = winner(board) == player\n", T.test_L2_quick),
    (T.L2, "0 counts as nothing", "if square is not None:", "if square:", T.test_L2_quick),
    (T.L2, "blocks before it wins", "for player in (me, other(me)):", "for player in (other(me), me):", T.test_L2_quick),
    (T.L2, "takes the first free one", "return rng.choice(free_squares(board))", "return free_squares(board)[0]", T.test_L2_quick),
    (T.L2, "always the best for me", "    if player == me:\n        return max(answers)\n    return min(answers)", "    return max(answers)", T.test_L2_value),
    (T.L2, "always the same player's turn", "value(board, other(player), me)", "value(board, player, me)", T.test_L2_value),
    (T.L2, "forgets the draw", "    if is_draw(board):\n        return 0\n", "", T.test_L2_value),
    (T.L2, "never stops", "    if winner(board) == me:\n        return 1\n    if winner(board) == other(me):\n        return -1\n    if is_draw(board):\n        return 0\n    answers = []\n    for square in free_squares(board):\n        board[square] = player\n", "    answers = []\n    for square in range(9):\n", T.test_L2_value),
    (T.L2, "doesn't undo in value", "        answers.append(value(board, other(player), me))\n        board[square] = \" \"\n", "        answers.append(value(board, other(player), me))\n", T.test_L2_value),
    (T.L2, "thinks it's still my turn", "value(board, other(me), me)", "value(board, me, me)", T.test_L2_never_loses),
    (T.L2, "takes the last of the best", "if answer > best_value:", "if answer >= best_value:", T.test_L2_never_loses),
    (T.L2, "gives back the value", "    return best\n", "    return best_value\n", T.test_L2_never_loses),
    (T.L3, "x and y the wrong way round", "return (x + dx, y + dy)", "return (y + dy, x + dx)", T.test_L3_can_move),
    (T.L3, "pushes a crate into a wall", "return behind not in level[\"walls\"] and behind not in state[\"crates\"]", "return behind not in state[\"crates\"]", T.test_L3_can_move),
    (T.L3, "pushes two crates", "return behind not in level[\"walls\"] and behind not in state[\"crates\"]", "return behind not in level[\"walls\"]", T.test_L3_can_move),
    (T.L3, "no crate can be pushed", "        behind = next_place(front, direction)\n        return behind not in level[\"walls\"] and behind not in state[\"crates\"]", "        return False", T.test_L3_can_move),
    (T.L3, "no copy of the crates", "set(state[\"crates\"])", "state[\"crates\"]", T.test_L3_move),
    (T.L3, "the crate stays", "        crates.add(next_place(front, direction))\n", "        crates.add(front)\n", T.test_L3_move),
    (T.L3, "walks through walls", "    if not can_move(level, state, direction):\n        return state\n", "", T.test_L3_move),
    (T.L3, "one goal is enough", "state[\"crates\"] == level[\"goals\"]", "bool(state[\"crates\"] & level[\"goals\"])", T.test_L3_solved_undo),
    (T.L3, "takes the first state away, too", "    if len(history) > 1:\n        history.pop()", "    history.pop()", T.test_L3_solved_undo),
    (T.L3, "makes a new list", "        history.pop()", "        history = history[:-1]", T.test_L3_solved_undo),
    (T.L4, "counts the cell itself", "            if dx == 0 and dy == 0:\n                continue\n", "", T.test_L4_neighbors),
    (T.L4, "skips the row and the column", "if dx == 0 and dy == 0:", "if dx == 0 or dy == 0:", T.test_L4_neighbors),
    (T.L4, "goes over the edge", "x + dx < width", "x + dx <= width", T.test_L4_neighbors),
    (T.L4, "width and height mixed up", "0 <= x + dx < width and 0 <= y + dy < height", "0 <= x + dx < height and 0 <= y + dy < width", T.test_L4_neighbors),
    (T.L4, "a mine under the first click", "            if (x, y) != first:\n                cells", "            if True:\n                cells", T.test_L4_place),
    (T.L4, "uses the wrong chance", "set(rng.sample(cells, number))", "set(__import__('random').sample(cells, number))", T.test_L4_place),
    (T.L4, "rows and columns mixed up", "    for y in range(height):\n        for x in range(width):", "    for y in range(width):\n        for x in range(height):", T.test_L4_place),
    (T.L4, "never ends", "                if cell not in opened:\n                    opened.add(cell)\n                    todo.append(cell)", "                opened.add(cell)\n                todo.append(cell)", T.test_L4_open),
    (T.L4, "opens only one ring", "                    todo.append(cell)\n", "", T.test_L4_open),
    (T.L4, "goes on past the numbers", "if count_mines(mines, x, y, width, height) == 0:", "if (x, y) not in mines:", T.test_L4_open),
    (T.L4, "only counts", " and not mines & opened", "", T.test_L4_won),
    (T.L4, "won when all flags are right", "len(opened) == width * height - len(mines)", "len(opened) >= 0", T.test_L4_won),
    (T.L5, "turns the other way", "append((size - 1 - y, x)", "append((y, size - 1 - x)", T.test_L5_shapes),
    (T.L5, "one beside the box", "append((size - 1 - y, x)", "append((size - y, x)", T.test_L5_shapes),
    (T.L5, "no floor", " or y >= height:", ":", T.test_L5_fits),
    (T.L5, "one too wide", "x >= width", "x > width", T.test_L5_fits),
    (T.L5, "looks into row -1", "if y >= 0 and well[y][x] != \"\":", "if well[y][x] != \"\":", T.test_L5_fits),
    (T.L5, "nothing above the well", "if x < 0 or x >= width or y >= height:", "if x < 0 or y < 0 or x >= width or y >= height:", T.test_L5_fits),
    (T.L5, "answers after the first cell", "            return False\n    return True", "            return False\n        return True", T.test_L5_fits),
    (T.L5, "writes into row -1", "        if y >= 0:\n            well[y][x] = color", "        well[y][x] = color", T.test_L5_rows),
    (T.L5, "no new rows", "return empty + rows, full", "return rows, full", T.test_L5_rows),
    (T.L5, "new rows at the bottom", "return empty + rows, full", "return rows + empty, full", T.test_L5_rows),
    (T.L5, "one row many times", "    empty = []\n    for _ in range(full):\n        empty.append([\"\"] * width)\n", "    empty = [[\"\"] * width] * full\n", T.test_L5_rows),
    (T.L5, "forgets how many", "return empty + rows, full", "return empty + rows", T.test_L5_rows),
    (T.L5, "100 for each row", "[0, 100, 300, 500, 800][full]", "100 * full", T.test_L5_points),
    (T.L6, "without the time", "x + vx * seconds, y + vy * seconds", "x + vx, y + vy", T.test_L6_fly),
    (T.L6, "just turns around", "vx = abs(vx)", "vx = -vx", T.test_L6_fly),
    (T.L6, "the right wall is too far", "if left + size > width:", "if left > width:", T.test_L6_fly),
    (T.L6, "up and down mixed up", "vy = abs(vy)", "vy = -abs(vy)", T.test_L6_fly),
    (T.L6, "touching counts", "a_left < b_left + b_width and", "a_left <= b_left + b_width and", T.test_L6_overlap),
    (T.L6, "only looks from side to side", "\n            and a_top < b_top + b_height and b_top < a_top + a_height)", ")", T.test_L6_overlap),
    (T.L6, "only a corner", "a_left < b_left + b_width and b_left < a_left + a_width", "b_left < a_left < b_left + b_width", T.test_L6_overlap),
    (T.L6, "side and top mixed up", "if high > wide:", "if wide > high:", T.test_L6_angles),
    (T.L6, "degrees instead of radians", "math.radians(60 * place)", "60 * place", T.test_L6_angles),
    (T.L6, "flies down", "-speed * math.cos(angle)", "speed * math.cos(angle)", T.test_L6_angles),
    (T.L6, "no limit", "    place = max(-1, min(1, place))\n", "", T.test_L6_angles),
    (T.L7, "stops at the edge", "((x + dx) % width, (y + dy) % height)", "(x + dx, y + dy)", T.test_L7_around),
    (T.L7, "width and height mixed up", "((x + dx) % width, (y + dy) % height)", "((x + dx) % height, (y + dy) % width)", T.test_L7_around),
    (T.L7, "counts itself", "            if dx != 0 or dy != 0:\n                cells", "            if True:\n                cells", T.test_L7_around),
    (T.L7, "2 is enough to be born", "        return count == 2 or count == 3\n    return count == 3", "        return count == 2 or count == 3\n    return count == 2 or count == 3", T.test_L7_generation),
    (T.L7, "count == 2 or 3", "return count == 2 or count == 3", "return count == 2 or 3", T.test_L7_generation),
    (T.L7, "changes the old set", "    born = set()\n", "    born = alive\n", T.test_L7_generation),
    (T.L7, "only looks at living cells", "            if lives_next(", "            if (x, y) in alive and lives_next(", T.test_L7_generation),
    (T.L7, "x and y mixed up", "((left + x) % width, (top + y) % height)", "((left + y) % width, (top + x) % height)", T.test_L7_picture),
    (T.L7, "sticks out", "((left + x) % width, (top + y) % height)", "(left + x, top + y)", T.test_L7_picture),
]


def main() -> int:
    passed = []
    with tempfile.TemporaryDirectory() as temp:
        helpers.ROOT = Path(temp).resolve()
        shutil.copytree(SOL / T.P, helpers.ROOT / T.P)
        for rel, what, right, wrong, test in CASES:
            path, text = helpers.ROOT / rel, (SOL / rel).read_text(encoding="utf-8")
            assert text.count(right) == 1, f"{rel}, {what}: the text to change is there {text.count(right)} times"
            path.write_text(text.replace(right, wrong), encoding="utf-8")
            try:
                test(lambda *_: None)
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
