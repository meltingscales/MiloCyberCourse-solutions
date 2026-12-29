"""Demo for L12: how much does a wall look at the lamp? And a ball made of letters."""
import math

print("A lamp shines from the right. How much light does a wall get that looks ...")
for name, angle in (("to the lamp", 0), ("a bit past it", 30), ("half past it", 60), ("to the side", 90), ("away from it", 180)):
    wall = (math.cos(math.radians(angle)), math.sin(math.radians(angle)))
    lamp = (1, 0)
    print(f"  {name:<14} {wall[0] * lamp[0] + wall[1] * lamp[1]:6.2f}")

print()
SIGNS = " .:-=+*#%@"                       # from dark to light
RADIUS = 8
for row in range(-RADIUS, RADIUS + 1):
    line = ""
    for column in range(-2 * RADIUS, 2 * RADIUS + 1):
        x, y = column / 2 / RADIUS, -row / RADIUS      # letters are twice as high as wide
        rest = 1 - x * x - y * y
        if rest < 0:
            line = line + " "               # beside the ball
        else:
            z = math.sqrt(rest)             # how far this place comes towards you
            light = max(-0.5 * x + 0.6 * y + 0.62 * z, 0)
            line = line + SIGNS[min(int(light * 10), 9)]
    print(line.rstrip())
