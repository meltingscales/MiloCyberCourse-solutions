"""9a: FREEBIE: reading a CSV and computing statistics with only the standard library.

Read every line of this, run it (python stats.py), and change things to see what happens.
A CSV ("comma-separated values") file is the simplest spreadsheet: one row per line,
columns separated by commas, first row = column names. Excel can open and save them.
"""
import csv
import statistics
from pathlib import Path

HERE = Path(__file__).parent


def load(path: Path) -> list[dict[str, float]]:
    with open(path, newline="") as f:
        # DictReader turns each row into a dict keyed by the header row, e.g. {"year": "2010", ...}
        # Everything comes in as TEXT, so convert the numbers yourself.
        return [
            {"year": int(r["year"]), "rainfall_mm": float(r["rainfall_mm"]), "yield_kg": float(r["yield_kg"])}
            for r in csv.DictReader(f)
        ]


def correlation(xs: list[float], ys: list[float]) -> float:
    """Pearson correlation: +1 = move together perfectly, 0 = unrelated, -1 = opposite."""
    mx, my = statistics.mean(xs), statistics.mean(ys)
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return cov / (sum((x - mx) ** 2 for x in xs) ** 0.5 * sum((y - my) ** 2 for y in ys) ** 0.5)


def main() -> None:
    rows = load(HERE / "apples.csv")
    rain = [r["rainfall_mm"] for r in rows]
    crop = [r["yield_kg"] for r in rows]
    best = max(rows, key=lambda r: r["yield_kg"])
    worst = min(rows, key=lambda r: r["yield_kg"])

    print(f"years of data:       {len(rows)} ({rows[0]['year']}-{rows[-1]['year']})")
    print(f"mean rainfall:       {statistics.mean(rain):.1f} mm")
    print(f"median rainfall:     {statistics.median(rain):.1f} mm")
    print(f"mean yield:          {statistics.mean(crop):.1f} kg")
    print(f"yield std deviation: {statistics.stdev(crop):.1f} kg")
    print(f"best year:           {best['year']} ({best['yield_kg']:.0f} kg)")
    print(f"worst year:          {worst['year']} ({worst['yield_kg']:.0f} kg)")
    print(f"rain/yield correlation: {correlation(rain, crop):.3f}")
    print(f"kg of apples per mm of rain (avg): {statistics.mean(c / r for c, r in zip(crop, rain)):.3f}")


if __name__ == "__main__":
    main()
