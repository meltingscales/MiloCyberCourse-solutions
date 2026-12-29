"""5g, guided practice: the finished version. Questions about a connection."""

port = 443
megabytes = 200

# Step 1: is the port 443? (two = signs)
is_https = port == 443

# Step 2: ports BELOW 1024 are for well-known services. Is this one of them?
well_known = port < 1024

# Step 3: 200 MB and more is a lot. Exactly 200 counts too
is_big = megabytes >= 200

# Step 4: is the port anything else than 22?
not_ssh = port != 22

print(f"https: {is_https}, well known: {well_known}, big: {is_big}, not ssh: {not_ssh}")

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
    (lambda: run_again()[1]["is_https"] is True and run_again(port=80)[1]["is_https"] is False, 'port == 443'),
    (lambda: run_again(port=1023)[1]["well_known"] is True and run_again(port=1024)[1]["well_known"] is False, "smaller than 1024, and 1024 itself doesn't count"),
    (lambda: run_again()[1]["is_big"] is True and run_again(megabytes=199)[1]["is_big"] is False, 'bigger or the same: >='),
    (lambda: run_again()[1]["not_ssh"] is True and run_again(port=22)[1]["not_ssh"] is False, '"is different from" is !='),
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
