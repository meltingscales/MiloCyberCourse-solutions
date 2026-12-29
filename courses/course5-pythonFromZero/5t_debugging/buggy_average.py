"""5t: reference solution. The bug was range(1, ...) skipping index 0, plus a crash on []."""


def average(numbers: list[int]) -> float:
    if not numbers:
        return 0.0
    total = 0
    for i in range(len(numbers)):
        total += numbers[i]
    return total / len(numbers)


if __name__ == "__main__":
    print(average([2, 4, 6]))
