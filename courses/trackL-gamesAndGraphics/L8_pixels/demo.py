"""Demo for L8: a picture made of letters, a trap with lists, and the bytes of a number."""

# a picture is a list of rows. Here, a "color" is only a letter, so that you can see it in the terminal
picture = [
    list("......"),
    list("..##.."),
    list(".####."),
]
picture[0][5] = "*"          # row 0, column 5: the row comes first
for row in picture:
    print("".join(row))
print("rows:", len(picture), " columns:", len(picture[0]))

print()
print("Three rows that are really one:")
row = ["."] * 6
wrong = [row, row, row]
wrong[0][5] = "*"            # one star ...
for line in wrong:
    print("".join(line))     # ... and it's in all three

print()
print("A walk from x = 10 to x = 22, in 4 steps:")
for i in range(4 + 1):
    print(f"  step {i}: {i / 4:.0%} of the way, x = {10 + (22 - 10) * i / 4}")

print()
print("The same number as bytes in a file:")
for number in (7, 300, 70000):
    print(f"  {number:>6} ->", list(number.to_bytes(4, "little")))
