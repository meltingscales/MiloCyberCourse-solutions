"""9o, part 2, version B (for a retake): who tried the doors until one opened?

A line of b2_door.log looks like this, in local time (the +0100 says UTC + 1 hour):
    2026-12-07T22:14:05+0100 | badge 0412 | server room | denied
A few lines are broken. Skip them.

The rule: at least `limit` failures IN A ROW, and then it worked. A success in between starts the count at 0 again.

Expected output of `py b2_door.py`:
    39 events, the first one at 2026-12-07 00:36:00 UTC
    limit 3
      0077: 7 failures, then it worked, after 24.8 minutes
      0301: 3 failures, then it worked, after 6.3 minutes
      0301: 4 failures, then it worked, after 18.5 minutes
      0412: 5 failures, then it worked, after 12.6 minutes
    limit 5
      0077: 7 failures, then it worked, after 24.8 minutes
      0412: 5 failures, then it worked, after 12.6 minutes
"""
import re
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).parent
PATTERN = re.compile(r"(?P<time>\S+) \| badge (?P<badge>\d+) \| (?P<door>[a-z ]+) \| (?P<result>open|denied)")
TIME_FORMAT = "%Y-%m-%dT%H:%M:%S%z"


def parse(line: str) -> dict | None:
    """{"time": a datetime in UTC, "badge": str, "door": str, "result": str}, or None for a line that doesn't fit PATTERN."""
    m = PATTERN.match(line)
    if m is None:
        return None
    when = datetime.strptime(m["time"], TIME_FORMAT).astimezone(timezone.utc)
    return {"time": when, "badge": m["badge"], "door": m["door"], "result": m["result"]}


def load(path: Path) -> list[dict]:
    """parse() every line of the file, and keep only what isn't None."""
    with open(path, encoding="utf-8") as f:
        events = [parse(line) for line in f]
    return [e for e in events if e is not None]


def persistent(events: list[dict], limit: int) -> list[tuple[str, int, float]]:
    """[(badge, failures in a row, minutes), ...] for each success after at least `limit` failures in a row for the same badge.

    minutes: from the FIRST of these failures to the success, rounded to 1 decimal. In the order of the successes.
    Count per badge, no matter at which door.
    """
    row, start, found = {}, {}, []
    for e in events:
        who = e["badge"]
        if e["result"] == "denied":
            if row.get(who, 0) == 0:
                start[who] = e["time"]
            row[who] = row.get(who, 0) + 1
        else:
            if row.get(who, 0) >= limit:
                found.append((who, row[who], round((e["time"] - start[who]).total_seconds() / 60, 1)))
            row[who] = 0
    return found


def main() -> None:
    events = load(HERE / "b2_door.log")
    print(len(events), "events, the first one at", f"{events[0]['time']:%Y-%m-%d %H:%M:%S} UTC")
    for limit in (3, 5):
        print("limit", limit)
        for badge, count, minutes in persistent(events, limit):
            print(f"  {badge}: {count} failures, then it worked, after {minutes} minutes")


if __name__ == "__main__":
    main()
