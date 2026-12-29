"""5x, version A, part 1: reference solution."""

waits = []
while True:
    text = input("Minutes: ").strip().lower()
    if text == "done":
        break
    try:
        waits.append(int(text))
    except ValueError:
        print("not a number")

if len(waits) == 0:
    print("no tickets")
else:
    late = 0
    for minutes in waits:
        if minutes > 60:
            late += 1
    print("tickets:", len(waits))
    print("longest:", max(waits))
    print("average:", round(sum(waits) / len(waits), 1))
    print("late:", late)
