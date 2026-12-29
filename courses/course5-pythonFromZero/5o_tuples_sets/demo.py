"""Demo for 5o: tuples belong together, sets have everything once."""

server = ("web-01", 443)
name, port = server
print(name, "listens on port", port)


def shortest_and_longest(minutes: list[int]) -> tuple[int, int]:
    return min(minutes), max(minutes)


low, high = shortest_and_longest([12, 45, 7, 30])
print("between", low, "and", high, "minutes")

logins = ["kim", "ada", "kim", "ben", "ada", "kim"]
people = set(logins)
print(len(logins), "logins,", len(people), "people")

on_holiday = {"ben", "zoe"}
print("ben" in on_holiday)
print("logged in on holiday:", sorted(people & on_holiday))
print("logged in, not on holiday:", sorted(people - on_holiday))
print("everybody:", sorted(people | on_holiday))
