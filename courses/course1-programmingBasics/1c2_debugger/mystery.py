"""1c2: DO NOT EDIT. Step through this with the debugger and answer debugger_answers.py."""


def helper(i: int) -> int:
    if i % 3 == 0:
        return i * 2
    if i % 2 == 0:
        return -i
    return i ** 2


def mystery(n: int) -> int:
    total = 0
    seen = []
    for i in range(1, n + 1):
        total += helper(i)
        seen.append(total)  # <-- put your breakpoint here
    return total


if __name__ == "__main__":
    print(mystery(10))
