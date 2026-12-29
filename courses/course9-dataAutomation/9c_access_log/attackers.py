"""9c: "Who's attacking my server?" Analyze a web server access log.

`access.log` is one day of traffic to a small website, in the Apache/nginx "combined" format
that almost every web server writes:

    192.0.2.62 - - [16/Dec/2026:00:01:34 +0000] "GET /blog/lc3-is-fun HTTP/1.1" 200 27059 "-" "Mozilla/5.0 ..."
    ^ client IP      ^ time                       ^ method + path            ^status ^bytes   ^ user agent

Hidden in the normal traffic are some attackers. Your job: find them with Python.
Blue teams (defenders) do exactly this all day, usually with tools built on top of code like yours.

Status codes you'll see: 200 OK, 304 not modified, 401 wrong password, 404 not found, 500 server error.
A few lines in the file are broken (cut off, or garbage bytes). Real logs have those: skip them, don't crash.

Expected output of `python attackers.py`:
    3030 requests
    top IPs:
      198.51.100.23   240
      192.0.2.41      171
      192.0.2.28      158
      192.0.2.25      155
      192.0.2.186     153
    top paths:
      /wp-login.php   280
      /products       232
      /               222
    busiest minute: 2026-12-16 03:15 (68 requests)
    scanners: 203.0.113.66
    brute forcers: 198.51.100.23
"""
import re
from collections import Counter
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent

# A regular expression ("regex") that matches one log line. Each (?P<name>...) captures a piece by name.
# You don't need to write regexes yet: use this one. Try it in the REPL:
#     m = LOG_PATTERN.match(line); m["ip"], m["status"]
# Learn more: https://regex101.com (paste the pattern + a line, pick "Python") and https://docs.python.org/3/howto/regex.html
LOG_PATTERN = re.compile(
    r'(?P<ip>\S+) \S+ \S+ \[(?P<time>[^\]]+)\] "(?P<method>[A-Z]+) (?P<path>\S+) [^"]*" '
    r'(?P<status>\d{3}) (?P<size>\d+) "[^"]*" "(?P<agent>[^"]*)"'
)
TIME_FORMAT = "%d/%b/%Y:%H:%M:%S %z"  # for datetime.strptime


def parse_line(line: str) -> dict | None:
    """Turn one log line into a dict, or return None if the line doesn't match LOG_PATTERN.

    {"ip": str, "time": datetime, "method": str, "path": str, "status": int, "size": int, "agent": str}
    Hint: datetime.strptime(m["time"], TIME_FORMAT). Note that status and size must be ints, not strings.
    """
    m = LOG_PATTERN.match(line)
    if m is None:
        return None
    return {
        "ip": m["ip"],
        "time": datetime.strptime(m["time"], TIME_FORMAT),
        "method": m["method"],
        "path": m["path"],
        "status": int(m["status"]),
        "size": int(m["size"]),
        "agent": m["agent"],
    }


def load_log(path: Path) -> list[dict]:
    """parse_line() every line of the file; keep only the lines that parsed (not None)."""
    with open(path, encoding="utf-8", errors="replace") as f:
        return [e for e in map(parse_line, f) if e is not None]


def top(entries: list[dict], field: str, n: int = 5) -> list[tuple[str | int, int]]:
    """The n most common values of entries[...][field], as [(value, count), ...].

    Most common first; ties broken alphabetically by value. top(entries, "ip") = the busiest visitors.
    Hint: collections.Counter, then sorted(..., key=lambda pair: (-pair[1], pair[0]))[:n]
    """
    counts = Counter(e[field] for e in entries)
    return sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[:n]


def scanners(entries: list[dict], min_404s: int = 50) -> list[str]:
    """IPs that got at least `min_404s` "404 not found" responses, sorted.

    A normal visitor hits a broken link now and then. Hundreds of 404s means someone is guessing URLs
    like /.env or /.git/config, hoping to find secrets: a vulnerability scanner.
    """
    counts = Counter(e["ip"] for e in entries if e["status"] == 404)
    return sorted(ip for ip, count in counts.items() if count >= min_404s)


def per_minute(entries: list[dict]) -> Counter[str]:
    """How many requests arrived in each minute: Counter({"2026-12-16 03:14": 61, ...}).

    The key is entry["time"].strftime("%Y-%m-%d %H:%M").
    """
    return Counter(e["time"].strftime("%Y-%m-%d %H:%M") for e in entries)


def brute_forcers(entries: list[dict], limit: int = 20) -> list[str]:
    """IPs that made at least `limit` FAILED logins (POST to /wp-login.php with status 401) within one minute. Sorted.

    Count failures per (ip, minute) using the same minute key as per_minute().
    Someone who mistypes their password 3 times is a human; 60 tries in a minute is a script.
    (A slow attacker who stays under the limit every minute won't be caught. Real detectors use sliding windows too.)
    """
    counts = Counter(
        (e["ip"], e["time"].strftime("%Y-%m-%d %H:%M"))
        for e in entries
        if e["method"] == "POST" and e["path"] == "/wp-login.php" and e["status"] == 401
    )
    return sorted({ip for (ip, _), count in counts.items() if count >= limit})


def main() -> None:
    entries = load_log(HERE / "access.log")
    print(f"{len(entries)} requests")
    print("top IPs:")
    for ip, count in top(entries, "ip"):
        print(f"  {ip:15} {count}")
    print("top paths:")
    for path, count in top(entries, "path", 3):
        print(f"  {path:15} {count}")
    minute, count = per_minute(entries).most_common(1)[0]
    print(f"busiest minute: {minute} ({count} requests)")
    print("scanners:", ", ".join(scanners(entries)) or "none")
    print("brute forcers:", ", ".join(brute_forcers(entries)) or "none")


if __name__ == "__main__":
    main()
