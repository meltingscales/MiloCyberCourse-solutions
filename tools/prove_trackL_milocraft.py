"""Prove that the grader catches typical wrong solutions of L16 (MiloCraft), one at a time, and show the message the learner gets.

    python tools/prove_trackL_milocraft.py ../MiloCyberCourse          # needs pytest; exit code 1 if a wrong solution passes

Each case takes the finished file, changes one thing (at its last place: the first one may be in the docstring), and runs the milestone's test on it.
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
import test_trackL_milocraft as T  # noqa: E402

CASES = {  # file: (test, [(what's wrong, the right text, the wrong text)])
    T.WORLD: (T.test_L16_world, [
        ("a new generator each time", "row.append(rng.uniform(4, 14))", "row.append(random.Random(seed).uniform(4, 14))"),
        ("no seed", "random.Random(seed)", "random.Random()"),
        ("whole numbers", "rng.uniform(4, 14)", "rng.randint(4, 14)"),
        ("one row, many times", "        rows.append(row)\n", "        rows = [row] * many\n"),
        ("x and z swapped", "    column, right = x // CELL, x % CELL / CELL\n    row, down = z // CELL, z % CELL / CELL", "    column, right = z // CELL, z % CELL / CELL\n    row, down = x // CELL, x % CELL / CELL"),
        ("rounds", "return int(top * (1 - down) + bottom * down)", "return round(top * (1 - down) + bottom * down)"),
        ("decimals", "return int(top * (1 - down) + bottom * down)", "return top * (1 - down) + bottom * down"),
        ("the weights are swapped", "top * (1 - down) + bottom * down", "top * down + bottom * (1 - down)"),
        ("only the top corners", "return int(top * (1 - down) + bottom * down)", "return int(top)"),
        ("grass at the bottom", 'return blocks + ["earth", "earth", "grass"]', 'return (blocks + ["earth", "earth", "grass"])[::-1]'),
        ("no beach", "if height <= BEACH:", "if False:"),
        ("beach one too low", "if height <= BEACH:", "if height < BEACH:"),
        ("one block too many", "(height - 4)", "(height - 3)"),
        ("leaves in place of the trunk", "    for up in range(4):\n        blocks[(x, y + up, z)] = \"trunk\"\n", "    for up in range(4):\n        blocks.setdefault((x, y + up, z), \"trunk\")\n"),
        ("the trunk is too short", "for up in range(4):", "for up in range(3):"),
        ("no top", "    blocks[(x, y + 5, z)] = \"leaves\"\n", ""),
        ("no check of the edges", "    if not (0 <= x < WIDE and 0 <= y < TALL and 0 <= z < WIDE):\n        return False\n", ""),
        ("one too far", "0 <= x < WIDE", "0 <= x <= WIDE"),
        ("stores air", "    if block == \"air\":\n        world.pop(place, None)\n    else:\n        world[place] = block", "    world[place] = block"),
        ("crash with air on air", "world.pop(place, None)", "del world[place]"),
        ("forgets return True", "        world[place] = block\n    return True", "        world[place] = block"),
    ]),
    T.LOOK: (T.test_L16_look, [
        ("degrees", "    view, tilt = math.radians(view), math.radians(tilt)\n", ""),
        ("too long", "return math.cos(view) * math.cos(tilt), math.sin(tilt), math.sin(view) * math.cos(tilt)", "return math.cos(view), math.sin(tilt), math.sin(view)"),
        ("upside down", "math.cos(tilt), math.sin(tilt), math", "math.cos(tilt), -math.sin(tilt), math"),
        ("the distance after the step", "        if distance > far:", "        distance = min(next_x, next_y, next_z)\n        if distance > far:"),
        ("never ends", "        if distance > far:\n            return None\n", ""),
        ("looks at the start", "    while True:\n", "    if (x, y, z) in world:\n        return (x, y, z), \"x\", 0\n    while True:\n"),
        ("the wrong comparison", "if next_x <= next_y and next_x <= next_z:", "if next_x <= next_y:"),
        ("always forward", "y += 1 if dy > 0 else -1", "y += 1"),
        ("no abs", "next_z += 1 / abs(dz)", "next_z += 1 / dz"),
        ("the line, not the side", 'distance, side = next_z, "z"', 'distance, side = next_z, "x"'),
        ("two answers", "return (x, y, z), side, distance", "return (x, y, z), side"),
        ("the picture is upside down", "return z % 1, 1 - y % 1", "return z % 1, y % 1"),
        ("stripes", "return z % 1, 1 - y % 1", "return x % 1, 1 - y % 1"),
        ("the top is a stripe", "return x % 1, z % 1", "return x % 1, 1 - y % 1"),
        ("top and bottom", "1.0 if dy < 0 else 0.5", "1.0 if dy > 0 else 0.5"),
        ("no bottom", "return 1.0 if dy < 0 else 0.5", "return 1.0"),
    ]),
    T.MOVE: (T.test_L16_move, [
        ("a point", "    for block_x in range(math.floor(x - HALF), math.floor(x + HALF) + 1):", "    for block_x in range(math.floor(x), math.floor(x) + 1):"),
        ("the right shoulder", "math.floor(x + HALF) + 1", "math.floor(x + HALF)"),
        ("no head", "range(math.floor(y), math.floor(y + HIGH) + 1)", "range(math.floor(y), math.floor(y) + 1)"),
        ("water is hard", "not in THROUGH", "!= \"air\""),
        ("the end of the world", "            if not (0 <= block_x < WIDE and 0 <= block_z < WIDE):\n                return False\n", ""),
        ("below the world", "block_y < 0 or ", ""),
        ("return in the loop", "                    return False\n    return True", "                    return False\n        return True"),
        ("sticks", "    if is_free(world, x + dx, y, z):\n        x += dx\n    if is_free(world, x, y + dy, z):\n        y += dy\n    if is_free(world, x, y, z + dz):\n        z += dz", "    if is_free(world, x + dx, y + dy, z + dz):\n        x, y, z = x + dx, y + dy, z + dz"),
        ("through walls", "    if is_free(world, x, y, z + dz):\n        z += dz", "    z += dz"),
        ("from the old place", "if is_free(world, x, y, z + dz):", "if is_free(world, you[0], you[1], z + dz):"),
        ("the other way round", "return not is_free(world, x, y - 0.05, z)", "return is_free(world, x, y - 0.05, z)"),
        ("only the middle", "return not is_free(world, x, y - 0.05, z)", "return (math.floor(x), math.floor(y - 0.05), math.floor(z)) in world"),
        ("jumps in the air", "    if standing:\n        return JUMP if jump else 0\n", "    if jump:\n        return JUMP\n    if standing:\n        return 0\n"),
        ("min", "return max(speed - GRAVITY * seconds, FASTEST)", "return min(speed - GRAVITY * seconds, FASTEST)"),
        ("no limit", "return max(speed - GRAVITY * seconds, FASTEST)", "return speed - GRAVITY * seconds"),
        ("no time", "GRAVITY * seconds", "GRAVITY"),
    ]),
    T.DIG: (T.test_L16_dig, [
        ("behind the block", "x - 1 if dx > 0 else x + 1", "x + 1 if dx > 0 else x - 1"),
        ("always above", "y - 1 if dy > 0 else y + 1", "y + 1"),
        ("the wrong direction", "z - 1 if dz > 0 else z + 1", "z - 1 if dx > 0 else z + 1"),
        ("takes the base", 'if block in ("air", "water", "base"):', 'if block in ("air", "water"):'),
        ("gives air", 'if block in ("air", "water", "base"):', 'if block in ("water", "base"):'),
        ("grass", '    if block == "grass":\n        return "earth"\n', ""),
        ("digs itself", '    block = world.get(place, "air")\n    if block in', '    block = world.pop(place, "air")\n    if block in'),
        ("touching counts", "y < your_y + HIGH and your_y < y + 1", "y <= your_y + HIGH and your_y <= y + 1"),
        ("or", "            and y < your_y + HIGH", "            or y < your_y + HIGH"),
        ("no height", "            and y < your_y + HIGH and your_y < y + 1\n", ""),
        ("no edges", "    if not (0 <= x < WIDE and 0 <= y < TALL and 0 <= z < WIDE):\n        return False\n", ""),
        ("on another block", '    if world.get(place, "air") not in THROUGH:\n        return False\n', ""),
        ("not in water", "not in THROUGH", '!= "air"'),
        ("into yourself", "return not inside_you(place, you)", "return True"),
    ]),
    T.BAG: (T.test_L16_bag, [
        ("no limit", " and slot[1] < LIMIT", ""),
        ("one too many", "slot[1] < LIMIT", "slot[1] <= LIMIT"),
        ("first the empty slot", "    for slot in bag:\n        if slot is not None and slot[0] == name and slot[1] < LIMIT:\n            slot[1] += 1\n            return True\n    for number, slot in enumerate(bag):\n        if slot is None:\n            bag[number] = [name, 1]\n            return True\n",
         "    for number, slot in enumerate(bag):\n        if slot is None:\n            bag[number] = [name, 1]\n            return True\n    for slot in bag:\n        if slot is not None and slot[0] == name and slot[1] < LIMIT:\n            slot[1] += 1\n            return True\n"),
        ("all empty slots", "            bag[number] = [name, 1]\n            return True\n", "            bag[number] = [name, 1]\n"),
        ("a tuple", "[name, 1]", "(name, 1)"),
        ("no False", "            return True\n    return False", "            return True"),
        ("None isn't a slot", "if slot is not None and slot[0] == name and slot[1] < LIMIT:", "if slot[0] == name and slot[1] < LIMIT:"),
        ("0 stones", "    if slot[1] == 0:\n        bag[number] = None\n", ""),
        ("takes all", "    slot[1] -= 1\n    if slot[1] == 0:\n        bag[number] = None\n", "    bag[number] = None\n"),
        ("an empty slot", "    if slot is None:\n        return None\n", ""),
        ("counts slots", "total += slot[1]", "total += 1"),
        ("only the first", "            total += slot[1]\n    return total", "            return slot[1]\n    return total"),
        ("no circle", "return (number + step) % len(bag)", "return number + step"),
        ("always 8", "% len(bag)", "% 8"),
    ]),
    T.CRAFT: (T.test_L16_craft, [
        ("all of it is missing", "result[name] = many - have", "result[name] = many"),
        ("0 is missing", "if have < many:", "if have <= many:"),
        ("changes the recipe", "    for name, many in needs.items():\n        have = count(bag, name)\n        if have < many:\n            result[name] = many - have\n    return result", "    for name in needs:\n        needs[name] -= count(bag, name)\n    return {name: many for name, many in needs.items() if many > 0}"),
        ("only one slot", "            many -= taken\n", "            many = 0\n"),
        ("below 0", "taken = min(many, slot[1])", "taken = many"),
        ("0 stones", "            if slot[1] == 0:\n                bag[number] = None\n", ""),
        ("the old bag", "    new = copy_bag(bag)", "    new = bag"),
        ("a quick copy", "    new = copy_bag(bag)", "    new = bag.copy()"),
        ("doesn't look what's missing", "    if missing(bag, recipe[\"needs\"]):\n        return None\n", ""),
        ("no room", "        if not add(new, recipe[\"makes\"]):\n            return None\n", "        add(new, recipe[\"makes\"])\n"),
        ("only one", "for _ in range(recipe[\"many\"]):", "for _ in range(1):"),
        ("takes one of each", "take_out(new, name, many)", "take_out(new, name, 1)"),
        ("True, not the bag", "            return None\n    return new", "            return None\n    return True"),
    ]),
    T.SAVE: (T.test_L16_save, [
        ("forgets the holes", "        if place not in now:\n            result[place] = \"air\"", "        pass"),
        ("only new places", "if start.get(place) != block:", "if place not in start:"),
        ("everything", "        if start.get(place) != block:\n            result[place] = block", "        result[place] = block"),
        ("not sorted", "sorted(save[\"blocks\"].items())", "save[\"blocks\"].items()"),
        ("no last line end", "return \"\\n\".join(lines) + \"\\n\"", "return \"\\n\".join(lines)"),
        ("a list", "return \"\\n\".join(lines) + \"\\n\"", "return lines"),
        ("None in the file", "lines.append(\"bag empty\")", "lines.append(\"bag None\")"),
        ("no limits", "    if not low <= number <= high:\n        raise ValueError(f\"{text} should be from {low} to {high}\")\n", ""),
        ("the last number", "low <= number <= high", "low <= number < high"),
        ("text", "    return number\n", "    return text\n"),
        ("no name in the message", "raise ValueError(f\"{text} isn't a whole number\") from None", "raise ValueError(\"wrong\") from None"),
        ("None, not an error", "raise ValueError(f\"{text} should be from {low} to {high}\")", "return None"),
        ("no count of the words", 'word == "block" and len(rest) == 4 and (rest[3]', 'word == "block" and (rest[3]'),
        ("any block", "if word == \"bag\" and len(rest) == 2 and rest[0] in names:", "if word == \"bag\" and len(rest) == 2:"),
        ("99999 stones", "whole_number(rest[1], 1, LIMIT)", "int(rest[1])"),
        ("the base", "whole_number(rest[1], 1, TALL - 1)", "whole_number(rest[1], 0, TALL - 1)"),
        ("one too far", "whole_number(rest[2], 0, WIDE - 1)", "whole_number(rest[2], 0, WIDE)"),
        ("other words", "    raise ValueError(f\"I don't understand: {line[:40]}\")\n", ""),
        ("no air", " or rest[3] == \"air\"", ""),
        ("no check of your place", "return \"you\", your_place(rest)", "return \"you\", tuple(float(word) for word in rest)"),
    ]),
}


def main() -> int:
    passed, number = [], 0
    with tempfile.TemporaryDirectory() as temp:
        helpers.ROOT = Path(temp)
        shutil.copytree(SOL / T.P, helpers.ROOT / T.P)
        for rel, (test, wrongs) in CASES.items():
            path, text = helpers.ROOT / rel, (SOL / rel).read_text(encoding="utf-8")
            for what, right, wrong in wrongs:
                assert right in text, f"{rel}, {what}: the text to change isn't there"
                number += 1
                path.write_text(wrong.join(text.rsplit(right, 1)), encoding="utf-8")
                try:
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
