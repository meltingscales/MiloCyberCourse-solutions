line = input("Size of each mail in MB, with spaces between them? ")
total = 0
big = 0
number = 0
for text in line.split():
    size = int(text)
    number += 1
    total += size
    if size > 10:
        big += 1
        print(f"Mail {number} is big: {size} MB")

print(f"{number} mails, {total} MB, {big} of them big")
print(f"Average: {total / number:.1f} MB")

for week in range(1, 4):
    print(f"After week {week}: {total * week} MB")
