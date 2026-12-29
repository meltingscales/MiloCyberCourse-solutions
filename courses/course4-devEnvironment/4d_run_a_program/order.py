# What does the order cost? The name of the customer is in the file customer.txt.
boxes = 45
price = 12
customer = open("customer.txt", encoding="utf-8").read().strip()
print("Customer:", customer)
print("Boxes:", boxes)
print("Total:", boxes * price)
