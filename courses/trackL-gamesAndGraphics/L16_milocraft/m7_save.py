"""L16, milestone 7: save the world into a text file, and read it again. Write the four functions, then save (K) and load (L):  py play.py

A saved world looks like this. You can read it, and so can everybody else:
    MiloCraft 1
    seed 7
    you 12.5 9 20.25
    bag stone 12
    bag empty
    block 3 8 7 air
    block 3 9 7 bricks
"""

Place = tuple[int, int, int]            # (x, y, z): a block, in whole numbers
World = dict[Place, str]                # which block is where
Point3D = tuple[float, float, float]    # (x, y, z): a place in space
Save = dict                             # "seed", "you", "bag" and "blocks", as in to_text
Said = tuple                            # (the first word of a line, what the line says)
FIRST = "MiloCraft 1"    # the first line of each file: what it is, and which version
WIDE, TALL = 48, 24      # x and z: 0 to 47, y: 0 to 23
LIMIT, SLOTS = 25, 8     # so many blocks in a slot, and so many slots in the bag


def changes(start: World, now: World) -> dict[Place, str]:
    """What's different between the world at the start and the world now? A dictionary {place: block}.

    start and now are worlds: {(x, y, z): name}. A place that's only in `start` was dug away: it gets "air".
    A place that's new, or has another block now, gets the block of now. Everything that's the same is left out.
    """
    result = {}
    for place in start:
        if place not in now:
            result[place] = "air"
    for place, block in now.items():
        if start.get(place) != block:
            result[place] = block
    return result


def to_text(save: Save) -> str:
    """The text of the file, one line for each thing, and "\\n" after every line, also after the last one.

    save is a dictionary: {"seed": 7, "you": (12.5, 9, 20.25), "bag": [["stone", 12], None], "blocks": {(3, 8, 7): "air"}}
    First FIRST, then seed, then you, then one line per slot of the bag (an empty one is "bag empty"), then the blocks, sorted by place.
    """
    x, y, z = save["you"]
    lines = [FIRST, f"seed {save['seed']}", f"you {x} {y} {z}"]
    for slot in save["bag"]:
        if slot is None:
            lines.append("bag empty")
        else:
            lines.append(f"bag {slot[0]} {slot[1]}")
    for (x, y, z), block in sorted(save["blocks"].items()):
        lines.append(f"block {x} {y} {z} {block}")
    return "\n".join(lines) + "\n"


def whole_number(text: str, low: int, high: int) -> int:
    """Turn a text from the file into a whole number from low to high (both included).

    If it isn't a whole number, or it's too small or too big: raise ValueError with a message that has this text in it.
    """
    try:
        number = int(text)
    except ValueError:
        raise ValueError(f"{text} isn't a whole number") from None
    if not low <= number <= high:
        raise ValueError(f"{text} should be from {low} to {high}")
    return number


def read_line(line: str, names: set[str]) -> Said:
    """Read one line of the file (not the first one). Returns two things: its first word, and what the line says.

    Don't trust it: somebody may have changed the file, or half of it may be gone. For everything else than these five, raise ValueError.
        seed 7                gives   "seed", 7                      a whole number from 0 to 999999
        you 12.5 9 20.25      gives   "you", (12.5, 9.0, 20.25)      the given your_place(three words) checks it, and makes the tuple
        bag empty             gives   "bag", None
        bag stone 12          gives   "bag", ["stone", 12]           a name from names, and a whole number from 1 to LIMIT
        block 3 8 7 air       gives   "block", ((3, 8, 7), "air")    a name from names, or "air"
    names: all blocks that exist (a set). In a place, x and z go from 0 to WIDE - 1, and y from 1 to TALL - 1: nobody changes the base at the bottom.
    line.split(" ") gives the words. Look at the first one, AND at how many there are.
    """
    word, *rest = line.split(" ")
    if word == "seed" and len(rest) == 1:
        return "seed", whole_number(rest[0], 0, 999999)
    if word == "you" and len(rest) == 3:
        return "you", your_place(rest)
    if word == "bag" and rest == ["empty"]:
        return "bag", None
    if word == "bag" and len(rest) == 2 and rest[0] in names:
        return "bag", [rest[0], whole_number(rest[1], 1, LIMIT)]
    if word == "block" and len(rest) == 4 and (rest[3] in names or rest[3] == "air"):
        x, y, z = whole_number(rest[0], 0, WIDE - 1), whole_number(rest[1], 1, TALL - 1), whole_number(rest[2], 0, WIDE - 1)
        return "block", ((x, y, z), rest[3])
    raise ValueError(f"I don't understand: {line[:40]}")


# ---------------- given ----------------
def your_place(words: list[str]) -> Point3D:
    """GIVEN: three words from the file become your place (x, y, z). Raises ValueError if one isn't a number, or if it's outside of the world."""
    x, y, z = [float(word) for word in words]
    if not (0 < x < WIDE and 0 < y < 100 and 0 < z < WIDE):  # "nan" isn't a number between two others either, so it's caught here
        raise ValueError("you would be outside of the world")
    return x, y, z


def from_text(text: str, names: set[str]) -> Save:
    """GIVEN: read the whole file with your read_line. Returns a save as in to_text, or raises ValueError. The message says in which line it is."""
    lines = text.splitlines()
    save: Save = {"seed": None, "you": None, "bag": [], "blocks": {}}
    number = 1
    try:
        if not lines or lines[0] != FIRST:
            raise ValueError(f"the file should begin with {FIRST}")
        for number, line in enumerate(lines[1:], start=2):
            word, value = read_line(line, names)
            if word == "bag":
                save["bag"].append(value)
            elif word == "block":
                save["blocks"][value[0]] = value[1]
            elif save[word] is not None:
                raise ValueError(f"there's a second line with {word}")
            else:
                save[word] = value
        if save["seed"] is None or save["you"] is None or len(save["bag"]) != SLOTS:
            raise ValueError("the file ends too early")
    except ValueError as error:
        raise ValueError(f"line {number}: {error}") from None
    return save
