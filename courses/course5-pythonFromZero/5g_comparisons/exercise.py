"""5g: reference solution."""
password = input("New password? ")
again = input("Once more? ")
print(f"Long enough: {len(password) >= 12}")
print(f"Has capitals: {password != password.lower()}")
print(f"Typed the same twice: {password == again}")
