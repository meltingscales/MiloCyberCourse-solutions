"""5m: guided practice. Functions that take values, and give one back.

The solved version.
"""

# Step 1: how many seats are still free? Use both parameters.
def seats_left(seats: int, taken: int) -> int:
    return seats - taken


# Step 2: give back a text like   mail uses port 25
def port_label(service: str, port: int) -> str:
    return f"{service} uses port {port}"


# Step 3: an account is locked after 5 failed logins or more. Give back True or False.
def is_locked(failed: int) -> bool:
    if failed >= 5:
        return True
    return False


# Step 4: call seats_left for a room with 30 seats, 12 of them taken, and keep the answer in the variable.
free = seats_left(30, 12)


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


check(1, "seats_left", [attempt(seats_left, 10, 4), attempt(seats_left, 8, 8)], [6, 0], "the first parameter minus the second one")
check(2, "port_label", attempt(port_label, "web", 443), "web uses port 443", "an f-string with both parameters in { }")
check(3, "is_locked", [attempt(is_locked, 4), attempt(is_locked, 5), attempt(is_locked, 9)], [False, True, True], "True and False are written without quotes")
check(4, "free keeps the answer", free, 18, "write the name of the function, and both numbers in ( )")


if all(results):
    print("All done.")
else:
    print(f"{results.count(True)} of {len(results)} steps are right.")
