"""5x, version B, part 3: this program has THREE bugs, one in each function. Find them, and repair them.

It looks at login times and names. It should print:

    logins per person: {'kim': 3, 'ada': 1}
    slow logins: 2
    first name: ada

Use the debugger, and test the functions with other lists too.
Repair the functions, and don't write new ones: a small change is enough for each bug.
"""


def logins_per_person(names: list[str]) -> dict[str, int]:
    """A dictionary: how often is each name in the list?"""
    counts = {}
    for name in names:
        counts[name] = counts.get(name, 0) + 1
    return counts


def count_slow(seconds: list[str]) -> int:
    """seconds is a list of texts, like ["9", "12"]. How many of them are MORE than 10 seconds?"""
    slow = 0
    for text in seconds:
        if int(text) > 10:
            slow += 1
    return slow


def first_name(names: list[str]) -> str | None:
    """The name that comes first in the alphabet, None for an empty list."""
    first = None
    for name in names:
        if first is None or name < first:
            first = name
    return first


if __name__ == "__main__":
    people = ["kim", "kim", "ada", "kim"]
    print("logins per person:", logins_per_person(people))
    print("slow logins:", count_slow(["9", "12", "100", "10"]))
    print("first name:", first_name(people))
