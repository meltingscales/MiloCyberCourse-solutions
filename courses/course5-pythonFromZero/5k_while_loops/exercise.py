"""5k: reference solution."""
secret = "tulip"
limit = 3

left = limit
inside = False
while left > 0 and not inside:
    if input("Password? ") == secret:
        inside = True
    else:
        left -= 1
        print(f"Wrong. {left} left.")

if inside:
    print("Welcome.")
else:
    print("Locked.")
