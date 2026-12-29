"""Demo for 5q: borrow functions from modules."""
import random
from datetime import date

import office

# 1. A module that comes with Python
opened = date.fromisoformat("2026-03-02")
closed = date.fromisoformat("2026-03-20")
print("The ticket was open for", (closed - opened).days, "days")

# 2. Random numbers that you can repeat
rng = random.Random(2026)
print("dice:", rng.randint(1, 6), rng.randint(1, 6), rng.randint(1, 6))
print("who makes the coffee:", rng.choice(["ada", "ben", "kim"]))

# 3. A module of your own: office.py, next to this file
print(office.COMPANY)
print(office.badge_text("Milo"))
print("My own name is", __name__)
