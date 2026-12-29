"""9b guided practice: how long do repairs take? Fill in the three functions, then run it:  py guided.py

Each line at the end says ok, not yet or todo.
"""
from collections.abc import Callable

ROWS = [
    {"mechanic": "Tom", "minutes": 30},
    {"mechanic": "Mia", "minutes": 45},
    {"mechanic": "Tom", "minutes": 50},
    {"mechanic": "Lea", "minutes": 45},
]


def group(rows: list[dict]) -> dict[str, list[int]]:
    """One list of minutes per mechanic: {"Tom": [30, 50], "Mia": [45], "Lea": [45]}"""
    groups = {}
    for row in rows:
        if row["mechanic"] not in groups:
            groups[row["mechanic"]] = []
        groups[row["mechanic"]].append(row["minutes"])
    return groups


def shortest_first(pairs: list[tuple[str, int]]) -> list[tuple[str, int]]:
    """Sort pairs like ("Tom", 80) by their number, smallest first."""
    return sorted(pairs, key=lambda pair: pair[1])


def longest_first(pairs: list[tuple[str, int]]) -> list[tuple[str, int]]:
    """Biggest number first. Pairs with the same number: by name, from A to Z."""
    return sorted(pairs, key=lambda pair: (-pair[1], pair[0]))


# ---------------- the checks: nothing to change below this line ----------------
def check(name: str, call: Callable, expected: object) -> None:
    try:
        got = call()
    except NotImplementedError:
        print(f"todo     {name}")
    except Exception as error:
        print(f"not yet  {name}: Python says {type(error).__name__}: {error}")
    else:
        print(f"ok       {name}" if got == expected else f"not yet  {name}: expected {expected!r}, got {got!r}")


if __name__ == "__main__":
    pairs = [("Tom", 80), ("Mia", 45), ("Lea", 45), ("Ben", 60)]
    check("group", lambda: group(ROWS), {"Tom": [30, 50], "Mia": [45], "Lea": [45]})
    check("shortest first", lambda: shortest_first(pairs), [("Mia", 45), ("Lea", 45), ("Ben", 60), ("Tom", 80)])
    check("longest first", lambda: longest_first(pairs), [("Tom", 80), ("Ben", 60), ("Lea", 45), ("Mia", 45)])
