"""Demo for 5p: a program that survives bad input."""


def to_seats(text: str) -> int:
    try:
        seats = int(text)
        print("   int() worked")
    except ValueError:
        print("   int() failed, so we land here")
        seats = 0
    return seats


for text in ["12", "twelve", " 7 "]:
    print("text:", text)
    print("   seats:", to_seats(text))

rooms = {"lab": 12}
for room in ["lab", "attic"]:
    try:
        print(room, "has", rooms[room], "seats")
    except KeyError:
        print(room, "isn't in the list")

print("The program is still running.")
