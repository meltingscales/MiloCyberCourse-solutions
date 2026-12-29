"""9o, part 1, version B (for a retake): who uses the printers?

b1_printer.csv has one day of printing, with the columns time, person, printer, pages and state ("done" or "failed").
Somebody who uses MANY DIFFERENT printers on one day is probably looking for one that works.

Expected output of `py b1_printer.py`:
    52 rows
      Sam   188
      Mia   137
      Tom   122
      Ben   89
      Lea   68
      Pia   68
    wanderers, limit 5: ['Ben', 'Sam']
    wanderers, limit 2: ['Ben', 'Mia', 'Sam']
"""
import csv
from pathlib import Path

HERE = Path(__file__).parent


def load(path: Path) -> list[dict]:
    """A list with one dictionary per row: {"person": str, "printer": str, "pages": int, "state": str}"""
    with open(path, newline="", encoding="utf-8") as f:
        return [{"person": r["person"], "printer": r["printer"], "pages": int(r["pages"]), "state": r["state"]} for r in csv.DictReader(f)]


def pages_by_person(rows: list[dict]) -> list[tuple[str, int]]:
    """[(person, all their pages together), ...]: the most first, and equal numbers sorted by the name. Only rows with "done" count."""
    pages = {}
    for r in rows:
        if r["state"] == "done":
            pages[r["person"]] = pages.get(r["person"], 0) + r["pages"]
    return sorted(pages.items(), key=lambda p: (-p[1], p[0]))


def wanderers(rows: list[dict], limit: int) -> list[str]:
    """The people who used `limit` or more DIFFERENT printers, sorted. Here failed rows count too."""
    printers = {}
    for r in rows:
        printers.setdefault(r["person"], set()).add(r["printer"])
    return sorted(person for person, seen in printers.items() if len(seen) >= limit)


def main() -> None:
    rows = load(HERE / "b1_printer.csv")
    print(len(rows), "rows")
    for person, pages in pages_by_person(rows):
        print(f"  {person:5} {pages}")
    print("wanderers, limit 5:", wanderers(rows, 5))
    print("wanderers, limit 2:", wanderers(rows, 2))


if __name__ == "__main__":
    main()
