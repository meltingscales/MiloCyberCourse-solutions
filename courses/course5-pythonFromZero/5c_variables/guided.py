"""5c, guided practice: the finished version. A printer that needs paper."""

printer = "Floor2"
sheets = 80

# Step 1: make a variable with the name   room   and the text   Mail room   in it
room = "Mail room"

# Step 2: use the variable printer (its name, no quotes), so that you see:   Printer: Floor2
print("Printer:", printer)

# Step 3: somebody adds 500 sheets. Give sheets its new value: the old one plus 500
sheets = sheets + 500

# Step 4: an f-string, so that you see:   Floor2 has 580 sheets.
print(f"{printer} has {sheets} sheets.")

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
    (lambda: run_again()[1]["room"] == "Mail room", 'room = and then the text in quotes'),
    (lambda: printed()[0] == "Printer: Floor2" and printed(printer="Attic")[0] == "Printer: Attic", 'write the name of the variable, without quotes'),
    (lambda: run_again()[1]["sheets"] == 580 and run_again(sheets=5)[1]["sheets"] == 505, 'on the right side: sheets, a plus, and 500'),
    (lambda: printed()[-1] == "Floor2 has 580 sheets." and printed(printer="Attic", sheets=1)[-1] == "Attic has 501 sheets.", "an f in front of the quotes, and { } around both names. Don't forget the dot"),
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
