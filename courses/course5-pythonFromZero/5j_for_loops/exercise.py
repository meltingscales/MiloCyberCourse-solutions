"""5j: reference solution."""
day = 0
total = 0
many = 0
for text in input("Failed logins per day? ").split():
    failed = int(text)
    day += 1
    total += failed
    if failed >= 5:
        many += 1
    print(f"Day {day}: {failed}")
print(f"Total: {total}")
print(f"Days with 5 or more: {many}")
print(f"Average: {total / day:.1f}")
