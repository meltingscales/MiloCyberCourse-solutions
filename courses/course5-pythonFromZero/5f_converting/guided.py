"""5f, guided practice: the finished version. How long until the backup disk is full?"""

# Step 1: this answer is a text. Make a whole number out of it, under the name   disk
answer = input("Size of the disk in GB? ")
disk = int(answer)

# Step 2: ask and convert in one line. A backup can be 12.5 GB, so it needs decimals
backup = float(input("Size of one backup in GB? "))

# Step 3: how many full backups fit? Two slashes. (With a float, you get something like 40.0, so int(...) goes around it)
fit = int(disk // backup)

# Step 4: like this:   40 backups fit on 500 GB.
print(f"{fit} backups fit on {disk} GB.")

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
    (lambda: run_again(["500", "12.5"])[1]["disk"] == 500, 'int(answer)'),
    (lambda: run_again(["500", "12.5"])[1]["backup"] == 12.5, 'float( ... ) around the whole input(...). Count the brackets'),
    (lambda: run_again(["100", "30"])[1]["fit"] == 3, 'int(disk // backup)'),
    (lambda: printed("100", "33.3")[-1] == "3 backups fit on 100 GB.", 'an f-string with {fit} and {disk}'),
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
