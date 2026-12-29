"""5n: guided practice. A phone list, and a count.

The solved version.
"""

# Step 1: Ada has the extension 4720. Complete the dictionary.
extensions = {"kim": 4711, "ada": 4720}


# Step 2: look up a person. The dictionary and the name come in as parameters.
def extension_of(book: dict[str, int], name: str) -> int:
    return book[name]


# Step 3: write a new person into the dictionary, or a new number for somebody who's already in it.
def save_person(book: dict[str, int], name: str, number: int) -> dict[str, int]:
    book[name] = number
    return book


# Step 4: how often was each room booked? Start at 0 when the room isn't in the dictionary yet.
def count_rooms(bookings: list[str]) -> dict[str, int]:
    counts = {}
    for room in bookings:
        counts[room] = counts.get(room, 0) + 1
    return counts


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


check(1, "Ada is in the dictionary", extensions, {"kim": 4711, "ada": 4720}, "a number, without quotes")
check(2, "extension_of", attempt(extension_of, {"ben": 31, "zoe": 77}, "zoe"), 77, "what stands in the [ ]: the key you're looking for")
check(3, "save_person", attempt(save_person, {"ben": 31}, "eve", 90), {"ben": 31, "eve": 90}, "the key goes in the [ ], the value behind the =")
check(4, "count_rooms", attempt(count_rooms, ["blue", "red", "blue", "blue"]), {"blue": 3, "red": 1}, "The idea, part 3: .get(room, 0), and one more")


if all(results):
    print("All done.")
else:
    print(f"{results.count(True)} of {len(results)} steps are right.")
