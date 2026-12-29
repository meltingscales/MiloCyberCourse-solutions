"""Demo for C6f: cut a full block in two, and count how many keys fit into a few levels."""
from bisect import bisect_left


def split(block: list[str]) -> tuple[list[str], str, list[str]]:
    """The middle one goes up, the others become two blocks."""
    middle = len(block) // 2
    return block[:middle], block[middle], block[middle + 1:]


names = ["ada", "ben", "cleo", "dan", "eve", "finn", "gus"]
left, up, right = split(names)
print(left, "|", up, "|", right)

# The number of keys smaller than what you look for is also the number of the door to go through.
doors = ["dan", "kim"]                   # two keys, so three doors: 0, 1 and 2
for wanted in ("ben", "finn", "zoe"):
    print(wanted, "is behind door", bisect_left(doors, wanted))

print()
print("keys in one node   levels   room for this many keys")
for keys, levels in ((1, 3), (1, 20), (199, 2), (199, 4)):
    print(f"{keys:16}   {levels:6}   {(keys + 1) ** levels - 1:23,}")
