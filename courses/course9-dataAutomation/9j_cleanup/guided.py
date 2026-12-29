"""9j guided practice: phone numbers and appointments. Fill in the three functions, then run it:  py guided.py"""
from collections.abc import Callable
from datetime import datetime


def clean_phone(text: str) -> str | None:
    """Only the digits, as text: " 555-01 23 " becomes "5550123". None if there are fewer than 7 digits."""
    digits = "".join(c for c in text if c.isdigit())
    if len(digits) < 7:
        return None
    return digits


def clean_time(text: str) -> str | None:
    """Try the forms "%H:%M", "%H.%M" and "%I:%M %p" (like 2:30 PM), in this order: "14:30". None if none of them fits."""
    for fmt in ("%H:%M", "%H.%M", "%I:%M %p"):
        try:
            return datetime.strptime(text.strip(), fmt).strftime("%H:%M")
        except ValueError:
            continue
    return None


def without_repeats(phones: list[str | None]) -> list[str]:
    """The same list, but only the first of each number, and without None. The order stays."""
    out, seen = [], set()
    for phone in phones:
        if phone is None or phone in seen:
            continue
        seen.add(phone)
        out.append(phone)
    return out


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
    check("clean_phone", lambda: clean_phone(" 555-01 23 "), "5550123")
    check("clean_phone, too short", lambda: clean_phone("call me: 12"), None)
    check("clean_time, 14.30", lambda: clean_time("14.30"), "14:30")
    check("clean_time, 2:30 PM", lambda: clean_time(" 2:30 PM"), "14:30")
    check("clean_time, at noon", lambda: clean_time("at noon"), None)
    check("without_repeats", lambda: without_repeats(["5550123", None, "5559999", "5550123"]), ["5550123", "5559999"])
