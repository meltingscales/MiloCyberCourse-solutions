"""Demo for L10: the hand of a clock (cos and sin), and a row of lamp posts (perspective)."""
import math

print("A hand of length 10 turns. How far to the right is its tip, how far up?")
for angle in (0, 30, 45, 90, 135, 180):
    right = 10 * math.cos(math.radians(angle))
    up = 10 * math.sin(math.radians(angle))
    print(f"  {angle:>3} degrees: right {right:6.2f}   up {up:6.2f}")

print()
print("Without math.radians, Python thinks of another unit:")
print(f"  math.sin(90) = {math.sin(90):.3f}   math.sin(math.radians(90)) = {math.sin(math.radians(90)):.3f}")

print()
print("Lamp posts, each 4 meters high. On the screen:")
for away in (2, 4, 8, 16):
    pixels = round(100 * 4 / away)
    print(f"  {away:>2} m away: {pixels:>3} pixels  " + "#" * (pixels // 5))
