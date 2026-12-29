"""Demo for C1b: four jobs, and how many steps each one needs when the list gets longer."""


def first_one(n: int) -> int:
    """Read the first name of a list with n names."""
    return 1


def halving(n: int) -> int:
    """Open a phone book in the middle, throw one half away, and again, until one name is left."""
    steps = 0
    while n > 1:
        n = n // 2
        steps += 1
    return steps


def one_by_one(n: int) -> int:
    """Read every name once."""
    steps = 0
    for name in range(n):
        steps += 1
    return steps


def handshakes(n: int) -> int:
    """Everybody shakes hands with everybody: a loop inside a loop."""
    steps = 0
    for person in range(n):
        for other in range(person):
            steps += 1
    return steps


print(f"{'n':>6} {'first_one':>10} {'halving':>10} {'one_by_one':>11} {'handshakes':>11}")
for n in (10, 100, 1000, 2000):
    print(f"{n:6} {first_one(n):10} {halving(n):10} {one_by_one(n):11} {handshakes(n):11}")
