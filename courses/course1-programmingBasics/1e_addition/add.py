"""1e: reference solution."""
try:
    a = int(input("First number: "))
    b = int(input("Second number: "))
except ValueError:
    print("Error: not a number")
else:
    print(f"Sum: {a + b}")
