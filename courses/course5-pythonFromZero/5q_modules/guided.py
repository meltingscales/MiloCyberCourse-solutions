"""5q: guided practice. Modules from Python, and one of your own.

The solved version.
"""
import random
from datetime import date

import office


# Step 1: how many days are there between two dates? .days turns the answer into a number.
def days_between(first: date, last: date) -> int:
    return (last - first).days


# Step 2: pick one of the doors by chance. rng is a random generator, like in the demo.
def pick_door(rng: random.Random, doors: list[str]) -> str:
    return rng.choice(doors)


# Step 3: two generators that should give the same numbers. What does the second one need?
def same_numbers(seed: int) -> bool:
    one = random.Random(seed)
    two = random.Random(seed)
    return one.randint(1, 1000000) == two.randint(1, 1000000)


# Step 4: office.py is in this folder. Call its function badge_text with the name.
def badge_for(name: str) -> str:
    return office.badge_text(name)


# ---------- Don't change anything below this line: it checks your steps ----------
from collections.abc import Callable

results = []


def attempt(function: Callable, *values: object) -> object:
    """What the function gives back, or its error as text."""
    try:
        return function(*values)
    except Exception as error:
        return f"{type(error).__name__}: {error}"


def check(step: int, task: str, got: object, wanted: object, hint: str) -> None:
    results.append(got == wanted)
    if got == wanted:
        print(f"[ok]      step {step}: {task}")
    else:
        print(f"[not yet] step {step}: {task}")
        print(f"          expected: {wanted!r}")
        print(f"          got:      {got!r}")
        print(f"          hint:     {hint}")


check(1, "days_between", attempt(days_between, date(2026, 5, 1), date(2026, 5, 15)), 14, "dates can be subtracted: the later one minus the earlier one")
check(2, "pick_door", attempt(pick_door, random.Random(3), ["north door"]), "north door", "choice needs the list that it chooses from")
check(3, "same_numbers", attempt(same_numbers, 42), True, "The idea, part 2: when are two generators the same?")
check(4, "badge_for", attempt(badge_for, "ada"), "VISITOR ada", "the module, a dot, the function, and the name in ( )")


if all(results):
    print("All done.")
else:
    print(f"{results.count(True)} of {len(results)} steps are right.")
