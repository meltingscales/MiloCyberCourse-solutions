"""9c guided practice: the badge reader at the door. Fill in the four functions, then run it:  py guided.py

A line of this log looks like this:
    2026-11-03 07:58:12 | badge 0412 | refused
"""
import re
from collections import Counter
from collections.abc import Callable
from datetime import datetime

LINES = [
    "2026-11-03 07:58:12 | badge 0412 | refused",
    "2026-11-03 07:58:19 | badge 0412 | refused",
    "2026-11-03 07:59:02 | badge 0077 | open",
    "2026-11-03 07:59",
    "2026-11-03 08:03:40 | badge 0412 | open",
    "2026-11-03 08:04:11 | badge 0301 | refused",
]
PATTERN = re.compile(r"(?P<time>\S+ \S+) \| badge (?P<badge>\d+) \| (?P<result>\w+)")


def parse(line: str) -> dict | None:
    """{"time": datetime, "badge": "0412", "result": "refused"}, or None if the line doesn't fit PATTERN.

    The time looks like "%Y-%m-%d %H:%M:%S". The badge stays text, or its 0 at the start would be lost.
    """
    m = PATTERN.match(line)
    if m is None:
        return None
    return {"time": datetime.strptime(m["time"], "%Y-%m-%d %H:%M:%S"), "badge": m["badge"], "result": m["result"]}


def load(lines: list[str]) -> list[dict]:
    """parse() every line, and keep only what isn't None."""
    entries = [parse(line) for line in lines]
    return [e for e in entries if e is not None]


def refused_per_badge(entries: list[dict]) -> Counter[str]:
    """A Counter: how often was each badge refused?"""
    return Counter(e["badge"] for e in entries if e["result"] == "refused")


def alarms(counts: Counter[str], limit: int) -> list[str]:
    """The badges that were refused at least `limit` times, sorted."""
    return sorted(badge for badge, count in counts.items() if count >= limit)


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
    e1 = {"time": datetime(2026, 11, 3, 7, 58, 12), "badge": "0412", "result": "refused"}
    counts = Counter({"0412": 2, "0301": 1, "0500": 5})
    check("parse a line", lambda: parse(LINES[0]), e1)
    check("parse a broken line", lambda: parse(LINES[3]), None)
    check("load", lambda: len(load(LINES)), 5)
    check("refused per badge", lambda: refused_per_badge([e1, e1, dict(e1, badge="0077", result="open")]), Counter({"0412": 2}))
    check("alarms, limit 2", lambda: alarms(counts, 2), ["0412", "0500"])
    check("alarms, limit 9", lambda: alarms(counts, 9), [])
