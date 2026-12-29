"""5x, version B, part 2: reference solution."""


def read_backups(path: str) -> list[dict[str, str]]:
    backups = []
    with open(path, encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split(",")
            if len(parts) == 3:
                day, computer, result = parts
                backups.append({"day": day, "computer": computer, "result": result})
    return backups


def count_days(backups: list[dict[str, str]]) -> int:
    days = set()
    for backup in backups:
        days.add(backup["day"])
    return len(days)


def failed_per_computer(backups: list[dict[str, str]]) -> dict[str, int]:
    counts = {}
    for backup in backups:
        if backup["result"] == "failed":
            counts[backup["computer"]] = counts.get(backup["computer"], 0) + 1
    return counts


def worst(counts: dict[str, int]) -> str | None:
    found = None
    most = 0
    for computer, number in counts.items():
        if number > most:
            found = computer
            most = number
    return found


def main() -> None:
    backups = read_backups("b2_backups.txt")
    failed = failed_per_computer(backups)
    print("entries:", len(backups))
    print("days:", count_days(backups))
    print("failed:", failed)
    print("worst:", worst(failed))


if __name__ == "__main__":
    main()
