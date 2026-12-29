"""9e guided practice: codes on stickers. Fill in the four functions, then run it:  py guided.py"""
import math
from collections.abc import Callable


def has_digit(text: str) -> bool:
    """True if at least one character is a digit."""
    return any(c.isdigit() for c in text)


def letters_only(text: str) -> str:
    """Lowercase, and only a to z: "Bike-Shop 7" becomes "bikeshop". Use "".join(...), it glues pieces together."""
    return "".join(c for c in text.lower() if c in "abcdefghijklmnopqrstuvwxyz")


def pin_bits(digits: int) -> float:
    """The bits of a PIN with this many digits (a pool of 10), rounded to 1 decimal."""
    return round(digits * math.log2(10), 1)


def variants(word: str) -> set[str]:
    """A set: the word itself, and the word with each of the endings 0, 00 and ? behind it."""
    return {word + end for end in ("", "0", "00", "?")}


# ---------------- the checks: nothing to change below this line ----------------
def check(name: str, call: Callable, expected: object) -> None:
    try:
        got = call()
    except NotImplementedError:
        print(f"todo     {name}")
    except Exception as error:
        print(f"not yet  {name}: Python says {type(error).__name__}: {error}")
    else:
        print(f"ok       {name}" if got == expected else f"not yet  {name}: expected {expected!r}, got {got!r}")


if __name__ == "__main__":
    check("has_digit, yes", lambda: has_digit("shelf 4"), True)
    check("has_digit, no", lambda: has_digit("shelf"), False)
    check("letters_only", lambda: letters_only("Bike-Shop 7"), "bikeshop")
    check("pin_bits, 4 digits", lambda: pin_bits(4), 13.3)
    check("pin_bits, 8 digits", lambda: pin_bits(8), 26.6)
    check("variants", lambda: variants("key"), {"key", "key0", "key00", "key?"})
