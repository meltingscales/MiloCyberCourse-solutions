"""Demo for C6h: what will the colleague eat today? Count what usually comes after what."""

lunches = ["soup", "pizza", "salad", "soup", "pizza", "soup", "pizza", "salad", "salad", "soup"]


def followers(history: list[str]) -> dict[str, dict[str, int]]:
    """{a lunch: {what came the day after: how often}}"""
    table = {}
    for i in range(len(history) - 1):
        today, tomorrow = history[i], history[i + 1]
        counts = table.setdefault(today, {})
        counts[tomorrow] = counts.get(tomorrow, 0) + 1
    return table


table = followers(lunches)
for lunch, counts in table.items():
    print(f"after {lunch}: {counts}")

last = lunches[-1]
counts = table[last]
print("yesterday it was", last, "so today I guess", max(counts, key=counts.get))
print("the last three days as a key:", tuple(lunches[-3:]))
