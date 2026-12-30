"""9p: patterns and times. Read a library's front-door log without split().

`door.log` is one day at a small community library. A turnstile writes one line for
every card tap, as somebody comes IN or goes OUT:

    [09 Mar 2026 08:04] IN member=M1009 gate=south
     ^ time             ^ in/out       ^ card       ^ which door

A few lines are broken (a tap was half-written, or it's a maintenance marker).
Real logs have those: skip them, don't crash.

This lesson is the toolbox you'll use on a real attack log in 9c. Here it's friendly data:
no attackers, just two mechanical skills -- a ready-made pattern, and times you can work with.

Expected output of `python door.py`:
    68 taps (3 broken lines skipped)
    46 people came in
    arrivals by hour:
      08:00   7
      09:00   11
      10:00   6
      11:00   4
      12:00   2
      13:00   5
      14:00   8
      15:00   3
    busiest hour: 09:00
"""
import re
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent

# A regular expression ("regex") that matches one log line. Each (?P<name>...) captures a piece by name.
# You don't write regexes in this course: use this one. \S+ is "one or more non-space characters",
# \w+ is "one or more letters, digits or _", and [^\]]+ is "everything up to the closing ]".
DOOR_PATTERN = re.compile(r"\[(?P<time>[^\]]+)\] (?P<direction>IN|OUT) member=(?P<member>\S+) gate=(?P<gate>\w+)")
TIME_FORMAT = "%d %b %Y %H:%M"  # for datetime.strptime, e.g. "09 Mar 2026 08:04"


def parse_line(line: str) -> dict | None:
    """Turn one log line into a dict, or return None if the line doesn't match DOOR_PATTERN.

    {"time": datetime, "direction": str, "member": str, "gate": str}
    Hint: m = DOOR_PATTERN.match(line); if m is None: return None.
    Then datetime.strptime(m["time"], TIME_FORMAT) for the real moment.
    """
    m = DOOR_PATTERN.match(line)
    if m is None:
        return None
    return {
        "time": datetime.strptime(m["time"], TIME_FORMAT),
        "direction": m["direction"],
        "member": m["member"],
        "gate": m["gate"],
    }


def load(path: Path) -> list[dict]:
    """parse_line() every line of the file; keep only the lines that parsed (not None)."""
    with open(path, encoding="utf-8", errors="replace") as f:
        return [entry for entry in map(parse_line, f) if entry is not None]


def arrivals_by_hour(entries: list[dict]) -> dict[str, int]:
    """How many people came IN in each hour: {"08:00": 6, "09:00": 11, ...}.

    Count only the entries whose direction is "IN". The key is the hour the arrival happened,
    written entry["time"].strftime("%H:00"). Build the dict yourself (9b), not with Counter.
    """
    counts: dict[str, int] = {}
    for entry in entries:
        if entry["direction"] != "IN":
            continue
        hour = entry["time"].strftime("%H:00")
        if hour not in counts:
            counts[hour] = 0
        counts[hour] += 1
    return counts


def main() -> None:
    lines = (HERE / "door.log").read_text(encoding="utf-8").splitlines()
    entries = load(HERE / "door.log")
    print(f"{len(entries)} taps ({len(lines) - len(entries)} broken lines skipped)")
    arrivals = [e for e in entries if e["direction"] == "IN"]
    print(f"{len(arrivals)} people came in")
    by_hour = arrivals_by_hour(entries)
    print("arrivals by hour:")
    for hour, count in sorted(by_hour.items()):
        print(f"  {hour}   {count}")
    busiest = max(by_hour, key=lambda hour: (by_hour[hour], hour))
    print(f"busiest hour: {busiest}")


if __name__ == "__main__":
    main()
