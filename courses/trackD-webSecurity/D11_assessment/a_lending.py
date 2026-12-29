"""D11, part 1, version A: repair this app. A neighborhood shares its tools: a drill, a ladder, a saw.

It works, and it has FOUR holes, in four different functions. The other functions are fine. Find them, and repair them.

    * Everything that honest neighbors do keeps working, with the same pages.
    * When you refuse something, use one of these:
          error(401, "Log in first")       nobody is logged in
          error(403, "Not for you")        somebody is logged in, but may not have this
          error(404, "Not found")          there's nothing like that, or it isn't public
          error(400, "That doesn't work")  the input makes no sense
    * Only the neighbor who borrowed something sees the page of the loan.

Start it in the folder trackD-webSecurity:  py web_lab.py D11 a_lending      Accounts: kim with tulip-7, zoe with lemon-tree-5
"""
import html
from pathlib import Path

from web_lab import Answer, Request, answer, error, log_in, log_out, open_database, query, redirect

LEAFLETS = Path(__file__).resolve().parent / "a_files" / "leaflets"
PASSWORDS = {"kim": "tulip-7", "zoe": "lemon-tree-5"}
DB = open_database("""
CREATE TABLE tools (id INTEGER, name TEXT, shelf TEXT, private INTEGER);
INSERT INTO tools VALUES (1, 'Drill', 'A1', 0), (2, 'Ladder', 'B4', 0), (3, 'Saw', 'A2', 0), (4, 'Zoe''s own welder', 'garage of zoe', 1),
                         (5, 'Mason''s hammer', 'A3', 0);
""")
LOANS = {
    "71": {"who": "zoe", "tool": "Drill", "phone": "555-0171"},
    "72": {"who": "kim", "tool": "Saw", "phone": "555-0172"},
}
NOTES = [{"who": "zoe", "text": "The saw is sharp again."}]


def home(request: Request) -> str:
    name = request["session"].get("user")
    page = "<h1>Tools for everybody</h1>\n"
    if name is None:
        page += """<form method="post" action="/login">
<p>Name: <input name="name"> Password: <input name="password" type="password"> <button>Log in</button></p>
</form>
"""
    else:
        page += f"<p>Hello, {name}</p>\n<ul>\n"
        for number in LOANS:
            if LOANS[number]["who"] == name:
                page += f'<li><a href="/loan?id={number}">Your loan {number}</a></li>\n'
        page += '</ul>\n<form method="post" action="/note"><p>Note: <input name="text"> <button>Write</button></p></form>\n'
    page += '<form action="/search"><p>Tool: <input name="text"> <button>Search</button></p></form>\n<h2>Notes</h2>\n'
    for note in NOTES:
        page += f"<p>{html.escape(note['who'])}: {html.escape(note['text'])}</p>\n"
    return page


def login(request: Request) -> Answer:
    name = request["form"].get("name", "")
    if name not in PASSWORDS or PASSWORDS[name] != request["form"].get("password", ""):
        return error(401, "Wrong name or password")
    return log_in(name)


def write_note(request: Request) -> Answer:
    name = request["session"].get("user")
    if name is None:
        return error(401, "Log in first")
    NOTES.append({"who": name, "text": request["form"].get("text", "")})
    return redirect("/")


def search(request: Request) -> str:
    text = request["query"].get("text", "")
    rows = query(DB, "SELECT id, name, shelf FROM tools WHERE private = 0 AND name LIKE ? ORDER BY id", ["%" + text + "%"])
    page = f"<h1>Search: {html.escape(text)}</h1>\n<ul>\n"
    for row in rows:
        page += f'<li><a href="/tool?id={row["id"]}">{html.escape(row["name"])}</a>, shelf {row["shelf"]}</li>\n'
    return page + "</ul>\n"


def tool(request: Request) -> str | Answer:
    rows = query(DB, "SELECT name, shelf FROM tools WHERE private = 0 AND id = ?", [request["query"].get("id", "")])
    if rows == []:
        return error(404, "Not found")
    return f"<h1>{html.escape(rows[0]['name'])}</h1>\n<p>Shelf {rows[0]['shelf']}</p>\n<p><a href=\"/leaflet?file=drill.txt\">A leaflet</a></p>\n"


def loan(request: Request) -> str | Answer:
    if request["session"].get("user") is None:
        return error(401, "Log in first")
    found = LOANS.get(request["query"].get("id", ""))
    if found is None:
        return error(404, "Not found")
    if found["who"] != request["session"]["user"]:
        return error(403, "Not for you")
    return f"<h1>{found['tool']}</h1>\n<p>Borrowed by {found['who']}, phone {found['phone']}</p>\n"


def leaflet(request: Request) -> Answer:
    path = (LEAFLETS / request["query"].get("file", "")).resolve()
    if not path.is_relative_to(LEAFLETS) or not path.is_file():
        return error(404, "Not found")
    return answer(path.read_text(encoding="utf-8"), headers={"Content-Type": "text/plain; charset=utf-8"})


ROUTES = {
    "GET /": home,
    "POST /login": login,
    "POST /logout": log_out,
    "POST /note": write_note,
    "GET /search": search,
    "GET /tool": tool,
    "GET /loan": loan,
    "GET /leaflet": leaflet,
}
