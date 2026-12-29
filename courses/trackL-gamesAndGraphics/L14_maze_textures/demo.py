"""Demo for L14: a cat on a shelf (what's in front?), and a robot at a wall."""

# one letter for each column of the screen, and how far away it is
view = list("wwwwwwwwppppwwww")
away = [6, 6, 6, 6, 6, 6, 6, 6, 2, 2, 2, 2, 6, 6, 6, 6]
print("a wall and a pillar:  ", "".join(view))

for name, letter, distance in (("cat at 9:", "c", 9), ("dog at 4:", "d", 4), ("fly at 1:", "f", 1)):
    seen = list(view)
    for column in range(6, 14):               # each of them would cover columns 6 to 13
        if distance < away[column]:
            seen[column] = letter
    print(f"{name:<22}", "".join(seen))

print()
print("A robot in a corridor: x may be 0 to 10, y may be 0 to 3.")
x, y = 8, 1
for step_x, step_y in ((1, 1), (3, 1), (3, 1), (-2, 1)):
    if 0 <= x + step_x <= 10:
        x = x + step_x
    if 0 <= y + step_y <= 3:
        y = y + step_y
    print(f"  wants ({step_x}, {step_y}), is now at ({x}, {y})")

print()
print("Darker with the distance:", [round(max(1 - meters / 20, 0.3), 2) for meters in (0, 5, 10, 15, 30)])
