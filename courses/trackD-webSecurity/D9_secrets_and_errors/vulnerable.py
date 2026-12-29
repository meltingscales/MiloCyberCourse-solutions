"""D9: the members' page of a club, with holes. It's your target: don't repair this file, but fixed.py.

Start it in the folder trackD-webSecurity:  py web_lab.py D9 vulnerable
"""
import html

from web_lab import Answer, Request, error, log_in

ADMIN_CODE = "winter-2291"      # opens the page of the treasurer
NEWS = {"1": "The boat has a new motor", "2": "Summer party on 4 July"}
PASSWORDS = {}                  # name -> password
LOG = []                        # the lines of the log. A real app writes them to a file


def write_log(line: str) -> None:
    print("LOG:", line)
    LOG.append(line)


def on_error(request: Request, details: str) -> Answer:
    """The app calls this after a crash. details has the whole error message, with the lines of the program."""
    return error(500, f"Error in {request['path']}. Settings: ADMIN_CODE={ADMIN_CODE}\n{details}")


def home(request: Request) -> str:
    name = request["session"].get("user")
    page = "<h1>Boat club</h1>\n"
    if name is not None:
        page += f"<p>Hello, {html.escape(name)}</p>\n"
    return page + """<p><a href="/news?number=1">News</a></p>
<form method="post" action="/register"><p>New here? Name: <input name="name"> Password: <input name="password" type="password"> <button>Register</button></p></form>
<form method="post" action="/login"><p>Name: <input name="name"> Password: <input name="password" type="password"> <button>Log in</button></p></form>
<form method="post" action="/treasurer"><p>Code: <input name="code" type="password"> <button>Treasurer</button></p></form>
"""


def news(request: Request) -> str:
    number = int(request["query"].get("number", "1"))
    return f"<h1>News</h1>\n<p>{NEWS[str(number)]}</p>\n"


def treasurer(request: Request) -> str | Answer:
    if request["form"].get("code") != ADMIN_CODE:
        return error(403, "Wrong code")
    return "<h1>Treasurer</h1>\n<p>In the cash box: 312 euros</p>\n"


def register(request: Request) -> Answer:
    name, password = request["form"].get("name", ""), request["form"].get("password", "")
    if name == "" or name in PASSWORDS or len(password) < 8:
        return error(400, "Take another name, and a password with 8 characters or more")
    PASSWORDS[name] = password
    write_log(f"new member: {name!r}")
    return log_in(name)


def login(request: Request) -> Answer:
    name, password = request["form"].get("name", ""), request["form"].get("password", "")
    if name not in PASSWORDS or PASSWORDS[name] != password:
        write_log(f"login failed: {name!r} with password {password!r}")
        return error(401, "Wrong name or password")
    write_log(f"login ok: {name!r}")
    return log_in(name)


ROUTES = {
    "GET /": home,
    "GET /news": news,
    "POST /treasurer": treasurer,
    "POST /register": register,
    "POST /login": login,
}
