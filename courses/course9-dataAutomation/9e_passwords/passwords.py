"""9e: what a password breach teaches you. Analyze a (synthetic) leaked password dump.

When a website gets breached, its users' passwords often leak, sometimes in plain text. Attackers then try
those passwords everywhere else ("credential stuffing"), and study them to build better guessing lists.
Defenders study them to set better password rules. You're the defender.

`breach.csv` (username, email, password) is MADE UP: no real people. But the passwords in it follow the same
patterns real breaches show, year after year.

Then you'll run a dictionary attack: try a short list of common words plus a few simple tweaks
("dragon" -> "Dragon", "dragon1", "dragon123", "dragon!"...) and see how many accounts fall.
That's why "use a password manager and long random passwords" is the #1 piece of security advice.

Expected output of `python passwords.py`:
    1500 accounts leaked
    most common passwords:
      iloveyou     34
      password     33
      123456       29
      qwerty       29
      12345678     28
    shorter than 8 characters: 28.3%
    contain the username: 11.7%
    strong (12+ chars, 3 kinds): 15.2%
    average entropy: 50.6 bits
    cracked by a 25-word dictionary attack: 591 (39.4%)
"""
import csv
import math
import string
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent

# a tiny attacker wordlist. Real ones (like "rockyou.txt") have millions of entries.
WORDLIST = ["123456", "password", "qwerty", "111111", "iloveyou", "dragon", "monkey", "letmein", "football",
            "baseball", "sunshine", "princess", "admin", "welcome", "shadow", "master", "superman", "soccer",
            "pokemon", "minecraft", "batman", "pizza", "summer", "winter", "abc123"]


def load_breach(path: Path) -> list[dict[str, str]]:
    """The CSV rows as a list of dicts (csv.DictReader), in file order."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def most_common(rows: list[dict[str, str]], n: int = 5) -> list[tuple[str, int]]:
    """The n most common passwords: [(password, count), ...], most first, ties alphabetical."""
    counts = Counter(r["password"] for r in rows)
    return sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[:n]


def length_counts(rows: list[dict[str, str]]) -> dict[int, int]:
    """{password length: how many passwords have that length}"""
    return dict(Counter(len(r["password"]) for r in rows))


def reuses_username(row: dict[str, str]) -> bool:
    """True if the password contains the letters of the username.

    "Letters of the username": lowercase it and keep only a-z ("Jamie_42" -> "jamie").
    Compare against the password lowercased. If the username has no letters, return False.
    """
    name = "".join(c for c in row["username"].lower() if c in string.ascii_lowercase)
    return bool(name) and name in row["password"].lower()


def is_strong(password: str) -> bool:
    """At least 12 characters, AND at least 3 of these 4 kinds: lowercase, uppercase, digit, other (symbol).

    Hint: any(c.islower() for c in password) is True if there's at least one lowercase letter.
    """
    kinds = [
        any(c.islower() for c in password),
        any(c.isupper() for c in password),
        any(c.isdigit() for c in password),
        any(not c.isalnum() for c in password),
    ]
    return len(password) >= 12 and sum(kinds) >= 3


def entropy_bits(password: str) -> float:
    """Rough strength in bits: len(password) * log2(pool), rounded to 1 decimal.

    pool = 26 if it has a lowercase letter, + 26 if uppercase, + 10 if a digit, + 32 if anything else.
    Each bit doubles the guesses an attacker needs. ~40 bits: seconds to crack offline; 80+: centuries.
    (This OVERestimates "dragon123": attackers don't guess randomly, they use wordlists. Next function!)
    """
    pool = 0
    if any(c.islower() for c in password):
        pool += 26
    if any(c.isupper() for c in password):
        pool += 26
    if any(c.isdigit() for c in password):
        pool += 10
    if any(not c.isalnum() for c in password):
        pool += 32
    return round(len(password) * math.log2(pool), 1) if pool else 0.0


def mutations(word: str) -> set[str]:
    """The guesses an attacker makes from one word. Exactly these, for each of `word` and `word.capitalize()`:
    the word itself, and the word + each suffix in ["1", "12", "123", "!", "1!", "99", "2024", "2025", "2026"].
    So mutations("dragon") has 2 * 10 = 20 guesses, e.g. "dragon", "Dragon123", "dragon!".
    """
    suffixes = ["", "1", "12", "123", "!", "1!", "99", "2024", "2025", "2026"]
    return {base + suffix for base in (word, word.capitalize()) for suffix in suffixes}


def dictionary_attack(rows: list[dict[str, str]], wordlist: list[str]) -> list[str]:
    """Usernames whose password is in mutations() of ANY word in the wordlist, in file order.

    Build one big set of guesses first; checking `password in guesses` on a set is O(1) (trackC-dataStructures!).
    """
    guesses = set()
    for word in wordlist:
        guesses |= mutations(word)
    return [r["username"] for r in rows if r["password"] in guesses]


def main() -> None:
    rows = load_breach(HERE / "breach.csv")
    n = len(rows)
    print(f"{n} accounts leaked")
    print("most common passwords:")
    for password, count in most_common(rows):
        print(f"  {password:12} {count}")
    lengths = length_counts(rows)
    short = sum(count for length, count in lengths.items() if length < 8)
    print(f"shorter than 8 characters: {short / n:.1%}")
    print(f"contain the username: {sum(map(reuses_username, rows)) / n:.1%}")
    strong = [r["password"] for r in rows if is_strong(r["password"])]
    print(f"strong (12+ chars, 3 kinds): {len(strong) / n:.1%}")
    print(f"average entropy: {sum(entropy_bits(r['password']) for r in rows) / n:.1f} bits")
    cracked = dictionary_attack(rows, WORDLIST)
    print(f"cracked by a {len(WORDLIST)}-word dictionary attack: {len(cracked)} ({len(cracked) / n:.1%})")


if __name__ == "__main__":
    main()
