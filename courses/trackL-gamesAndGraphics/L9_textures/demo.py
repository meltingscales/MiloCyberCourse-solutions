"""Demo for L9: a texture with only one row. u says where, and the texture never ends."""

strip = "RGBY"       # four pixels: red, green, blue, yellow

print("The same u, on a strip with 4 pixels and on one with 10:")
for u in (0.0, 0.3, 0.5, 0.99):
    print(f"  u = {u:<4}  pixel {int(u * 4)} of 4   pixel {int(u * 10)} of 10")

print()
print("20 places on the screen, and u goes from 0 to 2.5:")
line = ""
for place in range(20):
    u = place / 20 * 2.5
    line = line + strip[int(u % 1 * 4)]     # % 1 throws away the whole turns
print(" ", line)

print()
print("What % 1 does:")
for u in (0.25, 1.25, 7.25, -0.75):
    print(f"  {u:>5} % 1 = {u % 1}")

print()
print("A gray of 180, darker and lighter:")
for brightness in (0, 0.5, 1, 1.4, 2):
    print(f"  times {brightness:<3} = {int(180 * brightness):>3}   that fits into a color: {min(int(180 * brightness), 255)}")
