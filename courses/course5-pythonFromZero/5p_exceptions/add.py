"""5p: basic addition program.

Read two whole numbers from stdin (one per input() call) and print their sum.
The LAST line printed must be exactly:   Sum: <a + b>

    First number: 2
    Second number: 40
    Sum: 42

If either input is not a whole number, the last line must be exactly:   Error: not a number
(hint: int("abc") raises ValueError)

Test it yourself:  py add.py
"""
try:
    a = int(input("First number: "))
    b = int(input("Second number: "))
except ValueError:
    print("Error: not a number")
else:
    print(f"Sum: {a + b}")
