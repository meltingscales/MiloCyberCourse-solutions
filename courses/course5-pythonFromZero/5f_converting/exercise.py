"""5f: reference solution."""
hours = float(input("Hours? "))
price = int(input("Price of one hour? "))
number = int(input("Number of the invoice? "))
print(f"Invoice {number}: {hours * price:.2f}")
print(f"Next invoice: {number + 1}")
