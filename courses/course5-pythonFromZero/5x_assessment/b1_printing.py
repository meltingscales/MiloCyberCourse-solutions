"""5x, version B, part 1: reference solution."""

jobs = []
while True:
    text = input("Pages: ").strip().lower()
    if text == "stop":
        break
    try:
        jobs.append(int(text))
    except ValueError:
        print("not a number")

if len(jobs) == 0:
    print("nothing printed")
else:
    big = 0
    for pages in jobs:
        if pages >= 20:
            big += 1
    print("jobs:", len(jobs))
    print("pages:", sum(jobs))
    print("smallest:", min(jobs))
    print("big jobs:", round(big / len(jobs) * 100, 1), "percent")
