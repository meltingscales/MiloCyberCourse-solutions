"""5h: reference solution."""
failed = int(input("Failed logins? "))
is_admin = input("Admin account (yes/no)? ").strip().lower() == "yes"

if failed >= 10:
    print("LOCK")
elif failed >= 5 or (is_admin and failed >= 3):
    print("ALERT")
else:
    print("OK")
