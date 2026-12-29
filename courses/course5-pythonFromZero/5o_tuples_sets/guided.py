"""5o: guided practice. Values that belong together, and values that count once.

The solved version.
"""

# Step 1: give back two values: the first name in the list, and how many names there are.
def first_and_count(names: list[str]) -> tuple[str, int]:
    return names[0], len(names)


# Step 2: unpack the tuple, for example ("mail", 25), into the two variables.
def describe(service: tuple[str, int]) -> str:
    name, port = service
    return f"{name} on port {port}"


# Step 3: how many different ports are in the list? Turn it into a set first.
def how_many_different(ports: list[int]) -> int:
    return len(set(ports))


# Step 4: both are sets. Who was invited, but isn't here?
def missing(invited: set[str], here: set[str]) -> list[str]:
    return sorted(invited - here)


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


check(1, "first_and_count", attempt(first_and_count, ["ada", "ben", "zoe"]), ("ada", 3), "two values with a comma between them: names[0], and the length")
check(2, "describe", attempt(describe, ("mail", 25)), "mail on port 25", "which variable holds the tuple?")
check(3, "how_many_different", attempt(how_many_different, [22, 80, 22, 22]), 2, "set( ) makes a set from a list")
check(4, "missing", attempt(missing, {"ada", "ben", "zoe"}, {"ben", "kim"}), ["ada", "zoe"], "The idea, part 4: the sign for 'in the first, not in the second'")


if all(results):
    print("All done.")
else:
    print(f"{results.count(True)} of {len(results)} steps are right.")
