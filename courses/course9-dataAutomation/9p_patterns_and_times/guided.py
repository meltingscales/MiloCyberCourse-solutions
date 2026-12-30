"""9p guided practice: a parcel locker's pickup log. Fill in the three functions, then run it:  py guided.py

Each line at the end says ok, not yet or todo. The grader doesn't look at this file.
"""
import re
from collections.abc import Callable
from datetime import datetime

LINES = [
    "2026-04-02 09:05 locker=B07 pkg=PK552",
    "2026-04-02 09:40 locker=A12 pkg=PK553",
    "2026-04-02 1",                            # cut off: it should be skipped
    "2026-04-02 10:10 locker=B07 pkg=PK554",
]

PATTERN = re.compile(r"(?P<time>\d{4}-\d\d-\d\d \d\d:\d\d) locker=(?P<locker>\S+) pkg=(?P<pkg>\S+)")
TIME_FORMAT = "%Y-%m-%d %H:%M"


def parse(line: str) -> dict | None:
    """Return {"time": datetime, "locker": str, "pkg": str}, or None if the line doesn't match PATTERN."""
    m = PATTERN.match(line)
    if m is None:
        return None
    return {"time": datetime.strptime(m["time"], TIME_FORMAT), "locker": m["locker"], "pkg": m["pkg"]}


def only_good(lines: list[str]) -> list[dict]:
    """parse() every line, and keep only the ones that are not None."""
    return [entry for entry in map(parse, lines) if entry is not None]


def per_hour(entries: list[dict]) -> dict[str, int]:
    """How many pickups in each hour: the key is entry["time"].strftime("%H:00"). Build the dict yourself (9b)."""
    counts: dict[str, int] = {}
    for entry in entries:
        hour = entry["time"].strftime("%H:00")
        if hour not in counts:
            counts[hour] = 0
        counts[hour] += 1
    return counts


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


GOOD = [
    {"time": datetime(2026, 4, 2, 9, 5), "locker": "B07", "pkg": "PK552"},
    {"time": datetime(2026, 4, 2, 9, 40), "locker": "A12", "pkg": "PK553"},
    {"time": datetime(2026, 4, 2, 10, 10), "locker": "B07", "pkg": "PK554"},
]

if __name__ == "__main__":
    check("parse", lambda: parse(LINES[0]), GOOD[0])
    check("parse skips a broken line", lambda: parse(LINES[2]), None)
    check("only_good", lambda: only_good(LINES), GOOD)
    check("per_hour", lambda: per_hour(only_good(LINES)), {"09:00": 2, "10:00": 1})
