"""9a guided practice: what did the printers use? Fill in the three functions, then run it:  py guided.py

`rows` looks like what csv.DictReader gives you: a list of dictionaries, and every value is text.
Each line at the end says ok, not yet or todo. To start over, undo with Ctrl+Z.
"""
import statistics

ROWS = [
    {"printer": "office", "pages": "120"},
    {"printer": "workshop", "pages": "15"},
    {"printer": "shop", "pages": "60"},
    {"printer": "reception", "pages": "25"},
]


def pages(rows):
    """A list with the pages of every row, as whole numbers: [120, 15, 60, 25]"""
    return [int(row["pages"]) for row in rows]


def middle(rows):
    """The median of the pages. Use pages(rows) from above."""
    return statistics.median(pages(rows))


def busy(rows, limit):
    """The names of the printers with MORE than `limit` pages, in the order of the table."""
    return [row["printer"] for row in rows if int(row["pages"]) > limit]


# ---------------- the checks: nothing to change below this line ----------------
def check(name, call, expected):
    try:
        got = call()
    except NotImplementedError:
        print(f"todo     {name}")
    except Exception as error:
        print(f"not yet  {name}: Python says {type(error).__name__}: {error}")
    else:
        print(f"ok       {name}" if got == expected else f"not yet  {name}: expected {expected!r}, got {got!r}")


if __name__ == "__main__":
    check("pages", lambda: pages(ROWS), [120, 15, 60, 25])
    check("middle", lambda: middle(ROWS), 42.5)
    check("busy, more than 50", lambda: busy(ROWS, 50), ["office", "shop"])
    check("busy, more than 60", lambda: busy(ROWS, 60), ["office"])
