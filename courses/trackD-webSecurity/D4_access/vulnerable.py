"""D4: the payslips of a small company, with holes. It's your target: don't repair this file, but fixed.py.

Start it in the folder trackD-webSecurity:  py web_lab.py D4 vulnerable      Your account: kim, password tulip-7
"""
from web_lab import Answer, Request, answer, error, log_in, log_out, redirect

USERS = {
    "vera": {"password": "9-owls-on-a-roof", "role": "manager"},
    "ada": {"password": "ada-and-the-sea", "role": "staff"},
    "kim": {"password": "tulip-7", "role": "staff"},
}
PAYSLIPS = {
    "301": {"owner": "kim", "month": "May", "pay": 2150},
    "302": {"owner": "ada", "month": "May", "pay": 2480},
    "303": {"owner": "vera", "month": "May", "pay": 3900},
    "304": {"owner": "kim", "month": "June", "pay": 2150},
    "305": {"owner": "ada", "month": "June", "pay": 2610},
}


def home(request: Request) -> str:
    name = request["session"].get("user")
    if name is None:
        return """<h1>Payslips</h1>
<form method="post" action="/login">
<p>Name: <input name="name"></p>
<p>Password: <input name="password" type="password"></p>
<button>Log in</button>
</form>
"""
    page = f"<h1>Payslips of {name}</h1>\n<ul>\n"
    for number in PAYSLIPS:
        if PAYSLIPS[number]["owner"] == name:
            page += f'<li><a href="/payslip?id={number}">{PAYSLIPS[number]["month"]}</a></li>\n'
    page += "</ul>\n"
    if USERS[name]["role"] == "manager":
        page += '<p><a href="/all-payslips">All payslips</a></p>\n'
    return page + '<form method="post" action="/logout"><button>Log out</button></form>\n'


def login(request: Request) -> Answer:
    name = request["form"].get("name", "")
    if name not in USERS or USERS[name]["password"] != request["form"].get("password", ""):
        return error(401, "Wrong name or password")
    return log_in(name)


def payslip(request: Request) -> str | Answer:
    """One payslip."""
    if request["session"].get("user") is None:
        return error(401, "Log in first")
    slip = PAYSLIPS.get(request["query"].get("id", ""))
    if slip is None:
        return error(404, "No such payslip")
    return f"<h1>{slip['month']}</h1>\n<p>{slip['owner']}: {slip['pay']} euros</p>\n"


def all_payslips(request: Request) -> str:
    """Every payslip. Only managers get a link to this page, so nobody else knows it."""
    page = "<h1>All payslips</h1>\n"
    for number in PAYSLIPS:
        slip = PAYSLIPS[number]
        page += f"""<form method="post" action="/delete">
<p>{slip['month']}, {slip['owner']}: {slip['pay']} euros
<input type="hidden" name="id" value="{number}"><button>Delete</button></p>
</form>
"""
    return page


def delete(request: Request) -> Answer:
    """Delete a payslip that was a mistake."""
    if request["session"].get("user") is None:
        return error(401, "Log in first")
    number = request["form"].get("id", "")
    if number not in PAYSLIPS:
        return error(404, "No such payslip")
    PAYSLIPS.pop(number)
    return redirect("/all-payslips")


def robots(request: Request) -> Answer:
    """Search engines read this file first. It asks them to stay away from some pages."""
    return answer("User-agent: *\nDisallow: /all-payslips\n", headers={"Content-Type": "text/plain"})


ROUTES = {
    "GET /": home,
    "POST /login": login,
    "POST /logout": log_out,
    "GET /payslip": payslip,
    "GET /all-payslips": all_payslips,
    "POST /delete": delete,
    "GET /robots.txt": robots,
}
