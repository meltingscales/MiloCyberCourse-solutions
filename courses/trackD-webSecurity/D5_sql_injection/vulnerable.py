"""D5: a help desk with tips and tricks, and holes. It's your target: don't repair this file, but fixed.py.

Start it in the folder trackD-webSecurity:  py web_lab.py D5 vulnerable
Your account: kim, password tulip-7      The terminal shows every SQL command
"""
from web_lab import Answer, Request, error, log_in, log_out, open_database, query

DB = open_database("""
CREATE TABLE users (name TEXT, password TEXT);
INSERT INTO users VALUES ('admin', '9-owls-on-a-roof'), ('kim', 'tulip-7'), ('o''neil', 'green-door-4');
CREATE TABLE articles (id INTEGER, title TEXT, body TEXT, public INTEGER);
INSERT INTO articles VALUES
    (1, 'The printer prints nothing', 'Is there paper in it? Then turn it off and on.', 1),
    (2, 'Word or PDF: which one do I send?', 'PDF, if nobody has to change it.', 1),
    (3, 'Excel: select all cells', 'Press Ctrl+A.', 1),
    (4, 'Password of the Wi-Fi for guests', 'blue-whale-88', 0),
    (5, 'What is new in O''Neil''s update', 'Buttons are bigger -- and menus are shorter.', 1),
    (6, 'Laptops that will be replaced', 'All of them older than five years.', 0);
""")


def home(request: Request) -> str:
    name = request["session"].get("user")
    page = "<h1>Help desk</h1>\n"
    if name is None:
        page += """<form method="post" action="/login">
<p>Name: <input name="name"> Password: <input name="password" type="password"> <button>Log in</button></p>
</form>
"""
    else:
        page += f"<p>You're logged in as {name}</p>\n"
    return page + '<form action="/search"><p>Search: <input name="text"> <button>Search</button></p></form>\n'


def login(request: Request) -> Answer:
    name = request["form"].get("name", "")
    password = request["form"].get("password", "")
    sql = f"SELECT name FROM users WHERE name = '{name}' AND password = '{password}'"
    print("SQL:", sql)
    rows = query(DB, sql)
    if rows == []:
        return error(401, "Wrong name or password")
    return log_in(rows[0]["name"])


def search(request: Request) -> str:
    """The titles of the public articles with this text in them."""
    text = request["query"].get("text", "")
    sql = f"SELECT id, title FROM articles WHERE public = 1 AND title LIKE '%{text}%' ORDER BY id"
    print("SQL:", sql)
    rows = query(DB, sql)
    page = f"<h1>{len(rows)} found</h1>\n<ul>\n"
    for row in rows:
        page += f'<li><a href="/article?id={row["id"]}">{row["title"]}</a></li>\n'
    return page + "</ul>\n"


def article(request: Request) -> str | Answer:
    """One public article."""
    number = request["query"].get("id", "")
    sql = f"SELECT title, body FROM articles WHERE public = 1 AND id = {number}"
    print("SQL:", sql)
    rows = query(DB, sql)
    if rows == []:
        return error(404, "No such article")
    return f"<h1>{rows[0]['title']}</h1>\n<p>{rows[0]['body']}</p>\n"


ROUTES = {
    "GET /": home,
    "POST /login": login,
    "POST /logout": log_out,
    "GET /search": search,
    "GET /article": article,
}
