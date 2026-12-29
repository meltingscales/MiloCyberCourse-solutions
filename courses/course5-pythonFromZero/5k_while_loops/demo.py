total = 0
while True:
    answer = input("Amount (or done)? ").strip().lower()
    if answer == "done":
        break
    total += float(answer)
    print(f"So far: {total:.2f}")
print(f"Total: {total:.2f}")

months = 0
saved = 0
while saved < total:
    saved += 100
    months += 1
print(f"With 100 per month, you have it after {months} months.")
