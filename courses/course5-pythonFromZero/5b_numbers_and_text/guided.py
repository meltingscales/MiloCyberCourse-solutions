"""5b, guided practice: the finished version. A label for a box of cables."""

# Step 1: a line of 16 stars. Use * to repeat one star:   "..." * number
print("*" * 16)

# Step 2: join the two texts with +, so that you see:   BOX-0815
print("BOX-" + "0815")

# Step 3: there are 12 cables of 1.5 meters. Let Python calculate how many meters that is
print("Meters of cable:", 12 * 1.5)

# Step 4: how many characters does this text have? Let Python count, with len(...)
print("Characters:", len("handle with care"))

# ===== Don't change anything below this line. It checks your work. =====
import contextlib, io, re


def run_again(typed=(), **changed):
    """Run the part above once more, with other values, and return the lines it printed and its variables."""
    code = open(__file__, encoding="utf-8").read().split("# ===== Don't")[0]
    for name, value in changed.items():
        code = re.sub(rf"(?m)^{name} = .*", lambda found: f"{name} = {value!r}", code, count=1)
    answers, seen = list(typed), io.StringIO()
    names = {"input": lambda question="": answers.pop(0)}
    with contextlib.redirect_stdout(seen):
        exec(code, names)
    return [line.rstrip() for line in seen.getvalue().splitlines()], names


def printed(*typed, **changed):
    return run_again(typed, **changed)[0]


steps = [
    (lambda: printed()[0] == "*" * 16, 'one star in quotes, then * and the number 16'),
    (lambda: printed()[1] == "BOX-0815", 'both parts are in quotes, with a + between them. Is the 0 still there?'),
    (lambda: printed()[2] == "Meters of cable: 18.0", "no quotes: it's a calculation. The decimal point is a point"),
    (lambda: printed()[3] == "Characters: 16", 'len("handle with care")'),
]

print()
done = 0
for number, (check, hint) in enumerate(steps, start=1):
    try:
        good = check()
    except Exception:
        good = False
    print(f"[ok]      step {number}" if good else f"[not yet] step {number}: {hint}")
    done += good
print("All done." if done == len(steps) else f"{done} of {len(steps)} steps are done. Change the file, save it (Ctrl+S), and run it again.")
