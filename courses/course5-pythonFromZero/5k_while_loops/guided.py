"""5k, guided practice: the finished version. A worm, and a question that doesn't give up."""

infected = 1
limit = 1000

# Step 1: go on as long as infected is smaller than limit
hours = 0
while infected < limit:
    infected = infected * 2
    # Step 2: count the hours. (Look at 5c or 5j if you don't know how)
    hours += 1
print(f"{infected} computers after {hours} hours")

# Step 3: ask until somebody types a color from the list. When it's in the list, leave the loop
colors = ["red", "green", "blue"]
while True:
    color = input("Red, green or blue? ").strip().lower()
    if color in colors:
        break
    # Step 4: tell people what's wrong. This text should be:   Not in the list.
    print("Not in the list.")
print(f"You chose {color}.")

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
    (lambda: run_again(["red"])[1]["infected"] == 1024 and run_again(["red"], limit=9)[1]["infected"] == 16, 'infected < limit'),
    (lambda: run_again(["red"])[1]["hours"] == 10 and run_again(["red"], limit=1)[1]["hours"] == 0, 'hours += 1   and it belongs to the loop, so 4 spaces'),
    (lambda: printed("Pink", "gray", "Blue")[-1] == "You chose blue." and len(printed("red")) == 2, 'the word is break. And take the other break out, the one at the end of the loop'),
    (lambda: printed("pink", "red")[1] == "Not in the list.", 'a text in quotes, with the dot'),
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
