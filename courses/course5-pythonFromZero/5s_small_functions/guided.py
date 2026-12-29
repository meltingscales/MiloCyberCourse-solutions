"""5s: guided practice. Who prints the most? A small program in small functions.

The solved version.
"""

# The plan in words:
#   1. take one line apart: who, and how many pages
#   2. go through all the lines, and add up the pages for each person
#   3. turn the result into lines of text
#   4. put the steps together
JOBS = ["kim 12", "ada 3", "kim 30", "ben 7", "ada 5"]


# Step 1: "kim 12" becomes ("kim", 12), and 12 has to be a number.
def parse_job(line: str) -> tuple[str, int]:
    name, pages = line.split()
    return name, int(pages)


# Step 2: this function uses the one above. Give it the line.
def pages_per_person(lines: list[str]) -> dict[str, int]:
    totals = {}
    for line in lines:
        name, pages = parse_job(line)
        totals[name] = totals.get(name, 0) + pages
    return totals


# Step 3: one text for each person, for example   kim: 42 pages
def report_lines(totals: dict[str, int]) -> list[str]:
    rows = []
    for name in sorted(totals):
        rows.append(f"{name}: {totals[name]} pages")
    return rows


# Step 4: put it together. What does report_lines need?
def make_report(lines: list[str]) -> list[str]:
    return report_lines(pages_per_person(lines))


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


check(1, "parse_job", attempt(parse_job, "zoe 8"), ("zoe", 8), "split gives texts. Which function makes a number from a text?")
check(2, "pages_per_person", attempt(pages_per_person, ["zoe 8", "eve 2", "zoe 2"]), {"zoe": 10, "eve": 2}, "call the function from step 1")
check(3, "report_lines", attempt(report_lines, {"zoe": 10, "eve": 2}), ["eve: 2 pages", "zoe: 10 pages"], "an f-string with the name, and the number from the dictionary")
check(4, "make_report", attempt(make_report, JOBS), ["ada: 8 pages", "ben: 7 pages", "kim: 42 pages"], "it needs the totals, and another function makes them from the lines")


if all(results):
    print("All done.")
else:
    print(f"{results.count(True)} of {len(results)} steps are right.")
