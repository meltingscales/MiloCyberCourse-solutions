"""9b: read student grades over time, average them per student, and rank the students.

Standard library only (no pandas yet). Look back at 9a_apples/stats.py for how csv.DictReader works.
Note: Eve missed hw3, so she has fewer grades. An average is over the grades a student HAS.

Expected output of `python grades.py`:
    1. Carol 93.00
    2. Eve 89.25
    3. Alice 88.80
    4. Bob 80.20
    5. Dan 75.40
"""
import csv
from pathlib import Path

HERE = Path(__file__).parent


def load_grades(path: Path) -> list[dict]:
    """Return a list of dicts: {"student": str, "date": str, "assignment": str, "grade": float}"""
    with open(path, newline="") as f:
        return [
            {"student": r["student"], "date": r["date"], "assignment": r["assignment"], "grade": float(r["grade"])}
            for r in csv.DictReader(f)
        ]


def average_by_student(rows: list[dict]) -> dict[str, float]:
    """Return {student_name: average_grade}, each average rounded to 2 decimals with round(x, 2)."""
    by_student = {}
    for row in rows:
        by_student.setdefault(row["student"], []).append(row["grade"])
    return {name: round(sum(g) / len(g), 2) for name, g in by_student.items()}


def rank_students(averages: dict[str, float]) -> list[tuple[str, float]]:
    """Return [(name, average), ...] sorted by average, highest first.
    Ties: alphabetical by name. Hint: sorted(..., key=lambda pair: (-pair[1], pair[0]))
    """
    return sorted(averages.items(), key=lambda pair: (-pair[1], pair[0]))


def main() -> None:
    ranking = rank_students(average_by_student(load_grades(HERE / "grades.csv")))
    for place, (name, avg) in enumerate(ranking, start=1):
        print(f"{place}. {name} {avg:.2f}")


if __name__ == "__main__":
    main()
