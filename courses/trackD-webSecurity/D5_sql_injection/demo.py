"""Demo for D5: a phone list. Each page shows the SQL that it sends to the database.

Start it in the folder trackD-webSecurity:  py web_lab.py D5 demo
"""
import html

from web_lab import Request, open_database, query

DB = open_database("""
CREATE TABLE people (name TEXT, team TEXT, phone TEXT, secret INTEGER);
INSERT INTO people VALUES
    ('Ada', 'sales', '4711', 0), ('Ben', 'sales', '4712', 0), ('Cleo', 'desk', '4713', 0),
    ('The boss at home', 'board', '555-0100', 1);
""")

FORM = """<h1>Phone list</h1>
<form action="/glued"><p>Team: <input name="team"> <button>Search (glued)</button></p></form>
<form action="/safe"><p>Team: <input name="team"> <button>Search (with ?)</button></p></form>
"""


def show(sql: str, rows: list[dict]) -> str:
    page = FORM + f"<p>The database gets: <code>{html.escape(sql)}</code></p>\n<ul>\n"
    for row in rows:
        page += f"<li>{row['name']}: {row['phone']}</li>\n"
    return page + "</ul>\n"


def home(request: Request) -> str:
    return FORM


def glued(request: Request) -> str:
    """The text goes into the middle of the command."""
    team = request["query"].get("team", "")
    sql = f"SELECT name, phone FROM people WHERE secret = 0 AND team = '{team}'"
    return show(sql, query(DB, sql))


def safe(request: Request) -> str:
    """The command has a ? in it. The text travels separately."""
    team = request["query"].get("team", "")
    sql = "SELECT name, phone FROM people WHERE secret = 0 AND team = ?"
    return show(sql, query(DB, sql, [team]))


ROUTES = {
    "GET /": home,
    "GET /glued": glued,
    "GET /safe": safe,
}
