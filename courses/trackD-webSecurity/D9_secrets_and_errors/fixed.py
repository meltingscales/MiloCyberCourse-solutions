"""D9, part 2: repair the club's page. Four things have to change:

    1. on_error()   The visitor sees only error(500, "Something went wrong. Our number for this: 3f9a2c1b"), with a new
                    number each time: secrets.token_hex(4). The number and the details go to write_log(), in one call.
    2. ADMIN_CODE   doesn't stand in the program any more. It comes from the environment variable CLUB_ADMIN_CODE:
                    os.environ.get("CLUB_ADMIN_CODE"). That gives None if nobody has set it. Then no code opens the page.
    3. PASSWORDS    has no passwords any more, but what hash_password() gives back. login() uses check_password().
    4. write_log()  never gets a password.

Try it:  py web_lab.py D9 fixed      And your attack on it:  py web_lab.py D9 attack fixed
To set the code for this terminal (PowerShell), before you start it:  $env:CLUB_ADMIN_CODE = "a code of your own"
"""
import hashlib
import html
import os
import secrets

from web_lab import Answer, Request, error, log_in

ADMIN_CODE = os.environ.get("CLUB_ADMIN_CODE")      # opens the page of the treasurer
NEWS = {"1": "The boat has a new motor", "2": "Summer party on 4 July"}
PASSWORDS = {}                  # name -> salt$hash
LOG = []                        # the lines of the log. A real app writes them to a file


def write_log(line: str) -> None:
    print("LOG:", line)
    LOG.append(line)


def hash_password(password: str) -> str:
    """Give back one text with two parts:  salt$hash  . Both parts are in hex.

    The salt is new every time: secrets.token_bytes(16). The hash comes from hashlib.scrypt, with n=2**14, r=8, p=1, like in demo.py.
    """
    salt = secrets.token_bytes(16)
    return salt.hex() + "$" + hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1).hex()


def check_password(password: str, stored: str) -> bool:
    """stored is a text from hash_password(). Give back True if this is the right password for it, otherwise False."""
    salt, right = stored.split("$")
    return hashlib.scrypt(password.encode(), salt=bytes.fromhex(salt), n=2**14, r=8, p=1).hex() == right


def on_error(request: Request, details: str) -> Answer:
    """The app calls this after a crash. details has the whole error message, with the lines of the program."""
    number = secrets.token_hex(4)
    write_log(f"error {number} in {request['path']}: {details}")
    return error(500, f"Something went wrong. Our number for this: {number}")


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
    if ADMIN_CODE is None or request["form"].get("code") != ADMIN_CODE:
        return error(403, "Wrong code")
    return "<h1>Treasurer</h1>\n<p>In the cash box: 312 euros</p>\n"


def register(request: Request) -> Answer:
    name, password = request["form"].get("name", ""), request["form"].get("password", "")
    if name == "" or name in PASSWORDS or len(password) < 8:
        return error(400, "Take another name, and a password with 8 characters or more")
    PASSWORDS[name] = hash_password(password)
    write_log(f"new member: {name!r}")
    return log_in(name)


def login(request: Request) -> Answer:
    name, password = request["form"].get("name", ""), request["form"].get("password", "")
    if name not in PASSWORDS or not check_password(password, PASSWORDS[name]):
        write_log(f"login failed: {name!r}")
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
