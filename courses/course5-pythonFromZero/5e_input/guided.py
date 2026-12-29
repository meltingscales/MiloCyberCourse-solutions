"""5e, guided practice: the finished version. A form for a visitor's badge."""

# Step 1: ask   Your name?   and store the answer under   visitor
visitor = input("Your name? ")

# Step 2: the same text without the spaces at both ends
clean = visitor.strip()

# Step 3: ask for the company, and store it in capitals and without spaces at the ends
company = input("Your company? ")
company = company.strip().upper()

# Step 4: show both, like this:   Badge for Ada (ACME)      (the clean name)
print(f"Badge for {clean} ({company})")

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
    (lambda: run_again(["  ada ", "x"])[1]["visitor"] == "  ada ", 'input("Your name? "), and nothing around it'),
    (lambda: run_again(["  ada ", "x"])[1]["clean"] == "ada", 'visitor.strip(), with the brackets at the end'),
    (lambda: run_again(["ada", " Acme inc "])[1]["company"] == "ACME INC", 'two methods, one behind the other, each with a dot and ()'),
    (lambda: printed(" Ada", "acme")[-1] == "Badge for Ada (ACME)", 'an f-string with {clean} and {company}. The round brackets around the company are part of the text'),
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
