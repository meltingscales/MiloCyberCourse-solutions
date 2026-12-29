"""5l: reference solution."""
ITEMS = ["Read the new alerts", "Look at the open tickets", "Check the backups"]


def print_title():
    print("=" * 15)
    print("SHIFT CHECKLIST")
    print("=" * 15)


def print_items():
    number = 1
    for item in ITEMS:
        print(f"{number}. {item}")
        number += 1


def print_checklist():
    print_title()
    print_items()


print("Morning")
print_checklist()
print("Evening")
print_checklist()
