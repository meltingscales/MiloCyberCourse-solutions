"""9f: catch an expense fraudster with Benford's law.

In lots of real-world numbers (prices, populations, river lengths, expense reports...), the FIRST digit
is 1 about 30% of the time, 2 about 18%, and 9 only about 5%. That's Benford's law:

    P(first digit = d) = log10(1 + 1/d)

Why? Amounts that grow by percentages spend longer in the 1xxx range than the 9xxx range (going from 100 to
200 is +100%; from 900 to 1000 is only +11%). Great 10-minute video: https://www.youtube.com/watch?v=XXjlR2OK1kM
(Numberphile) and https://en.wikipedia.org/wiki/Benford%27s_law

People who MAKE UP numbers don't follow it: they pick "random-looking" amounts spread evenly, avoid 1s,
and stay just under limits. Forensic accountants and tax auditors really use this as a first filter.

`expenses.csv` has a year of expense claims from 9 employees. One of them is inventing theirs. Who?

Expected output of `python benford.py`:
    digit  benford   Avery   Casey    Drew  Jordan  Morgan   Quinn   Riley     Sam  Taylor
      1     30.1%   35.6%   38.3%   32.6%   32.6%   35.1%   34.8%   29.5%   34.1%    0.0%
      2     17.6%   16.7%   17.0%   19.1%   15.1%   13.0%   18.5%   17.0%   22.4%    0.0%
      3     12.5%   10.0%    3.2%    9.0%    5.8%    7.8%   10.9%   10.2%    9.4%   23.7%
      4      9.7%    3.3%    4.3%    4.5%    8.1%    9.1%   10.9%    3.4%    3.5%   23.7%
      5      7.9%    5.6%   11.7%    3.4%   10.5%   10.4%    7.6%    8.0%   10.6%    3.9%
      6      6.7%    7.8%    6.4%    7.9%    8.1%   11.7%    6.5%   15.9%    5.9%   10.5%
      7      5.8%    6.7%    8.5%    9.0%    8.1%    5.2%    1.1%    3.4%    3.5%   13.2%
      8      5.1%    7.8%    4.3%    6.7%    7.0%    3.9%    7.6%    8.0%    3.5%   10.5%
      9      4.6%    6.7%    6.4%    7.9%    4.7%    3.9%    2.2%    4.5%    7.1%   14.5%
    SUSPECT: Taylor Brandt (MAD 0.115)
"""
import csv
import math
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent


def first_digit(amount: str) -> int:
    """The first non-zero digit of an amount string: "521.46" -> 5, "0.07" -> 7, "12" -> 1."""
    for c in str(amount):
        if c in "123456789":
            return int(c)
    raise ValueError(f"no non-zero digit in {amount!r}")


def benford() -> dict[int, float]:
    """{d: log10(1 + 1/d)} for d = 1..9. (These add up to 1.)"""
    return {d: math.log10(1 + 1 / d) for d in range(1, 10)}


def distribution(amounts: list[str]) -> dict[int, float]:
    """{d: fraction of amounts whose first digit is d} for EVERY d = 1..9 (0.0 if none)."""
    digits = [first_digit(a) for a in amounts]
    return {d: digits.count(d) / len(digits) for d in range(1, 10)}


def mad(amounts: list[str]) -> float:
    """Mean absolute deviation from Benford: the average over d = 1..9 of |observed[d] - benford()[d]|.

    0 means a perfect match. Honest data with ~100 numbers usually scores below 0.04.
    """
    observed, expected = distribution(amounts), benford()
    return sum(abs(observed[d] - expected[d]) for d in range(1, 10)) / 9


def amounts_by_employee(path: Path) -> dict[str, list[str]]:
    """{employee: [amount strings, in file order]}"""
    by_employee = defaultdict(list)
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            by_employee[row["employee"]].append(row["amount"])
    return dict(by_employee)


def suspects(by_employee: dict[str, list[str]], threshold: float = 0.06) -> list[tuple[str, float]]:
    """[(employee, mad), ...] for everyone whose MAD is ABOVE the threshold, highest MAD first."""
    scores = [(name, mad(amounts)) for name, amounts in by_employee.items()]
    return sorted([s for s in scores if s[1] > threshold], key=lambda s: -s[1])


def main() -> None:
    by_employee = amounts_by_employee(HERE / "expenses.csv")
    expected = benford()
    print("digit  benford  " + "  ".join(name.split()[0][:6].rjust(6) for name in sorted(by_employee)))
    dists = {name: distribution(by_employee[name]) for name in sorted(by_employee)}
    for d in range(1, 10):
        print(f"  {d}    {expected[d]:6.1%}  " + "  ".join(f"{dists[name][d]:6.1%}" for name in dists))
    for name, score in suspects(by_employee):
        print(f"SUSPECT: {name} (MAD {score:.3f})")


if __name__ == "__main__":
    main()
