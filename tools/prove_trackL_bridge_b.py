"""Prove that the grader catches typical wrong solutions of trackL's L19 (backpack) and L20 (a saved game), one at a time, and show the message the learner gets.

    python tools/prove_trackL_bridge_b.py ../MiloCyberCourse          # needs pytest; exit code 1 if a wrong solution passes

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
import test_trackL_bridge_b as T  # noqa: E402

TWO_LOOPS = """    for number, slot in enumerate(pack):
        if slot is not None and slot[0] == thing and slot[1] < LIMIT:
            return number
    for number, slot in enumerate(pack):
        if slot is None:
            return number
    return None
"""
COPY = """    new: Pack = []
    for slot in pack:
        if slot is None:
            new.append(None)
        else:
            new.append(list(slot))
    return new
"""
SECOND_CHECK = """    if number < low or number > high:
        raise ValueError(f"{text} should be a whole number from {low} to {high}")
"""
CATCH = """    try:
        number = int(text)
    except ValueError:
        raise ValueError(f"{text} should be a whole number from {low} to {high}") from None
"""
CASES = [  # (file, what's wrong, the right text, the wrong text, the test)
    (T.L19, "one loop for both", TWO_LOOPS, "    for number, slot in enumerate(pack):\n        if slot is None or slot[0] == thing and slot[1] < LIMIT:\n            return number\n    return None\n", T.test_L19_put),
    (T.L19, "one too many in a slot", "slot[1] < LIMIT", "slot[1] <= LIMIT", T.test_L19_put),
    (T.L19, "forgets the limit", " and slot[1] < LIMIT", "", T.test_L19_put),
    (T.L19, "looks into an empty slot", "        if slot is not None and slot[0] == thing and slot[1] < LIMIT:", "        if slot[0] == thing and slot[1] < LIMIT:", T.test_L19_put),
    (T.L19, "gives the slot and not its number", "slot[1] < LIMIT:\n            return number", "slot[1] < LIMIT:\n            return slot", T.test_L19_put),
    (T.L19, "0 counts as nothing", "    if number is None:\n        return False\n", "    if not number:\n        return False\n", T.test_L19_put),
    (T.L19, "forgets to say True", "        slot[1] += 1\n    return True\n", "        slot[1] += 1\n", T.test_L19_put),
    (T.L19, "a new slot has 0 in it", "pack[number] = [thing, 1]", "pack[number] = [thing, 0]", T.test_L19_put),
    (T.L19, "overwrites a used slot", "    if slot is None:\n        pack[number] = [thing, 1]\n    else:\n        slot[1] += 1\n", "    pack[number] = [thing, 1]\n", T.test_L19_put),
    (T.L19, "counts slots", "total += slot[1]", "total += 1", T.test_L19_how_many),
    (T.L19, "hands over the whole slot", "wanted(slot[0])", "wanted(slot)", T.test_L19_how_many),
    (T.L19, "never calls the function", "wanted(slot[0])", "wanted", T.test_L19_how_many),
    (T.L19, "asks for bread itself", "wanted(slot[0])", 'slot[0] == "bread"', T.test_L19_how_many),
    (T.L19, "calls it without a value", "wanted(slot[0])", "wanted()", T.test_L19_how_many),
    (T.L19, "returns inside the loop", "            total += slot[1]\n    return total", "            total += slot[1]\n        return total", T.test_L19_how_many),
    (T.L19, "leaves a slot with 0", "            if slot[1] == 0:\n                pack[number] = None\n", "", T.test_L19_take_away),
    (T.L19, "empties only its own name", "pack[number] = None\n    return taken", "slot = None\n    return taken", T.test_L19_take_away),
    (T.L19, "takes many out of each slot", "min(many - taken, slot[1])", "min(many, slot[1])", T.test_L19_take_away),
    (T.L19, "goes below 0", "min(many - taken, slot[1])", "many - taken", T.test_L19_take_away),
    (T.L19, "only the first slot", "                pack[number] = None\n    return taken", "                pack[number] = None\n            return taken\n    return taken", T.test_L19_take_away),
    (T.L19, "says what was asked for", "    return taken\n", "    return many\n", T.test_L19_take_away),
    (T.L19, "takes out of every slot", "        if slot is not None and slot[0] == thing:\n            now", "        if slot is not None:\n            now", T.test_L19_take_away),
    (T.L19, "a shallow copy", COPY, "    return pack.copy()\n", T.test_L19_trade),
    (T.L19, "no copy at all", COPY, "    return pack\n", T.test_L19_trade),
    (T.L19, "the slots are shared", "new.append(list(slot))", "new.append(slot)", T.test_L19_trade),
    (T.L19, "drops the empty slots", "            new.append(None)\n", "            continue\n", T.test_L19_trade),
    (T.L19, "trades with the old backpack", "    new = real_copy(pack)\n", "    new = pack\n", T.test_L19_trade),
    (T.L19, "doesn't look if it was enough", "    if take_away(new, pay, price) < price:\n        return None\n", "    take_away(new, pay, price)\n", T.test_L19_trade),
    (T.L19, "the exact price isn't enough", "take_away(new, pay, price) < price", "take_away(new, pay, price) <= price", T.test_L19_trade),
    (T.L19, "doesn't look if there was room", "        if not put_in(new, get):\n            return None\n", "        put_in(new, get)\n", T.test_L19_trade),
    (T.L19, "only one comes in", "    for _ in range(many):\n        if not put_in(new, get):\n            return None\n", "    if not put_in(new, get):\n        return None\n", T.test_L19_trade),
    (T.L19, "gives back True", "            return None\n    return new\n", "            return None\n    return True\n", T.test_L19_trade),
    (T.L20, "gives back None", '        raise ValueError(f"I don\'t know {text}")\n', "        return None\n", T.test_L20_raise),
    (T.L20, "returns the error", '        raise ValueError(f"I don\'t know {text}")\n', '        return ValueError(f"I don\'t know {text}")\n', T.test_L20_raise),
    (T.L20, "a message without the text", 'f"I don\'t know {text}"', '"I don\'t know that"', T.test_L20_raise),
    (T.L20, "forgets to give the text back", "    return text\n", "", T.test_L20_raise),
    (T.L20, "looks for a part of a text", "if text not in allowed:", "if not any(text in a for a in allowed):", T.test_L20_raise),
    (T.L20, "lets the message of int through", CATCH, "    number = int(text)\n", T.test_L20_raise),
    (T.L20, "forgets low and high", SECOND_CHECK, "", T.test_L20_raise),
    (T.L20, "only looks at high", "number < low or number > high", "number > high", T.test_L20_raise),
    (T.L20, "low isn't allowed", "number < low or", "number <= low or", T.test_L20_raise),
    (T.L20, "high isn't allowed", "or number > high", "or number >= high", T.test_L20_raise),
    (T.L20, "and in place of or", "number < low or number > high", "number < low and number > high", T.test_L20_raise),
    (T.L20, "gives back a text", "    return number\n", "    return text\n", T.test_L20_raise),
    (T.L20, "raises something else", SECOND_CHECK, SECOND_CHECK.replace("raise ValueError", "raise KeyError"), T.test_L20_raise),
    (T.L20, "doesn't count the words of day", 'if word == "day" and len(rest) == 1:', 'if word == "day":', T.test_L20_read_line),
    (T.L20, "one word is enough for a bed", "len(rest) == 3:\n        place, plant, age = rest", "len(rest) >= 3:\n        place, plant, age = rest[:3]", T.test_L20_read_line),
    (T.L20, "believes the name of the plant", "one_of(plant, PLANTS)", "plant", T.test_L20_read_line),
    (T.L20, "believes the place", "one_of(place, PLACES)", "place", T.test_L20_read_line),
    (T.L20, "day 0 is fine", "number_between(rest[0], 1, MAX_DAY)", "number_between(rest[0], 0, MAX_DAY)", T.test_L20_read_line),
    (T.L20, "the age is a text", "number_between(age, 0, MAX_AGE))", "age)", T.test_L20_read_line),
    (T.L20, "forgets everything else", '    raise ValueError(f"I don\'t understand: {line[:30]}")\n', "", T.test_L20_read_line),
    (T.L20, "forgets the first word", 'return "coins", number_between', "return number_between", T.test_L20_read_line),
    (T.L20, "not sorted", 'sorted(garden["beds"].items())', 'garden["beds"].items()', T.test_L20_save_text),
    (T.L20, "no line break at the end", '"\\n".join(lines) + "\\n"', '"\\n".join(lines)', T.test_L20_save_text),
    (T.L20, "forgets the first line", "lines = [FIRST, f\"day", "lines = [f\"day", T.test_L20_save_text),
    (T.L20, "gives back the list", 'return "\\n".join(lines) + "\\n"', "return lines", T.test_L20_save_text),
    (T.L20, "writes the whole tuple", "{place} {plant} {age}", "{place} {(plant, age)}", T.test_L20_save_text),
    (T.L20, "forgets what's gone", "        if place not in after:\n            gone.append(place)\n", "        pass\n", T.test_L20_compare),
    (T.L20, "new ones are changed, too", "        if place not in before:\n            new.append(place)\n        elif before[place] != after[place]:", "        if place not in before:\n            new.append(place)\n        if before.get(place) != after[place]:", T.test_L20_compare),
    (T.L20, "KeyError for a new place", "        if place not in before:\n            new.append(place)\n        elif before[place]", "        if before[place]", T.test_L20_compare),
    (T.L20, "compares only the plant", "before[place] != after[place]", "before[place][0] != after[place][0]", T.test_L20_compare),
    (T.L20, "not sorted", "for place in sorted(after):", "for place in after:", T.test_L20_compare),
    (T.L20, "new and gone mixed up", "return new, changed, gone", "return gone, changed, new", T.test_L20_compare),
]


def main() -> int:
    passed = []
    with tempfile.TemporaryDirectory() as temp:
        helpers.ROOT = Path(temp).resolve()
        for rel in {case[0] for case in CASES}:
            shutil.copytree((SOL / rel).parent, (helpers.ROOT / rel).parent)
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
