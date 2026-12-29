"""5x, version A, part 2: reference solution."""


def read_events(path):
    events = []
    with open(path, encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split(";")
            if len(parts) == 4:
                time, name, door, result = parts
                events.append({"time": time, "name": name, "door": door, "result": result})
    return events


def count_doors(events):
    doors = set()
    for event in events:
        doors.add(event["door"])
    return len(doors)


def denied_per_person(events):
    counts = {}
    for event in events:
        if event["result"] == "denied":
            counts[event["name"]] = counts.get(event["name"], 0) + 1
    return counts


def to_check(counts, limit):
    names = []
    for name in sorted(counts):
        if counts[name] >= limit:
            names.append(name)
    return names


def main():
    events = read_events("a2_doors.txt")
    denied = denied_per_person(events)
    print("entries:", len(events))
    print("doors:", count_doors(events))
    print("denied:", denied)
    print("to check:", to_check(denied, 2))


if __name__ == "__main__":
    main()
