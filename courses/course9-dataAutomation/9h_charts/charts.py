"""9h: charts with matplotlib. Turn 9b's grades and 9c's attack log into pictures.

A good chart answers one question at a glance. Here:
  * grades.png: "how did each student's grades change over the term?"  -> a LINE chart (change over time)
  * attacks.png: "when do the password attacks happen?"               -> a BAR chart (an amount per hour)

Setup: `pip install matplotlib` (the bootstrap scripts already did it).
Gallery to steal from: https://matplotlib.org/stable/gallery/index.html
Quick start: https://matplotlib.org/stable/users/explain/quick_start.html

The pattern for every chart:
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(xs, ys, label="Alice")      # or ax.bar(xs, heights)
    ax.set_title("..."); ax.set_xlabel("..."); ax.set_ylabel("...")
    ax.legend()                         # needed when there are 2+ lines, so colors aren't the only clue
    fig.savefig(out_path, dpi=120, bbox_inches="tight")
    return fig

The grader opens your figure and checks the DATA in it (which lines, which bar heights) plus that the
title, axis labels and legend exist. Style is up to you: make it look good, then open the PNGs and look!

Expected output of `python charts.py` (it also writes grades.png and attacks.png next to this file):
    wrote grades.png: 5 students, 24 grades
    wrote attacks.png: 279 failed logins, peak hour 03:00 (240)
"""
import csv
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # draw into files, no window (the grader has no screen)
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).parent
GRADES = HERE.parent / "9b_grades" / "grades.csv"
ACCESS_LOG = HERE.parent / "9c_access_log" / "access.log"

# Colors that stay distinguishable for colorblind readers. Use them in this order: line 1 gets COLORS[0], ...
COLORS = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17"]

# matches a FAILED login line in the access log and captures its hour, e.g. ...[16/Dec/2026:03:14:07 +0000] "POST /wp-login.php ..." 401
FAILED_LOGIN = re.compile(r':(?P<hour>\d\d):\d\d:\d\d [^\]]*\] "POST /wp-login\.php [^"]*" 401 ')


def grades_over_time(path: Path) -> dict[str, list[tuple[str, float]]]:
    """{student: [(date, grade), ...]} with date a "YYYY-MM-DD" string, grade a float, each list sorted by date."""
    series = {}
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            series.setdefault(row["student"], []).append((row["date"], float(row["grade"])))
    return {name: sorted(points) for name, points in series.items()}


def failed_logins_per_hour(path: Path) -> list[int]:
    """A list of 24 ints: element h = how many lines in the log match FAILED_LOGIN with hour h."""
    counts = [0] * 24
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            m = FAILED_LOGIN.search(line)
            if m:
                counts[int(m["hour"])] += 1
    return counts


def plot_grades(series: dict[str, list[tuple[str, float]]], out_path: Path) -> plt.Figure:
    """One line per student (students in alphabetical order, line i in COLORS[i]), x = dates, y = grades,
    each line labeled with the student's name. Title, axis labels and a legend. Save to out_path; return the figure.

    Tips: ax.plot(dates, grades, label=name, color=..., linewidth=2, marker="o");
    ax.grid(alpha=0.3) gives a light grid; fig.autofmt_xdate() tilts the dates so they don't overlap.
    """
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for i, name in enumerate(sorted(series)):
        dates = [d for d, _ in series[name]]
        grades = [g for _, g in series[name]]
        ax.plot(dates, grades, label=name, color=COLORS[i % len(COLORS)], linewidth=2, marker="o", markersize=6)
    ax.set_title("Grades over time")
    ax.set_xlabel("date")
    ax.set_ylabel("grade")
    ax.grid(alpha=0.3)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(1.01, 1))
    fig.autofmt_xdate()
    fig.savefig(out_path, dpi=120, bbox_inches="tight")
    return fig


def plot_attacks(counts: list[int], out_path: Path) -> plt.Figure:
    """A bar chart: x = hours 0..23, bar height = counts[hour]. Title and axis labels (no legend: one series).
    Save to out_path; return the figure. Tip: ax.set_xticks(range(0, 24, 3)) keeps the hour labels readable.
    """
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.bar(range(24), counts, color=COLORS[0], width=0.8)
    ax.set_title("Failed logins per hour")
    ax.set_xlabel("hour of day (UTC)")
    ax.set_ylabel("failed logins")
    ax.set_xticks(range(0, 24, 3))
    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(out_path, dpi=120, bbox_inches="tight")
    return fig


def main() -> None:
    series = grades_over_time(GRADES)
    plot_grades(series, HERE / "grades.png")
    print(f"wrote grades.png: {len(series)} students, {sum(map(len, series.values()))} grades")
    counts = failed_logins_per_hour(ACCESS_LOG)
    plot_attacks(counts, HERE / "attacks.png")
    peak = counts.index(max(counts))
    print(f"wrote attacks.png: {sum(counts)} failed logins, peak hour {peak:02d}:00 ({counts[peak]})")


if __name__ == "__main__":
    main()
