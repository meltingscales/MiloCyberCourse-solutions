"""5p: guided practice. Programs that keep going when something is wrong.

The solved version.
"""

# Step 1: which exception does int("ten") raise? Write its name, without quotes. Then: the answer for such a text is 0.
def to_minutes(text: str) -> int:
    try:
        return int(text)
    except ValueError:
        return 0


# Step 2: nobody came? Then the average is 0.0, and not a crash.
def average_wait(total: int, visitors: int) -> float:
    try:
        return total / visitors
    except ZeroDivisionError:
        return 0.0


# Step 3: which line can fail here? Look up the room in the dictionary.
def phone_of(book: dict[str, int], room: str) -> int | str:
    try:
        return book[room]
    except KeyError:
        return "unknown room"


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


check(1, "to_minutes", [attempt(to_minutes, "45"), attempt(to_minutes, "ten")], [45, 0], "the first part of the last line of the error, when you try int('ten') in the REPL")
check(2, "average_wait", [attempt(average_wait, 90, 3), attempt(average_wait, 90, 0)], [30.0, 0.0], "the value for the case with 0 visitors")
check(3, "phone_of", [attempt(phone_of, {"lab": 12}, "lab"), attempt(phone_of, {"lab": 12}, "attic")], [12, "unknown room"], "a dictionary, and the key in [ ]")


if all(results):
    print("All done.")
else:
    print(f"{results.count(True)} of {len(results)} steps are right.")
