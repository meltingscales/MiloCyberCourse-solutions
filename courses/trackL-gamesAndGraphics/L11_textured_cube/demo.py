"""Demo for L11: mix two values, first evenly, then with depth. A road with a sign every 10 meters."""

print("Between two towns: 4 degrees in the first one, 12 in the second.")
for part in (0, 0.25, 0.5, 1):
    first, second = 1 - part, part          # two weights, which make 1 together
    print(f"  {part:.0%} of the way: {first} * 4 + {second} * 12 = {first * 4 + second * 12}")

print()
print("A road starts 2 m away from you and ends 10 m away. You look at the middle of its picture on the screen.")
near, far = 2, 10
weights = (0.5, 0.5)
print("  quick: ", weights[0] * near + weights[1] * far, "m away")
smaller = (weights[0] / near, weights[1] / far)
together = smaller[0] + smaller[1]
right = (smaller[0] / together, smaller[1] / together)
print(f"  weights divided by the depth: {smaller[0]:.2f} and {smaller[1]:.2f}, together {together:.2f}")
print(f"  so that they make 1 again:    {right[0]:.2f} and {right[1]:.2f}")
print(f"  right:  {right[0] * near + right[1] * far:.2f} m away")

print()
print("Check: something at the height of 1 m, seen through a screen that enlarges 100 times:")
for away in (2, 10, 6, 3.33):
    print(f"  {away} m away: {100 * 1 / away:.0f} pixels")
print("  The middle between 50 and 10 pixels is 30. That's the place at 3.33 m, not the one at 6 m.")
