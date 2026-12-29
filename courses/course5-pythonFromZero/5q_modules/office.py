"""A small module: the demo and the guided practice import it."""

COMPANY = "Example Office"


def badge_text(name: str) -> str:
    return f"VISITOR {name}"


if __name__ == "__main__":
    print("You started office.py itself. A quick test:")
    print(badge_text("test"))
