"""5d: reference solution."""
minutes = 500
tickets = 40
rate = 21.5

print(f"Working time: {minutes // 60} h {minutes % 60} min")
print(f"Per ticket: {minutes / tickets:.1f} min")
print(f"Pay: {minutes / 60 * rate:.2f}")
