"""5h, guided practice: the finished version. What to do with an email?"""

known_sender = False
has_link = True
size_mb = 3

# Step 1: a mail from an unknown sender WITH a link is suspicious. Both have to be true
suspicious = not known_sender and has_link

# Step 2: the strictest rule comes first. If it's suspicious, the action is   report
if suspicious:
    action = "report"
# Step 3: otherwise, if it's bigger than 25 MB, the action is   ask
elif size_mb > 25:
    action = "ask"
# Step 4: and in every other case, it's   open
else:
    action = "open"

print(f"What to do: {action}")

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
    (lambda: run_again()[1]["suspicious"] is True and run_again(known_sender=True)[1]["suspicious"] is False and run_again(has_link=False)[1]["suspicious"] is False, 'not known_sender, then   and   , then has_link'),
    (lambda: printed(size_mb=99) == ["What to do: report"], 'the variable from step 1 is True or False already. Nothing else is needed'),
    (lambda: printed(known_sender=True, size_mb=26)[-1] == "What to do: ask", 'bigger than 25: a comparison with size_mb'),
    (lambda: printed(known_sender=True, size_mb=25)[-1] == "What to do: open", 'a text in quotes. And 25 MB is still fine'),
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
