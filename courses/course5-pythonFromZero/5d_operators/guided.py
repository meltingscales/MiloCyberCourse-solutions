"""5d, guided practice: the finished version. An order of security keys."""

keys = 50
per_pack = 12
price = 24.5

# Step 1: how many FULL packs do 50 keys make, with 12 in a pack? (use the variables)
packs = keys // per_pack

# Step 2: how many keys are left over, and come one by one?
single = keys % per_pack
print(f"{packs} packs and {single} single keys")

# Step 3: shipping is 9.90 for the whole order. Total = keys times price, plus 9.90
total = keys * price + 9.90

# Step 4: show the total with two decimals, so that you see:   Total: 1234.90
print(f"Total: {total:.2f}")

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
    (lambda: run_again()[1]["packs"] == 4 and run_again(keys=36)[1]["packs"] == 3, 'two slashes: //'),
    (lambda: run_again()[1]["single"] == 2 and run_again(keys=36)[1]["single"] == 0, 'the remainder: %'),
    (lambda: abs(run_again()[1]["total"] - 1234.9) < 0.001 and abs(run_again(keys=2, price=1.0)[1]["total"] - 11.9) < 0.001, 'keys * price + 9.90. A decimal point, not a comma'),
    (lambda: printed()[-1] == "Total: 1234.90" and printed(keys=2, price=1.0)[-1] == "Total: 11.90", 'f"Total: {total:.2f}"'),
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
