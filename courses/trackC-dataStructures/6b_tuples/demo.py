"""Demo for C6b: packing, unpacking, and tuples as keys."""

server = ("web-01", 443, True)          # pack
name, port, encrypted = server          # unpack
print(name, "listens on", port)

left, right = "tea", "coffee"
left, right = right, left               # swap, without a third variable
print(left, right)


def first_and_last(words: list[str]) -> tuple[str, str]:
    return words[0], words[-1]          # two results in one tuple


start, end = first_and_last(["mon", "tue", "wed"])
print(start, "to", end)

seats = {(3, "A"): "ada", (3, "B"): "ben"}
print("seat 3A:", seats[(3, "A")])
print("seat 9F:", seats.get((9, "F"), "free"))

tickets = {}
for seat in [(3, "A"), (7, "C"), (3, "A")]:
    tickets[seat] = tickets.get(seat, 0) + 1
print(tickets)

try:
    seats[[4, "A"]] = "cleo"
except TypeError as err:
    print("TypeError:", err)
