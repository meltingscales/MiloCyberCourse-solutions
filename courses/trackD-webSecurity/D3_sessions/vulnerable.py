"""D3: the intranet of a small company, with holes. It's your target: don't repair this file, but fixed.py.

Start it in the folder trackD-webSecurity:  py web_lab.py D3 vulnerable --show      Your account: kim, password tulip-7
"""
from web_lab import Answer, Request, answer, error, redirect

# (Real apps never store passwords like this. D9 repairs that.)
USERS = {
    "vera": {"password": "9-owls-on-a-roof", "role": "manager"},
    "ben": {"password": "ben-likes-soup", "role": "staff"},
    "kim": {"password": "tulip-7", "role": "staff"},
}
SESSIONS = {}       # session id -> name


def new_session(name: str) -> str:
    """Make a session for this person, and give back its id."""
    session_id = str(1001 + len(SESSIONS))
    SESSIONS[session_id] = name
    return session_id


def home(request: Request) -> str:
    name = SESSIONS.get(request["cookies"].get("session", ""))
    if name is None:
        return '<h1>Intranet</h1>\n<p><a href="/login">Log in</a></p>\n'
    page = f"<h1>Hello, {name}</h1>\n<p>Role: {USERS[name]['role']}</p>\n"
    if USERS[name]["role"] == "manager":
        page += "<p>Door code of the archive: 2291</p>\n"
    return page + '<form method="post" action="/logout"><button>Log out</button></form>\n'


def login_form(request: Request) -> str:
    return """<h1>Log in</h1>
<form method="post" action="/login">
<p>Name: <input name="name"></p>
<p>Password: <input name="password" type="password"></p>
<button>Log in</button>
</form>
"""


def login(request: Request) -> Answer:
    name = request["form"].get("name", "")
    password = request["form"].get("password", "")
    if name not in USERS or USERS[name]["password"] != password:
        return error(401, "Wrong name or password")
    session_id = new_session(name)
    return redirect("/", cookies=[f"session={session_id}"])


def logout(request: Request) -> Answer:
    return redirect("/", cookies=["session=; Max-Age=0"])      # tells the browser to throw its cookie away


ROUTES = {
    "GET /": home,
    "GET /login": login_form,
    "POST /login": login,
    "POST /logout": logout,
}

# Two colleagues logged in this morning
new_session("ben")
new_session("vera")
