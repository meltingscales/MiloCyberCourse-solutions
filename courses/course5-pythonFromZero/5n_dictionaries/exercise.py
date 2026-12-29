"""5n: reference solution."""


def count_failed(names: list[str]) -> dict[str, int]:
    counts = {}
    for name in names:
        name = name.lower()
        counts[name] = counts.get(name, 0) + 1
    return counts


def over_limit(counts: dict[str, int], limit: int) -> list[str]:
    names = []
    for name in sorted(counts):
        if counts[name] > limit:
            names.append(name)
    return names


def top_account(counts: dict[str, int]) -> str | None:
    best_name = None
    best_number = 0
    for name, number in counts.items():
        if number > best_number:
            best_name = name
            best_number = number
    return best_name


failed = ["kim", "Admin", "admin", "ben", "ADMIN", "kim"]
counts = count_failed(failed)
print(counts)
print(over_limit(counts, 1))
print(top_account(counts))
print(top_account({}))
