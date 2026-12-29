"""9d: SSH brute-force detector. Read a Linux server's auth.log and write an incident report.

Every login attempt over SSH (course6-git, 6k!) is logged by sshd, usually to /var/log/auth.log:

    Dec 16 03:02:33 web01 sshd[2696]: Failed password for deploy from 198.51.100.42 port 31625 ssh2
    Dec 16 03:02:36 web01 sshd[2699]: Accepted password for deploy from 198.51.100.42 port 60492 ssh2
    Dec 16 01:12:05 web01 sshd[1234]: Failed password for invalid user oracle from 203.0.113.5 port 40012 ssh2

Any server on the internet gets thousands of these a day from bots guessing passwords. Usually they fail.
Somewhere in this log, one attacker got IN. Find who, which account, when, and how many tries it took.

Expected output of `python ssh_detector.py`:
    173 login events
    most failures by IP:
      198.51.100.42   57
      203.0.113.17    27
      203.0.113.201   21
      203.0.113.140   20
      203.0.113.5     19
    most targeted users:
      deploy          52
      root            21
      admin           18
      postgres        13
      git             11
    !!! COMPROMISED: deploy@web01 from 198.51.100.42 at Dec 16 03:02:36
        57 failures over 2.5 minutes, users tried: admin, deploy, root
        next steps: lock the account, kill its sessions, check what it ran, rotate passwords
"""
import re
from collections import Counter
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent
YEAR = 2026  # syslog lines don't include the year!

FAILED = re.compile(r"Failed password for (?:invalid user )?(?P<user>\S+) from (?P<ip>\S+)")
ACCEPTED = re.compile(r"Accepted \S+ for (?P<user>\S+) from (?P<ip>\S+)")


def parse_auth_line(line: str) -> dict | None:
    """Return {"time": datetime, "event": "failed" or "accepted", "user": str, "ip": str}, or None.

    Only lines matching FAILED or ACCEPTED (use .search(), the match is in the middle of the line) become events;
    everything else (cron, "Connection closed", "Invalid user ..." notices) returns None.
    The time is the first 15 characters: datetime.strptime(f"{YEAR} {line[:15]}", "%Y %b %d %H:%M:%S")
    """
    for event, pattern in (("failed", FAILED), ("accepted", ACCEPTED)):
        m = pattern.search(line)
        if m:
            when = datetime.strptime(f"{YEAR} {line[:15]}", "%Y %b %d %H:%M:%S")
            return {"time": when, "event": event, "user": m["user"], "ip": m["ip"]}
    return None


def load_events(path: Path) -> list[dict]:
    """parse_auth_line() every line, keep the events (not None), in file order."""
    with open(path, encoding="utf-8") as f:
        return [e for e in map(parse_auth_line, f) if e is not None]


def failures_by(events: list[dict], field: str) -> list[tuple[str, int]]:
    """Count FAILED events by "ip" or "user": [(value, count), ...], most first, ties alphabetical."""
    counts = Counter(e[field] for e in events if e["event"] == "failed")
    return sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))


def compromised(events: list[dict], min_failures: int = 10) -> list[tuple[str, str, datetime]]:
    """Successful logins that look like a brute force paid off: [(ip, user, time), ...] in time order.

    An "accepted" event counts if its IP had at least `min_failures` failed events BEFORE it (any user).
    Walk the events in order, keeping a running Counter of failures per IP.
    Your admin mistyping their password twice and then logging in is fine. 50 failures and then success is not.
    """
    failures = Counter()
    hits = []
    for e in events:
        if e["event"] == "failed":
            failures[e["ip"]] += 1
        elif failures[e["ip"]] >= min_failures:
            hits.append((e["ip"], e["user"], e["time"]))
    return hits


def incident_report(events: list[dict], ip: str) -> dict:
    """Everything about one IP, for the report:

    {"ip": ip,
     "first_seen": datetime of its first event, "last_seen": datetime of its last event,
     "failures": number of failed events,
     "users_tried": sorted list of the distinct users it FAILED as,
     "breached": [(user, time), ...] of its accepted events, in order}
    """
    mine = [e for e in events if e["ip"] == ip]
    failed = [e for e in mine if e["event"] == "failed"]
    return {
        "ip": ip,
        "first_seen": mine[0]["time"],
        "last_seen": mine[-1]["time"],
        "failures": len(failed),
        "users_tried": sorted({e["user"] for e in failed}),
        "breached": [(e["user"], e["time"]) for e in mine if e["event"] == "accepted"],
    }


def main() -> None:
    events = load_events(HERE / "auth.log")
    print(f"{len(events)} login events")
    print("most failures by IP:")
    for ip, count in failures_by(events, "ip")[:5]:
        print(f"  {ip:15} {count}")
    print("most targeted users:")
    for user, count in failures_by(events, "user")[:5]:
        print(f"  {user:15} {count}")
    for ip, user, when in compromised(events):
        r = incident_report(events, ip)
        minutes = (r["last_seen"] - r["first_seen"]).total_seconds() / 60
        print(f"!!! COMPROMISED: {user}@web01 from {ip} at {when:%b %d %H:%M:%S}")
        print(f"    {r['failures']} failures over {minutes:.1f} minutes, users tried: {', '.join(r['users_tried'])}")
        print("    next steps: lock the account, kill its sessions, check what it ran, rotate passwords")


if __name__ == "__main__":
    main()
