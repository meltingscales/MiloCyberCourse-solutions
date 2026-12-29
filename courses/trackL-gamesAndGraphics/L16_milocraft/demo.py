"""L16, demo: two ideas of MiloCraft, seen from the side and drawn with letters. Run it: py demo.py"""
import random

LONG = 10    # one random height for every 10 letters


def hills(seed: int) -> list[int]:
    """A list of 41 heights: random ones at the corners, and mixed ones between them."""
    rng = random.Random(seed)
    corners = [rng.uniform(1, 7) for _ in range(40 // LONG + 2)]
    heights = []
    for x in range(41):
        left, part = x // LONG, x % LONG / LONG
        heights.append(int(corners[left] * (1 - part) + corners[left + 1] * part))
    return heights


def draw(heights: list[int]) -> None:
    for y in range(6, 0, -1):
        print("  " + "".join("#" if height >= y else "." for height in heights))


for seed in (1, 2, 1):
    print(f"seed {seed}:")
    draw(hills(seed))

print("\nA stone falls from 6 blocks above the ground, and you look 10 times per second:")
height, speed = 6.0, 0.0
while height > 0:
    speed = max(speed - 22 * 0.1, -20)
    step = speed * 0.1
    print(f"  height {height:.2f}   speed {speed:.1f}   step {step:.2f}")
    height += step
print(f"  height {height:.2f}: that's IN the ground. The last step was too long.")
