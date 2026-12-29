"""5r: guided practice. Write a file, read it, and add to it.

The solved version.
"""

# Step 1: write each name on a line of its own. Which mode starts a new file? And what does each line need at its end?
def save_names(path: str, names: list[str]) -> None:
    with open(path, "w", encoding="utf-8") as file:
        for name in names:
            file.write(name + "\n")


# Step 2: read the names back into a list, without the line breaks.
def load_names(path: str) -> list[str]:
    names = []
    with open(path, encoding="utf-8") as file:
        for line in file:
            names.append(line.strip())
    return names


# Step 3: add one name at the end, and keep the names that are already there.
def add_name(path: str, name: str) -> None:
    with open(path, "a", encoding="utf-8") as file:
        file.write(name + "\n")


# ---------- Don't change anything below this line: it checks your steps ----------
import tempfile
from collections.abc import Callable
from pathlib import Path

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


def after(function: Callable, value: object, start: str) -> object:
    """What's in a practice file after the function has worked on it."""
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "names.txt"
        path.write_text(start, encoding="utf-8")
        problem = attempt(function, str(path), value)
        return path.read_text(encoding="utf-8") if problem is None else problem


def loaded(text: str) -> object:
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "names.txt"
        path.write_text(text, encoding="utf-8")
        return attempt(load_names, str(path))


check(1, "save_names", after(save_names, ["ada", "ben"], "old\n"), "ada\nben\n", "the mode is one letter in quotes. A line break is written as backslash n, in quotes")
check(2, "load_names", loaded("ada\nben\n"), ["ada", "ben"], "line is a text with a line break at its end. Which function cuts that off?")
check(3, "add_name", after(add_name, "zoe", "ada\nben\n"), "ada\nben\nzoe\n", "one letter in quotes, like in append")


if all(results):
    print("All done.")
else:
    print(f"{results.count(True)} of {len(results)} steps are right.")
