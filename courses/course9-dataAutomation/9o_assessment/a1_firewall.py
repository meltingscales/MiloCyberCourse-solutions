"""9o, part 1, version A: who knocks at the firewall?

a1_firewall.csv has one day of a firewall, with the columns time, source, port and action ("allowed" or "blocked").
An address that is blocked at MANY DIFFERENT ports is looking for an open door: that's a port scan.

Expected output of `py a1_firewall.py`:
    303 rows
      198.51.100.7    61
      203.0.113.61    44
      198.51.100.130  23
      203.0.113.8     23
      203.0.113.200   14
      192.0.2.44      9
      198.51.100.9    2
    scanners, limit 10: ['203.0.113.200', '203.0.113.61']
    scanners, limit 3:  ['198.51.100.130', '203.0.113.200', '203.0.113.61']
"""
import csv
from pathlib import Path

HERE = Path(__file__).parent


def load(path: Path) -> list[dict]:
    """A list with one dictionary per row: {"source": str, "port": int, "action": str}"""
    with open(path, newline="", encoding="utf-8") as f:
        return [{"source": r["source"], "port": int(r["port"]), "action": r["action"]} for r in csv.DictReader(f)]


def blocked_by_source(rows: list[dict]) -> list[tuple[str, int]]:
    """[(source, how many rows were blocked), ...]: the most first, and equal numbers sorted by the source. Only blocked rows count."""
    counts = {}
    for r in rows:
        if r["action"] == "blocked":
            counts[r["source"]] = counts.get(r["source"], 0) + 1
    return sorted(counts.items(), key=lambda p: (-p[1], p[0]))


def scanners(rows: list[dict], limit: int) -> list[str]:
    """The sources that were blocked at `limit` or more DIFFERENT ports, sorted."""
    ports = {}
    for r in rows:
        if r["action"] == "blocked":
            ports.setdefault(r["source"], set()).add(r["port"])
    return sorted(source for source, seen in ports.items() if len(seen) >= limit)


def main() -> None:
    rows = load(HERE / "a1_firewall.csv")
    print(len(rows), "rows")
    for source, count in blocked_by_source(rows):
        print(f"  {source:15} {count}")
    print("scanners, limit 10:", scanners(rows, 10))
    print("scanners, limit 3: ", scanners(rows, 3))


if __name__ == "__main__":
    main()
