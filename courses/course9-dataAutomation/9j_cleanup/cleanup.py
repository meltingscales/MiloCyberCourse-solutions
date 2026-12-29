"""9j: messy data cleanup. Real data is a mess; cleaning it is ~80% of a data job.

`signups_messy.csv` is a sign-up form export where people typed whatever they wanted:
  "  kai chen  " / "KAI CHEN" / "kai   chen"         -> "Kai Chen"
  " Kai.Chen62@Example.com"                          -> "kai.chen62@example.com"
  "April 16, 2026" / "04/16/2026" / "16 Apr 2026"    -> "2026-04-16"   (one format: ISO 8601, sorts correctly!)
  "37.0" / " 37 " / "N/A" / "-5" / "200"             -> 37 / 37 / None / None / None
  "U.S." / "united states of america" / "us"         -> "US"
and some people signed up twice.

Write small functions that each clean ONE thing, test them in the REPL, then combine them.
Every cleaner returns None when the value is missing or impossible: never guess.

Expected output of `python cleanup.py` (it also writes signups_clean.csv):
    180 rows in, 153 rows out (27 duplicates or unusable)
      signup_date  missing in 6 rows
      age          missing in 18 rows
      country      missing in 11 rows
      by country: US 69, GB 30, CA 28, DE 15, ? 11
"""
import csv
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent

# try these with datetime.strptime(text, fmt), in this order; the first that works wins
DATE_FORMATS = ["%Y-%m-%d", "%m/%d/%Y", "%d %b %Y", "%B %d, %Y", "%Y/%m/%d"]

# keys are "normalized": lowercase, with every character that isn't a letter removed ("U.S.A." -> "usa")
COUNTRIES = {"us": "US", "usa": "US", "unitedstates": "US", "unitedstatesofamerica": "US",
             "ca": "CA", "canada": "CA",
             "uk": "GB", "gb": "GB", "unitedkingdom": "GB", "greatbritain": "GB",
             "de": "DE", "germany": "DE", "deutschland": "DE"}


def clean_name(text: str) -> str | None:
    """Strip, collapse runs of spaces to one, Title Case each word ("mary ann o'neil" -> "Mary Ann O'neil").
    None if nothing is left. Hint: " ".join(text.split()) collapses whitespace; str.capitalize() each word."""
    words = text.split()
    return " ".join(w.capitalize() for w in words) or None


def clean_email(text: str) -> str | None:
    """Strip and lowercase. None if the result doesn't have exactly one "@" with text on both sides."""
    email = text.strip().lower()
    user, at, domain = email.partition("@")
    if not user or not domain or "@" in domain:
        return None
    return email


def clean_date(text: str) -> str | None:
    """Parse with the first matching DATE_FORMATS entry (after stripping) -> "YYYY-MM-DD". None if none match.
    Hint: try: ... except ValueError: continue"""
    text = text.strip()
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(text, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return None


def clean_age(text: str) -> int | None:
    """A whole number of years between 0 and 120 inclusive. "37", " 37 ", "37.0" -> 37.
    None for blanks, words, negatives, > 120, and non-whole numbers like "37.5"."""
    try:
        age = float(text.strip())
    except ValueError:
        return None
    if age != int(age) or not 0 <= age <= 120:
        return None
    return int(age)


def clean_country(text: str) -> str | None:
    """Normalize (see COUNTRIES) and look it up. None if not found."""
    key = "".join(c for c in text.lower() if c.isalpha())
    return COUNTRIES.get(key)


def clean_rows(rows: list[dict[str, str]]) -> list[dict]:
    """Clean every row (a dict with the CSV's columns) into
    {"name", "email", "signup_date", "age", "country"} using the cleaners above.

    Drop rows whose cleaned email is None. Drop duplicates: if a cleaned email was already seen, skip the row
    (keep the FIRST one). Keep the original order otherwise.
    """
    out, seen = [], set()
    for row in rows:
        email = clean_email(row["email"])
        if email is None or email in seen:
            continue
        seen.add(email)
        out.append({"name": clean_name(row["name"]), "email": email, "signup_date": clean_date(row["signup_date"]),
                    "age": clean_age(row["age"]), "country": clean_country(row["country"])})
    return out


def main() -> None:
    with open(HERE / "signups_messy.csv", newline="", encoding="utf-8") as f:
        raw = list(csv.DictReader(f))
    clean = clean_rows(raw)
    with open(HERE / "signups_clean.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["name", "email", "signup_date", "age", "country"])
        w.writeheader()
        w.writerows(clean)
    print(f"{len(raw)} rows in, {len(clean)} rows out ({len(raw) - len(clean)} duplicates or unusable)")
    for column in ("signup_date", "age", "country"):
        missing = sum(1 for r in clean if r[column] is None)
        print(f"  {column:12} missing in {missing} rows")
    countries = {}
    for r in clean:
        countries[r["country"] or "?"] = countries.get(r["country"] or "?", 0) + 1
    print("  by country:", ", ".join(f"{c} {n}" for c, n in sorted(countries.items(), key=lambda p: (-p[1], p[0]))))


if __name__ == "__main__":
    main()
