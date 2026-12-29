"""5l: guided practice. Functions that print a visitor badge.

The solved version.
"""

# Step 1: this function prints the border of a badge:  +---------+
def print_border():
    print("+---------+")


# Step 2: a badge is a border, the text, and a border again. Call the function for the last line.
def print_badge():
    print_border()
    print("| VISITOR |")
    print_border()


# Step 3: two visitors need two badges. Call print_badge twice, and don't copy its lines.
def print_two_badges():
    print_badge()
    print_badge()


# ---------- Don't change anything below this line: it checks your steps ----------
import contextlib
import io

results = []


def attempt(function, *values):
    """What the function gives back, or its error as text."""
    try:
        return function(*values)
    except Exception as error:
        return f"{type(error).__name__}: {error}"


def check(step, task, got, wanted, hint):
    results.append(got == wanted)
    if got == wanted:
        print(f"[ok]      step {step}: {task}")
    else:
        print(f"[not yet] step {step}: {task}")
        print(f"          expected: {wanted!r}")
        print(f"          got:      {got!r}")
        print(f"          hint:     {hint}")


def printed(function):
    """The lines that the function prints, as a list."""
    screen = io.StringIO()
    with contextlib.redirect_stdout(screen):
        problem = attempt(function)
    return screen.getvalue().splitlines() if problem is None else problem


BORDER = ["+---------+"]
BADGE = BORDER + ["| VISITOR |"] + BORDER
check(1, "print_border prints the border", printed(print_border), BORDER, "a text in quotes: a plus, nine minus signs, a plus")
check(2, "print_badge prints three lines", printed(print_badge), BADGE, "a call is the name with (): which function prints a border?")
check(3, "print_two_badges prints two badges", printed(print_two_badges), BADGE + BADGE, "write the same call on both lines")


if all(results):
    print("All done.")
else:
    print(f"{results.count(True)} of {len(results)} steps are right.")
