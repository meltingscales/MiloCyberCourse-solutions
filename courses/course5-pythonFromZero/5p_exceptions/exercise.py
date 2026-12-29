"""5p: reference solution."""


def read_port(text: str) -> int | None:
    try:
        port = int(text)
    except ValueError:
        return None
    if port < 1 or port > 65535:
        return None
    return port


def percent(part: int, total: int) -> float:
    try:
        return part / total * 100
    except ZeroDivisionError:
        return 0.0


def add_up(texts: list[str]) -> tuple[int, int]:
    total = 0
    bad = 0
    for text in texts:
        try:
            total += int(text)
        except ValueError:
            bad += 1
    return total, bad


print(read_port("443"))
print(read_port("web"))
print(read_port("70000"))
print(percent(1, 4))
print(percent(3, 0))
print(add_up(["5", "oops", "7"]))
