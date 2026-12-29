"""5t: guided practice. Write down what the debugger shows you in demo.py.

The solved version.
"""

# Open demo.py, put a breakpoint on the line   total += points(minutes)   and start it with F5.
# Continue with F5 from stop to stop. The arrow marks the line that runs NEXT.

# Step 1: the SECOND stop. What are minutes and total?
SECOND_MINUTES = 75
SECOND_TOTAL = 0

# Step 2: go on to the FOURTH stop. What's total now?
FOURTH_TOTAL = 4

# Step 3: at the fourth stop, step into points (F11). Which function stands directly under points in the CALL STACK?
# Write its name in quotes.
UNDER_POINTS = "score"


# ---------- Don't change anything below this line: it checks your steps ----------
results = []


def check(step: int, task: str, right: bool, hint: str) -> None:
    results.append(right)
    print(f"[ok]      step {step}: {task}" if right else f"[not yet] step {step}: {task}\n          hint: {hint}")


WAITS = [10, 75, 30, 61]
POINTS = [0, 3, 1, 3]
check(1, "the second stop", [SECOND_MINUTES, SECOND_TOTAL] == [WAITS[1], sum(POINTS[:1])], "read both values in the VARIABLES panel. The marked line hasn't run yet")
check(2, "the fourth stop", FOURTH_TOTAL == sum(POINTS[:3]), "press F5 two more times, and read total again")
check(3, "the call stack", UNDER_POINTS == "score", "the function that called points. Write it without (), in quotes")

if all(results):
    print("All done.")
else:
    print(f"{results.count(True)} of {len(results)} steps are right.")
