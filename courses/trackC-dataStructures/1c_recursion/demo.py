"""Demo for C1c: watch a function call itself, on the way down and on the way back."""


def add_up(n: int, level: int = 0) -> int:
    """n + (n - 1) + ... + 1"""
    space = "    " * level
    print(f"{space}add_up({n}) starts")
    if n == 0:
        result = 0
    else:
        result = n + add_up(n - 1, level + 1)
    print(f"{space}add_up({n}) returns {result}")
    return result


def count_words(thing: str | list) -> int:
    """How many words are in a list that can hold lists?"""
    if not isinstance(thing, list):
        return 1
    count = 0
    for part in thing:
        count += count_words(part)
    return count


print("3 + 2 + 1 =", add_up(3))
print()
box = ["pen", ["cable", "mouse", ["screw"]], "tape", []]
print("len(box) is", len(box))
print("count_words(box) is", count_words(box))
