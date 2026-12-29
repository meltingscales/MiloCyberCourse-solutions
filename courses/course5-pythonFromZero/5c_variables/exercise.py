"""5c: reference solution."""
user = "kim"
address = "192.0.2.15"
failed = 4

print(f"{user} failed {failed} times from {address}.")
failed = failed + 1
print(f"Now it's {failed} times, and that took {failed * 3} seconds.")
