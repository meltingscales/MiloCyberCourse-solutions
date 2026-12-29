"""Demo for L15: paper on a table, and a street with only one direction."""


def paint(papers: list[tuple[str, int, int]]) -> str:
    table = list("." * 16)
    for letter, first, last in papers:
        for column in range(first, last + 1):
            table[column] = letter              # what comes later covers what was there
    return "".join(table)


print("a, then b, then c: ", paint([("a", 1, 9), ("b", 5, 13), ("c", 8, 10)]))
print("c, then b, then a: ", paint([("c", 8, 10), ("b", 5, 13), ("a", 1, 9)]))


def put(tree: dict | None, door: int) -> dict:
    """A tree of doors along a street. Smaller numbers go to the left, bigger ones to the right."""
    if tree is None:
        return {"door": door, "left": None, "right": None}
    if door < tree["door"]:
        tree["left"] = put(tree["left"], door)
    else:
        tree["right"] = put(tree["right"], door)
    return tree


def walk(tree: dict | None, you: int, deep: int = 0) -> None:
    """Print each door with the side that you're NOT on first."""
    if tree is None:
        return
    here, there = ("left", "right") if you < tree["door"] else ("right", "left")
    walk(tree[there], you, deep + 1)
    print("  " + "    " * deep + str(tree["door"]))
    walk(tree[here], you, deep + 1)


street = None
for number in (50, 20, 80, 70, 95):
    street = put(street, number)
for you in (60, 10):
    print(f"You stand at {you}. The side where you are not comes first:")
    walk(street, you)
