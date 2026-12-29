"""5r: reference solution."""


def count_failed(path: str) -> dict[str, int]:
    counts = {}
    with open(path, encoding="utf-8") as file:
        for line in file:
            parts = line.split()
            if len(parts) == 0:
                continue
            time, result, name = parts
            if result == "FAIL":
                counts[name] = counts.get(name, 0) + 1
    return counts


def write_report(path: str, counts: dict[str, int]) -> None:
    total = 0
    with open(path, "w", encoding="utf-8") as file:
        for name in sorted(counts):
            file.write(f"{name}: {counts[name]}\n")
            total += counts[name]
        file.write(f"total: {total}\n")


if __name__ == "__main__":
    failed = count_failed("login.txt")
    print(failed)
    write_report("report_out.txt", failed)
    print("written: report_out.txt")
