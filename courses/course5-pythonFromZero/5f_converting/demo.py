seats = int(input("How many people need a licence? "))
price = float(input("Price for one, per month? "))

per_month = seats * price
print(f"That's {per_month:.2f} per month, and {per_month * 12:.2f} per year.")
print(f"One more person makes {seats + 1}.")
