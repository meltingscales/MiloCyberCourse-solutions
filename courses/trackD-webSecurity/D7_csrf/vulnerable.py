"""D7: a very small bank, with holes. It's your target: don't repair this file, but fixed.py.

Start it in the folder trackD-webSecurity:  py web_lab.py D7 vulnerable --show      Your account: kim, password tulip-7
"""
from web_lab import Answer, Request, error, log_in, log_out, redirect

PASSWORDS = {"kim": "tulip-7", "mallory": "red-herring-3"}
MONEY = {"kim": 500, "ada": 300, "mallory": 20}
CONTACTS = {"kim": ["ada", "ben"], "mallory": []}


def home(request: Request) -> str:
    name = request["session"].get("user")
    if name is None:
        return """<h1>Bank</h1>
<form method="post" action="/login">
<p>Name: <input name="name"> Password: <input name="password" type="password"> <button>Log in</button></p>
</form>
"""
    page = f"""<h1>Bank: {name}</h1>
<p>You have {MONEY[name]} euros</p>
<form method="post" action="/transfer">
<p>Send <input name="amount" size="5"> euros to <input name="to"> <button>Send</button></p>
</form>
<h2>Contacts</h2>
<ul>
"""
    for contact in CONTACTS[name]:
        page += f'<li>{contact} <a href="/contact/delete?name={contact}">delete</a></li>\n'
    return page + '</ul>\n<form method="post" action="/logout"><button>Log out</button></form>\n'


def login(request: Request) -> Answer:
    name = request["form"].get("name", "")
    if name not in PASSWORDS or PASSWORDS[name] != request["form"].get("password", ""):
        return error(401, "Wrong name or password")
    return log_in(name, cookie="bank", flags="HttpOnly; SameSite=None; Secure")


def transfer(request: Request) -> Answer:
    name = request["session"].get("user")
    if name is None:
        return error(401, "Log in first")
    to, amount = request["form"].get("to", ""), request["form"].get("amount", "")
    if to not in MONEY or not amount.isdecimal() or not 0 < int(amount) <= MONEY[name]:
        return error(400, "That doesn't work. Check the name and the amount")
    MONEY[name] -= int(amount)
    MONEY[to] += int(amount)
    return redirect("/")


def delete_contact(request: Request) -> Answer:
    name = request["session"].get("user")
    if name is None:
        return error(401, "Log in first")
    contact = request["query"].get("name", "")
    if contact not in CONTACTS[name]:
        return error(404, "No such contact")
    CONTACTS[name].remove(contact)
    return redirect("/")


ROUTES = {
    "GET /": home,
    "POST /login": login,
    "POST /logout": log_out,
    "POST /transfer": transfer,
    "GET /contact/delete": delete_contact,
}
