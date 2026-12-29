"""Demo for D7: a lamp that you can switch from a web page, and a trap that switches it for you.

1. Start it in the folder trackD-webSecurity:  py web_lab.py D7 demo --show
2. Log in at http://localhost:8080
3. Open demo_trap.html in the SAME browser: double-click the file
"""
from web_lab import Answer, Request, error, log_in, redirect

LAMP = {"state": "off"}


def home(request: Request) -> str:
    if request["session"].get("user") is None:
        return '<h1>The lamp</h1>\n<form method="post" action="/login"><button>Log in as kim</button></form>\n'
    return f"""<h1>The lamp is {LAMP['state']}</h1>
<form method="post" action="/lamp"><input type="hidden" name="state" value="on"><button>On</button></form>
<form method="post" action="/lamp"><input type="hidden" name="state" value="off"><button>Off</button></form>
"""


def login(request: Request) -> Answer:
    # SameSite=None: "send this cookie from other websites too". That's what makes the trap work
    return log_in("kim", cookie="lamp", flags="HttpOnly; SameSite=None; Secure")


def lamp(request: Request) -> Answer:
    if request["session"].get("user") is None:
        return error(401, "Log in first")
    if request["form"].get("state") in ("on", "off"):
        LAMP["state"] = request["form"]["state"]
    return redirect("/")


ROUTES = {
    "GET /": home,
    "POST /login": login,
    "POST /lamp": lamp,
}
