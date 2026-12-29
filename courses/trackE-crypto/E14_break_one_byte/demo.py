"""Demo for E14: try every key, and let a simple score find the text."""

encrypted = bytes.fromhex("3620332c612c282d2a6d61736122343132")
common = b" etaoinshrdlu"

results = []
for key in range(256):
    text = []
    points = 0
    for byte in encrypted:
        letter = byte ^ key
        text.append(letter)
        if letter in common:
            points += 1
        elif letter < 32 or letter > 126:
            points -= 10
    results.append((points, key, bytes(text)))

results.sort(reverse=True)       # the most points first
for points, key, text in results[:5]:
    print(f"{points:4} points   key {key:3}   {text}")
points, key, text = results[-1]
print(f"{points:4} points   key {key:3}   {text}")
