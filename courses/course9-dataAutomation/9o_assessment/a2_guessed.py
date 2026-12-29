"""9o, part 2, version A: which passwords were guessed?

A line of a2_logins.log looks like this, in local time (the +0100 says UTC + 1 hour):
    [07/Dec/2026 22:14:05 +0100] login user=mia ip=203.0.113.9 result=FAIL
A few lines are broken. Skip them.

The rule: at least `limit` failures IN A ROW, and then it worked. A success in between starts the count at 0 again.

Expected output of `py a2_guessed.py`:
    43 events, the first one at 2026-12-07 00:12:00 UTC
    limit 3
      sam: 6 failures, then it worked, after 12.7 minutes
      mia: 5 failures, then it worked, after 415.4 minutes
      pia: 4 failures, then it worked, after 6.5 minutes
      tom: 5 failures, then it worked, after 30.6 minutes
    limit 5
      sam: 6 failures, then it worked, after 12.7 minutes
      mia: 5 failures, then it worked, after 415.4 minutes
      tom: 5 failures, then it worked, after 30.6 minutes
"""
import re
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).parent
PATTERN = re.compile(r"\[(?P<time>[^\]]+)\] login user=(?P<user>\w+) ip=(?P<ip>\S+) result=(?P<result>ok|FAIL)")
TIME_FORMAT = "%d/%b/%Y %H:%M:%S %z"


def parse(line: str) -> dict | None:
    """{"time": a datetime in UTC, "user": str, "ip": str, "result": str}, or None for a line that doesn't fit PATTERN."""
    m = PATTERN.match(line)
    if m is None:
        return None
    when = datetime.strptime(m["time"], TIME_FORMAT).astimezone(timezone.utc)
    return {"time": when, "user": m["user"], "ip": m["ip"], "result": m["result"]}


def load(path: Path) -> list[dict]:
    """parse() every line of the file, and keep only what isn't None."""
    with open(path, encoding="utf-8") as f:
        events = [parse(line) for line in f]
    return [e for e in events if e is not None]


def guessed(events: list[dict], limit: int) -> list[tuple[str, int, float]]:
    """[(user, failures in a row, minutes), ...] for each success after at least `limit` failures in a row for the same user.

    minutes: from the FIRST of these failures to the success, rounded to 1 decimal. In the order of the successes.
    Count per user, no matter from which address.
    """
    row, start, found = {}, {}, []
    for e in events:
        who = e["user"]
        if e["result"] == "FAIL":
            if row.get(who, 0) == 0:
                start[who] = e["time"]
            row[who] = row.get(who, 0) + 1
        else:
            if row.get(who, 0) >= limit:
                found.append((who, row[who], round((e["time"] - start[who]).total_seconds() / 60, 1)))
            row[who] = 0
    return found


def main() -> None:
    events = load(HERE / "a2_logins.log")
    print(len(events), "events, the first one at", f"{events[0]['time']:%Y-%m-%d %H:%M:%S} UTC")
    for limit in (3, 5):
        print("limit", limit)
        for user, count, minutes in guessed(events, limit):
            print(f"  {user}: {count} failures, then it worked, after {minutes} minutes")


if __name__ == "__main__":
    main()
