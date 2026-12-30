"""L20: a saved game that you can't trust. Write the five functions, then plant something, save it and load it:  py play.py

A garden in the program is a dictionary. The beds are a dictionary in it: {place: (plant, how many days old)}.
    {"day": 12, "coins": 35, "beds": {"B2": ("pumpkin", 1), "A1": ("lettuce", 3)}}
The same garden as a file. You can read it, and so can everybody else:
    Garden 1
    day 12
    coins 35
    bed A1 lettuce 3
    bed B2 pumpkin 1
"""
Bed = tuple[str, int]           # (plant, how many days old)
Garden = dict                   # "day", "coins" and "beds", as above
Said = tuple                    # (the first word of a line, what the line says)

FIRST = "Garden 1"              # the first line of each file: what it is, and which version
PLANTS = {"radish", "lettuce", "pumpkin"}
PLACES = {"A1", "B1", "C1", "D1", "A2", "B2", "C2", "D2", "A3", "B3", "C3", "D3"}
MAX_DAY, MAX_COINS, MAX_AGE = 999, 9999, 99


def one_of(text: str, allowed: set[str]) -> str:
    """Is this text one of the allowed ones? Then give it back. If not: raise ValueError.

    The message has to have the text in it, so that people can find the place in their file.
    """
    if text not in allowed:
        raise ValueError(f"I don't know {text}")
    return text


def number_between(text: str, low: int, high: int) -> int:
    """Turn a text into a whole number from low to high (both are allowed, too).

    If it isn't a whole number, or if it's too small or too big: raise ValueError. In each of these cases,
    the message has the text, low and high in it, like:   4o should be a whole number from 0 to 9999
    """
    try:
        number = int(text)
    except ValueError:
        raise ValueError(f"{text} should be a whole number from {low} to {high}") from None
    if number < low or number > high:
        raise ValueError(f"{text} should be a whole number from {low} to {high}")
    return number


def read_line(line: str) -> Said:
    """Read one line of the file (not the first one). Give back two things: its first word, and what the line says.

        day 12               gives   "day", 12                         from 1 to MAX_DAY
        coins 35             gives   "coins", 35                       from 0 to MAX_COINS
        bed A1 lettuce 3     gives   "bed", ("A1", "lettuce", 3)       one of PLACES, one of PLANTS, and from 0 to MAX_AGE
    Don't trust the line. For everything else, raise ValueError: another first word, a word too many, a word too few, an empty line.
    """
    word, *rest = line.split(" ")
    if word == "day" and len(rest) == 1:
        return "day", number_between(rest[0], 1, MAX_DAY)
    if word == "coins" and len(rest) == 1:
        return "coins", number_between(rest[0], 0, MAX_COINS)
    if word == "bed" and len(rest) == 3:
        place, plant, age = rest
        return "bed", (one_of(place, PLACES), one_of(plant, PLANTS), number_between(age, 0, MAX_AGE))
    raise ValueError(f"I don't understand: {line[:30]}")


def save_text(garden: Garden) -> str:
    """The text of the file, as at the top of this file: FIRST, the day, the coins, and one line for each bed, sorted by place.

    There's a line break "\\n" at the end of every line, also of the last one.
    """
    lines = [FIRST, f"day {garden['day']}", f"coins {garden['coins']}"]
    for place, (plant, age) in sorted(garden["beds"].items()):
        lines.append(f"bed {place} {plant} {age}")
    return "\n".join(lines) + "\n"


def compare(before: dict[str, Bed], after: dict[str, Bed]) -> tuple[list[str], list[str], list[str]]:
    """What's different between two gardens? before and after are the beds: {place: (plant, days)}.

    Give back three lists of places, each of them sorted:
        new:      only in after         changed:  in both, but not with the same value         gone:  only in before
    A place with the same value in both isn't in any of them.
    """
    new, changed, gone = [], [], []
    for place in sorted(after):
        if place not in before:
            new.append(place)
        elif before[place] != after[place]:
            changed.append(place)
    for place in sorted(before):
        if place not in after:
            gone.append(place)
    return new, changed, gone


# ---------------- given ----------------
def from_text(text: str) -> Garden:
    """GIVEN: read a whole file with your read_line. Gives back a garden, or raises ValueError. The message says in which line it is."""
    lines = text.splitlines()
    garden: Garden = {"day": None, "coins": None, "beds": {}}
    number = 1
    try:
        if not lines or lines[0] != FIRST:
            raise ValueError(f"the file should begin with {FIRST}")
        for number, line in enumerate(lines[1:], start=2):
            word, value = read_line(line)
            if word == "bed":
                place, plant, age = value
                if place in garden["beds"]:
                    raise ValueError(f"there's a second line for {place}")
                garden["beds"][place] = (plant, age)
            elif garden[word] is not None:
                raise ValueError(f"there's a second line with {word}")
            else:
                garden[word] = value
        if garden["day"] is None or garden["coins"] is None:
            raise ValueError("the file ends, and the day or the coins are missing")
    except ValueError as error:
        raise ValueError(f"line {number}: {error}") from None
    return garden
