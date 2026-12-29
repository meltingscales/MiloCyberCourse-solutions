"""Demo for 5l: a function is written once, and called as often as you like."""


def print_line():
    print("-" * 30)


def print_help():
    """Say where to get help."""
    print("Something strange? Tell the help desk.")
    print("Phone 4711, or help@example.com")


def print_notice():
    print_line()
    print_help()
    print_line()


print("The program starts here.")
print_notice()
print("Some other work ...")
print_notice()
print("The end.")
