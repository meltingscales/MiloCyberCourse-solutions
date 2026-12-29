"""Demo for D4: who may see this loan? Start it in the folder trackD-webSecurity:  py web_lab.py D4 demo"""
from web_lab import Answer, Request, error, log_in

LOANS = {
    "11": {"reader": "ada", "book": "Birds of Europe"},
    "12": {"reader": "kim", "book": "Bread for beginners"},
    "13": {"reader": "ben", "book": "How to change your job"},
}


def home(request: Request) -> str:
    name = request["session"].get("user")
    if name is None:
        return '<h1>Library</h1>\n<form method="post" action="/login"><button>Log in as kim</button></form>\n'
    return f"""<h1>Hello, {name}</h1>
<p><a href="/loan?id=12">Your loan</a>, the forgetful way</p>
<p><a href="/loan2?id=12">Your loan</a>, the careful way</p>
"""


def login(request: Request) -> Answer:
    return log_in("kim")


def loan(request: Request) -> str | Answer:
    """Forgetful: it asks who you are, but not whether the loan is yours."""
    if request["session"].get("user") is None:
        return error(401, "Log in first")
    found = LOANS.get(request["query"].get("id", ""))
    if found is None:
        return error(404, "No such loan")
    return f"<h1>{found['book']}</h1>\n<p>Lent to {found['reader']}</p>\n"


def loan2(request: Request) -> str | Answer:
    """Careful: one more question."""
    name = request["session"].get("user")
    if name is None:
        return error(401, "Log in first")
    found = LOANS.get(request["query"].get("id", ""))
    if found is None:
        return error(404, "No such loan")
    if found["reader"] != name:
        return error(403, "This isn't your loan")
    return f"<h1>{found['book']}</h1>\n<p>Lent to {found['reader']}</p>\n"


ROUTES = {
    "GET /": home,
    "POST /login": login,
    "GET /loan": loan,
    "GET /loan2": loan2,
}
