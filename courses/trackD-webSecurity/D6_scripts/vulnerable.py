"""D6: the lost and found of a school, with holes. It's your target: don't repair this file, but fixed.py.

Start it in the folder trackD-webSecurity:  py web_lab.py D6 vulnerable
"""
from web_lab import Answer, Request, answer, redirect

ITEMS = [
    {"name": "Ada", "text": "Found: a blue umbrella, at the bus stop"},
    {"name": "Ben", "text": "Lost: my keys, with a small bear on them"},
]


def page(body: str) -> Answer:
    """Every page of this app goes through here."""
    return answer(body)


def show_items(items: list[dict[str, str]]) -> str:
    body = "<ul>\n"
    for item in items:
        body += f"<li><b>{item['name']}</b>: {item['text']}</li>\n"
    return body + "</ul>\n"


def home(request: Request) -> Answer:
    body = """<h1>Lost and found</h1>
<form action="/search"><p><input name="q"> <button>Search</button></p></form>
"""
    body += show_items(ITEMS)
    return page(body + """<form method="post" action="/add">
<p>Your name: <input name="name"> Message: <input name="text" size="50"> <button>Add</button></p>
</form>
""")


def add(request: Request) -> Answer:
    ITEMS.append({"name": request["form"].get("name", ""), "text": request["form"].get("text", "")})
    return redirect("/")


def search(request: Request) -> Answer:
    """The search box still has the word in it that you looked for."""
    q = request["query"].get("q", "")
    found = []
    for item in ITEMS:
        if q.lower() in item["text"].lower():
            found.append(item)
    return page(f"""<h1>{len(found)} found</h1>
<form action="/search"><p><input name="q" value="{q}"> <button>Search</button></p></form>
""" + show_items(found))


ROUTES = {
    "GET /": home,
    "POST /add": add,
    "GET /search": search,
}
