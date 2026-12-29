"""Demo for L13: find the wall with tiny steps. It works, but look at the price."""
import math

maze = ["########",
        "#......#",
        "#..#...#",
        "#......#",
        "########"]
x, y = 1.5, 1.5
angle = math.radians(25)
dx, dy = math.cos(angle), math.sin(angle)

print("Start at (1.5, 1.5), 25 degrees down to the right.")
for step in (0.5, 0.1, 0.001):
    distance, looks = 0, 0
    while maze[int(y + dy * distance)][int(x + dx * distance)] == ".":
        distance = distance + step
        looks = looks + 1
    print(f"  steps of {step}: wall after {distance:.3f}, looked {looks} times")

print()
print("The lines of the grid, the ones that stand upright (x = 2, 3, 4, ...):")
for line in (2, 3, 4, 5):
    print(f"  x = {line} after {(line - x) / dx:.3f}")
print(f"From one to the next, it's always {1 / dx:.3f}.")

print()
print("A long straight wall, 3 in front of you. How far is it along a ray that's turned aside?")
for aside in (0, 15, 30):
    ray = 3 / math.cos(math.radians(aside))
    print(f"  {aside:>2} degrees: {ray:.2f}   times cos: {ray * math.cos(math.radians(aside)):.2f}")
