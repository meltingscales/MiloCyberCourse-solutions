"""Demo for 5n: look things up, and count them."""

ports = {"ssh": 22, "http": 80}
print("ssh uses port", ports["ssh"])

ports["https"] = 443
print(ports)

print("telnet" in ports)
print(ports.get("telnet", "not in the list"))

# Count: how often does each sender appear?
senders = ["shop", "bank", "shop", "friend", "shop", "bank"]
counts = {}
for sender in senders:
    counts[sender] = counts.get(sender, 0) + 1
    print(sender, "->", counts)

for sender in sorted(counts):
    print(f"{sender}: {counts[sender]}")
