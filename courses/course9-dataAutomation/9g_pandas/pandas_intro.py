"""9g: pandas, the spreadsheet library. Same answers as 9b, in a fraction of the code.

pandas gives you a DataFrame: a table with named columns, like a sheet in Excel.
It's what data scientists, analysts and a lot of security tools use. Setup: `pip install pandas`
(the bootstrap scripts already did it). 10-minute intro: https://pandas.pydata.org/docs/user_guide/10min.html

The pandas you need here:
    df = pd.read_csv(path)                  # load a CSV into a DataFrame
    df["grade"]                             # one column (a Series)
    df["a"] + df["b"]                       # math on whole columns at once: no loops!
    df[df["type"] == "Fire"]                # rows where a condition is True
    df.groupby("student")["grade"].mean()   # one average per student
    df.sort_values(["total", "name"], ascending=[False, True])
    df.loc[row_label, "name"], series.idxmax(), series.round(2), series.to_dict(), df.head(n)

Rule for this item: use pandas, no `for` loops over rows. The grader checks your answers, not your loops,
but the point is to learn to think in whole columns.

Part 2 is critters.csv: stats from a made-up monster-collecting game (name, type, generation, hp, attack, defense, speed).

Expected output of `python pandas_intro.py`:
    9b, the pandas way:
      1. Carol 93.00
      2. Eve 89.25
      3. Alice 88.80
      4. Bob 80.20
      5. Dan 75.40
    120 critters, 8 types
    strongest type on average: Ghost
    fastest: Zeeshapi, Noxlumpi, Zeebel
    best of generation 1: Tornoxmi
    best of generation 2: Vozeezee
    best of generation 3: Raknox
    best of generation 4: Pixrak
"""
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
GRADES = HERE.parent / "9b_grades" / "grades.csv"
CRITTERS = HERE / "critters.csv"


# ---------------- Part 1: 9b again ----------------
def rank_students(path: Path) -> list[tuple[str, float]]:
    """Same result as 9b's rank_students(average_by_student(load_grades(path))): [(name, average), ...].

    Average per student rounded to 2 decimals, highest first, ties alphabetical.
    Hint: groupby -> mean -> round(2) -> reset_index() -> sort_values(...) -> then build the list of tuples
    with list(zip(df["student"], df["grade"])).
    """
    df = pd.read_csv(path)
    averages = df.groupby("student")["grade"].mean().round(2).reset_index()
    averages = averages.sort_values(["grade", "student"], ascending=[False, True])
    return list(zip(averages["student"], averages["grade"]))


# ---------------- Part 2: critters ----------------
def load_critters(path: Path) -> pd.DataFrame:
    """Read the CSV and add a "total" column = hp + attack + defense + speed. Return the DataFrame."""
    df = pd.read_csv(path)
    df["total"] = df["hp"] + df["attack"] + df["defense"] + df["speed"]
    return df


def type_counts(df: pd.DataFrame) -> dict[str, int]:
    """{type: how many critters have it}. Hint: df["type"].value_counts().to_dict()"""
    return df["type"].value_counts().to_dict()


def strongest_type(df: pd.DataFrame) -> str:
    """The type with the highest AVERAGE total."""
    return df.groupby("type")["total"].mean().idxmax()


def fastest(df: pd.DataFrame, n: int = 3) -> list[str]:
    """Names of the n fastest critters, fastest first; ties alphabetical by name."""
    return list(df.sort_values(["speed", "name"], ascending=[False, True])["name"].head(n))


def best_per_generation(df: pd.DataFrame) -> dict[int, str]:
    """{generation (int): name of the critter with the highest total in it}; ties: alphabetically first name.

    Hint: sort by total (desc) and name (asc), then .groupby("generation").first()
    """
    best = df.sort_values(["total", "name"], ascending=[False, True]).groupby("generation").first()
    return {int(gen): name for gen, name in best["name"].items()}


def main() -> None:
    print("9b, the pandas way:")
    for place, (name, avg) in enumerate(rank_students(GRADES), start=1):
        print(f"  {place}. {name} {avg:.2f}")
    df = load_critters(CRITTERS)
    print(f"{len(df)} critters, {len(type_counts(df))} types")
    print("strongest type on average:", strongest_type(df))
    print("fastest:", ", ".join(fastest(df)))
    for gen, name in sorted(best_per_generation(df).items()):
        print(f"best of generation {gen}: {name}")


if __name__ == "__main__":
    main()
