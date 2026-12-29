"""5i, guided practice: the finished version. The tickets on somebody's desk."""

tickets = ["printer", "password", "mouse"]
new = "virus"

# Step 1: the first ticket. Which index does it have?
first = tickets[0]

# Step 2: put the new ticket at the end of the list
tickets.append(new)

# Step 3: how many tickets are there now?
count = len(tickets)

# Step 4: a virus can't wait. Is it in the list? (a question with   in)
urgent = "virus" in tickets

print(f"{count} tickets, first: {first}, last: {tickets[-1]}, urgent: {urgent}")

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
    (lambda: run_again()[1]["first"] == "printer" and run_again(tickets=["x", "y"])[1]["first"] == "x", 'the name of the list, and the index in square brackets. Python starts at 0'),
    (lambda: run_again()[1]["tickets"] == ["printer", "password", "mouse", "virus"], 'tickets.append(new)'),
    (lambda: run_again()[1]["count"] == 4 and run_again(tickets=["x"])[1]["count"] == 2, 'len(tickets)'),
    (lambda: run_again()[1]["urgent"] is True and run_again(new="keyboard")[1]["urgent"] is False, '"virus" in tickets'),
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
