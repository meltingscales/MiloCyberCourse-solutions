"""L16, milestone 6: make something new. Write the three functions, then open the workshop (C):  py play.py

The bag is as in milestone 5: a list of slots, None or [name, how many]. A recipe is a dictionary:
    {"makes": "lamp", "many": 2, "needs": {"crystal": 1, "boards": 2}}
"""
from collections.abc import Callable

Slot = list | None      # [name, how many], or None if it's empty
Bag = list[Slot]
Recipe = dict           # "makes" is a name, "many" a number, "needs" a dictionary {name: how many}


def missing(bag: Bag, needs: dict[str, int]) -> dict[str, int]:
    """What's still missing for these needs? A dictionary {name: how many more}. If you have everything, it's empty: {}.

    missing([["boards", 1], None], {"crystal": 1, "boards": 4}) is {"crystal": 1, "boards": 3}.
    """
    result = {}
    for name, many in needs.items():
        have = count(bag, name)
        if have < many:
            result[name] = many - have
    return result


def take_out(bag: Bag, name: str, many: int) -> None:
    """Take `many` blocks with this name out of the bag. They may be in several slots: empty the first one first, then go on.

    A slot that's used up becomes None. You can count on it that there are enough. This function changes the bag, and returns nothing.
    """
    for number, slot in enumerate(bag):
        if many > 0 and slot is not None and slot[0] == name:
            taken = min(many, slot[1])
            slot[1] -= taken
            many -= taken
            if slot[1] == 0:
                bag[number] = None


def craft(bag: Bag, recipe: Recipe, add: Callable[[Bag, str], bool]) -> Bag | None:
    """Make the thing. Returns the NEW bag, or None if it doesn't work. The old bag must stay as it is, in both cases.

    add is your function from milestone 5: add(some_bag, name) puts one block in, and returns False if there's no room.
    1. If something is missing: None.
    2. Work on a copy: copy_bag(bag). Take out what the recipe needs.
    3. Add what the recipe makes, one at a time, recipe["many"] times. If one of them has no room: None.
    So it's all or nothing: nobody loses blocks for a lamp that doesn't fit into the bag.
    """
    if missing(bag, recipe["needs"]):
        return None
    new = copy_bag(bag)
    for name, many in recipe["needs"].items():
        take_out(new, name, many)
    for _ in range(recipe["many"]):
        if not add(new, recipe["makes"]):
            return None
    return new


# ---------------- given ----------------
def count(bag: Bag, name: str) -> int:
    """GIVEN: how many blocks with this name are in the bag?"""
    return sum(slot[1] for slot in bag if slot is not None and slot[0] == name)


def copy_bag(bag: Bag) -> Bag:
    """GIVEN: a real copy. The slots are lists themselves, so they're copied, too. (bag.copy() alone would share them.)"""
    return [None if slot is None else list(slot) for slot in bag]
