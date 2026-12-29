"""Demo for 5s: who is still in the building?

The plan:
  1. take one line apart: who, and in or out
  2. remember the last thing that each person did
  3. pick the people whose last thing was "in"
  4. put the steps together, and print the result
"""

DOOR_LOG = [
    "08:02 kim in",
    "08:15 ada in",
    "11:58 kim out",
    "12:40 kim in",
    "16:30 ada out",
    "16:45 ben in",
]


def parse_line(line: str) -> tuple[str, str]:
    """Step 1: "08:02 kim in" becomes ("kim", "in")."""
    time, name, direction = line.split()
    return name, direction


def last_directions(lines: list[str]) -> dict[str, str]:
    """Step 2: a dictionary with the last direction of each person."""
    last = {}
    for line in lines:
        name, direction = parse_line(line)
        last[name] = direction
    return last


def still_inside(last: dict[str, str]) -> list[str]:
    """Step 3: the names whose last direction is "in", in alphabetical order."""
    names = []
    for name in sorted(last):
        if last[name] == "in":
            names.append(name)
    return names


def main() -> None:
    """Step 4: the steps, in order."""
    last = last_directions(DOOR_LOG)
    print("step 2:", last)
    print("still inside:", still_inside(last))


if __name__ == "__main__":
    main()
