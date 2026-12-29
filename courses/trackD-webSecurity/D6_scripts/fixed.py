"""D6, part 2: repair the lost and found.

    1. Escape every text of a visitor where it goes into a page: the name and the text of an item, and the search word.
       A visitor who writes  Tom & Jerry <3  sees exactly that on the page.
    2. page() sends one more header with every page. Its name is Content-Security-Policy, and its text is  default-src 'self'
       (with those single quotes). Look at answer() in web_lab.py, or at the lesson, for how to send a header.

Try it:  py web_lab.py D6 fixed      And your attack on it:  py web_lab.py D6 attack fixed
"""
import html

from web_lab import Answer, Request, answer, redirect

ITEMS = [
    {"name": "Ada", "text": "Found: a blue umbrella, at the bus stop"},
    {"name": "Ben", "text": "Lost: my keys, with a small bear on them"},
]


def page(body: str) -> Answer:
    """Every page of this app goes through here."""
    return answer(body, headers={"Content-Security-Policy": "default-src 'self'"})


def show_items(items: list[dict[str, str]]) -> str:
    body = "<ul>\n"
    for item in items:
        body += f"<li><b>{html.escape(item['name'])}</b>: {html.escape(item['text'])}</li>\n"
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
<form action="/search"><p><input name="q" value="{html.escape(q)}"> <button>Search</button></p></form>
""" + show_items(found))


ROUTES = {
    "GET /": home,
    "POST /add": add,
    "GET /search": search,
}
