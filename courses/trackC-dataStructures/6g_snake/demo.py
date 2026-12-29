"""Demo for C6g: the last five visitors, with a deque and a set, and dice that always fall the same way."""
import random
from collections import deque

inside = deque()          # who is in the shop: the newest one stands at the front
names = set()             # the same names, for quick questions

for visitor in ["ada", "ben", "cleo", "dan"]:
    inside.appendleft(visitor)
    names.add(visitor)
    if len(inside) > 3:           # only three fit, so the one who came first leaves
        left = inside.pop()
        names.discard(left)
        print(left, "leaves")
    print(list(inside), "newest:", inside[0], " oldest:", inside[-1])

print("is ben inside?", "ben" in names)
print("is ada inside?", "ada" in names)

MOVES = {"up": (0, -1), "right": (1, 0)}
x, y = (4, 4)
for word in ["right", "right", "up"]:
    dx, dy = MOVES[word]
    x, y = x + dx, y + dy
print("the robot is at", (x, y))


def throw(seed: int) -> list[int]:
    dice = random.Random(seed)
    throws = []
    for _ in range(6):
        throws.append(dice.choice([1, 2, 3, 4, 5, 6]))
    return throws


print("seed 7, twice the same?", throw(7) == throw(7))
print("seed 7 and seed 8, the same?", throw(7) == throw(8))
