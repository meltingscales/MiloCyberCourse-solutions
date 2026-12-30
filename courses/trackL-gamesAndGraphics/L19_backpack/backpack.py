"""L19: a backpack with rules. Write the six functions, then go to the market:  py play.py

A backpack is a list of slots. An empty slot is None. A used one is a list [thing, how many], for example ["shell", 4].
    pack = [["shell", 5], ["rope", 2], None, None]
There's room for LIMIT things in one slot, and they're all of the same kind.
"""
from collections.abc import Callable

Slot = list | None                  # [thing, how many], or None if it's empty
Pack = list[Slot]
Offer = tuple[str, int, str, int]   # (what you pay with, how many, what you get, how many)
LIMIT = 5


def find_slot(pack: Pack, thing: str) -> int | None:
    """Where does ONE more of this thing go? Give back the number of the slot (the first one is 0). Nothing changes yet.

    1. The first slot that has this thing in it already, and fewer than LIMIT.
    2. If there's none: the first empty slot.
    3. If there's none either: None.
    find_slot([None, ["rope", 2]], "rope")   gives   1        find_slot([None, ["rope", 5]], "rope")   gives   0
    """
    for number, slot in enumerate(pack):
        if slot is not None and slot[0] == thing and slot[1] < LIMIT:
            return number
    for number, slot in enumerate(pack):
        if slot is None:
            return number
    return None


def put_in(pack: Pack, thing: str) -> bool:
    """Put ONE thing into the backpack, where find_slot says. This function changes the pack.

    Give back True if it's in, and False if there was no room. Then the pack stays as it was.
    """
    number = find_slot(pack, thing)
    if number is None:
        return False
    slot = pack[number]
    if slot is None:
        pack[number] = [thing, 1]
    else:
        slot[1] += 1
    return True


def how_many(pack: Pack, wanted: Callable[[str], bool]) -> int:
    """How many things in the whole backpack are wanted? wanted is a FUNCTION: wanted("rope") says True or False.

    Add up the numbers of all slots with a wanted thing. (The game asks: how many things are food? And: how many are a raft?)
    """
    total = 0
    for slot in pack:
        if slot is not None and wanted(slot[0]):
            total += slot[1]
    return total


def take_away(pack: Pack, thing: str, many: int) -> int:
    """Take up to this many of the thing out of the backpack. They may be in several slots: start with the first one.

    A slot that's used up becomes None. There's never a slot with 0 things.
    Give back how many you really took. That's fewer than `many` if there weren't enough.
    """
    taken = 0
    for number, slot in enumerate(pack):
        if slot is not None and slot[0] == thing:
            now = min(many - taken, slot[1])
            slot[1] -= now
            taken += now
            if slot[1] == 0:
                pack[number] = None
    return taken


def real_copy(pack: Pack) -> Pack:
    """A new backpack with the same things in it. Whatever happens to the copy, the old one must not notice."""
    new: Pack = []
    for slot in pack:
        if slot is None:
            new.append(None)
        else:
            new.append(list(slot))
    return new


def trade(pack: Pack, offer: Offer) -> Pack | None:
    """Pay, and get something for it: all or nothing.

    trade(pack, ("shell", 3, "rope", 2)):   3 shells go out, and 2 ropes come in.
    Give back the NEW backpack. If you can't pay, or if not everything fits in: None.
    The old pack stays as it was, in every case. So do all the work on a real_copy.
    """
    pay, price, get, many = offer
    new = real_copy(pack)
    if take_away(new, pay, price) < price:
        return None
    for _ in range(many):
        if not put_in(new, get):
            return None
    return new
