"""5s: reference solution."""


def parse_ticket(line: str) -> dict | None:
    parts = line.strip().split(";")
    if len(parts) != 4:
        return None
    ticket, priority, subject, minutes = parts
    try:
        minutes = int(minutes)
    except ValueError:
        return None
    return {"id": ticket, "priority": priority, "subject": subject, "minutes": minutes}


def read_tickets(path: str) -> list[dict]:
    tickets = []
    with open(path, encoding="utf-8") as file:
        for line in file:
            ticket = parse_ticket(line)
            if ticket is not None:
                tickets.append(ticket)
    return tickets


def count_priorities(tickets: list[dict]) -> dict[str, int]:
    counts = {}
    for ticket in tickets:
        priority = ticket["priority"]
        counts[priority] = counts.get(priority, 0) + 1
    return counts


def slowest(tickets: list[dict]) -> str | None:
    found = None
    most = -1
    for ticket in tickets:
        if ticket["minutes"] > most:
            found = ticket["id"]
            most = ticket["minutes"]
    return found


def make_report(tickets: list[dict]) -> list[str]:
    rows = [f"tickets: {len(tickets)}"]
    counts = count_priorities(tickets)
    for priority in sorted(counts):
        rows.append(f"{priority}: {counts[priority]}")
    rows.append(f"slowest: {slowest(tickets)}")
    return rows


def main() -> None:
    print("one line: ", parse_ticket("T-102;high;nobody can log in;95"))
    tickets = read_tickets("tickets.txt")
    print("good lines:", len(tickets))
    for row in make_report(tickets):
        print(row)


if __name__ == "__main__":
    main()
