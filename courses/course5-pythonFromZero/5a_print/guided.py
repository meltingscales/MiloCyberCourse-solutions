"""5a, guided practice: the finished version. A sign for the door of the server room."""

# Step 1: the first line of the sign should be:   Server room
print("Server room")

# Step 2: the second line should be:   Temperature: 19
print("Temperature:", 19)

# Step 3: somebody left a test here. Switch it off with a # in front (don't delete it)
# print("testing, testing")

# Step 4: write a whole line yourself. It should print:   Don't touch the red cable
print("Don't touch the red cable")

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
    (lambda: printed()[0] == "Server room", 'the text goes between quotes: print("..."). Look at the capital letter too'),
    (lambda: "Temperature: 19" in printed(), 'a number needs no quotes. The space comes from the comma'),
    (lambda: "testing, testing" not in printed(), 'put a # at the very start of that line'),
    (lambda: printed()[-1] == "Don't touch the red cable", "there's an apostrophe in the text, so put double quotes around it"),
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
