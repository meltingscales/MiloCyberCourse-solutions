"""Demo for C6a: square brackets for your own class, a property, and what copying costs."""
from collections.abc import Callable


class Week:
    """Five days, and a number for each: hours of work."""

    def __init__(self) -> None:
        self._hours = {"mon": 0, "tue": 0, "wed": 0, "thu": 0, "fri": 0}

    def __getitem__(self, day: str) -> int:
        return self._hours[day]

    def __setitem__(self, day: str, hours: int) -> None:
        self._hours[day] = hours

    @property
    def total(self) -> int:
        return sum(self._hours.values())


def copies(n: int, bigger: Callable[[int], int]) -> int:
    """Put n things into a box. When it's full, take a bigger box and move everything over. How many moves?"""
    capacity, moves = 1, 0
    for things in range(n):
        if things == capacity:
            capacity = bigger(capacity)
            moves += things
    return moves


def one_more(capacity: int) -> int:
    return capacity + 1


def ten_more(capacity: int) -> int:
    return capacity + 10


def twice(capacity: int) -> int:
    return capacity * 2


week = Week()
week["mon"] = 8
week["tue"] = 6
print("tuesday:", week["tue"], " total:", week.total)
print()
print(f"{'things':>7} {'one more':>10} {'ten more':>10} {'twice':>7}")
for n in (10, 100, 1000, 2000):
    print(f"{n:7} {copies(n, one_more):10} {copies(n, ten_more):10} {copies(n, twice):7}")
