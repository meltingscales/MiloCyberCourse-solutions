"""Demo for 5t: walk through this program with the debugger. Don't change it: guided.py asks what you see."""


def points(minutes: int) -> int:
    if minutes > 60:
        return 3
    if minutes > 15:
        return 1
    return 0


def score(waits: list[int]) -> int:
    total = 0
    for minutes in waits:
        total += points(minutes)
    return total


print("points for late tickets:", score([10, 75, 30, 61]))
