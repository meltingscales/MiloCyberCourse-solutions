"""D10, step 3: repair the shop. What works for honest customers has to go on working, with the same pages.

    When something is refused, use the same words as the rest of the shop:
        error(401, "Log in first")      error(403, "This isn't your order")     error(403, "Only for staff")
        error(404, "No such manual")    error(403, "This form didn't come from our page")

    Cancelling: make it a form with a button (POST /cancel, field id), with a token like in D7. The other forms get a token too:
    /buy and /review. (Logging in and out can stay without one.) Only somebody of the staff may see other people's orders in /order.
    /staff: somebody who isn't logged in gets the 401, and somebody who isn't staff the 403.
    Send the header Content-Security-Policy with default-src 'self' from page(), as a second layer.

Try it:  py web_lab.py D10 shop_fixed      And your proofs on it:  py web_lab.py D10 proofs shop_fixed
"""
import html
import secrets
from pathlib import Path

from web_lab import Answer, Request, answer, error, log_in, log_out, open_database, query, redirect

MANUALS = Path(__file__).resolve().parent / "shop_files" / "manuals"
USERS = {
    "vera": {"password": "9-owls-on-a-roof", "role": "staff"},
    "ada": {"password": "ada-and-the-sea", "role": "customer"},
    "kim": {"password": "tulip-7", "role": "customer"},
}
DB = open_database("""
CREATE TABLE products (id INTEGER, name TEXT, price INTEGER, hidden INTEGER);
INSERT INTO products VALUES (1, 'Bell', 8, 0), (2, 'Lock', 25, 0), (3, 'Light for the front', 19, 0), (4, 'Light for the back', 15, 0),
                            (5, 'Electric bike, comes in March', 1200, 1);
""")
ORDERS: dict[str, dict] = {
    "501": {"customer": "ada", "product": "Lock", "total": 25, "address": "Mill Lane 4", "state": "paid"},
    "502": {"customer": "kim", "product": "Bell", "total": 8, "address": "Station Road 11", "state": "paid"},
}
REVIEWS = [{"product": "1", "name": "ada", "text": "Loud and clear."}]


def page(body: str) -> Answer:
    return answer(body, headers={"Content-Security-Policy": "default-src 'self'"})


def user_of(request: Request) -> str | None:
    """The name of the visitor who is logged in, or None."""
    return request["session"].get("user")


def is_staff(name: str | None) -> bool:
    return name in USERS and USERS[name]["role"] == "staff"


def hidden_token(request: Request) -> str:
    """The hidden field with this session's token, for a form. Nobody needs one before they log in."""
    if user_of(request) is None:
        return ""
    if "token" not in request["session"]:
        request["session"]["token"] = secrets.token_hex(16)
    return f'<input type="hidden" name="token" value="{request["session"]["token"]}">'


def right_token(request: Request) -> bool:
    token = request["session"].get("token")
    return token is not None and request["form"].get("token") == token


def product_list(rows: list[dict]) -> str:
    body = "<ul>\n"
    for row in rows:
        body += f'<li><a href="/product?id={row["id"]}">{row["name"]}</a>, {row["price"]} euros</li>\n'
    return body + "</ul>\n"


# ---------- the pages

def home(request: Request) -> Answer:
    name = user_of(request)
    body = "<h1>Bicycle parts</h1>\n"
    if name is None:
        body += '<p><a href="/login">Log in</a></p>\n'
    else:
        body += f"<p>Hello, {name}</p>\n<ul>\n"
        for number in ORDERS:
            if ORDERS[number]["customer"] == name:
                body += f'<li><a href="/order?id={number}">Your order {number}</a></li>\n'
        body += '</ul>\n<form method="post" action="/logout"><button>Log out</button></form>\n'
    body += '<form action="/search"><p>Search: <input name="text"> <button>Go</button></p></form>\n'
    return page(body + product_list(query(DB, "SELECT id, name, price FROM products WHERE hidden = 0 ORDER BY id")))


def login_form(request: Request) -> Answer:
    return page("""<h1>Log in</h1>
<form method="post" action="/login">
<p>Name: <input name="name"> Password: <input name="password" type="password"> <button>Log in</button></p>
</form>
""")


def login(request: Request) -> Answer:
    name = request["form"].get("name", "")
    if name not in USERS or USERS[name]["password"] != request["form"].get("password", ""):
        return error(401, "Wrong name or password")
    return log_in(name, cookie="session", flags="HttpOnly; SameSite=Lax")


def search(request: Request) -> Answer:
    text = request["query"].get("text", "")
    rows = query(DB, "SELECT id, name, price FROM products WHERE hidden = 0 AND name LIKE ? ORDER BY id", ["%" + text + "%"])
    return page(f"<h1>{len(rows)} found for {html.escape(text)}</h1>\n" + product_list(rows))


def product(request: Request) -> Answer:
    number = request["query"].get("id", "")
    rows = query(DB, "SELECT id, name, price FROM products WHERE hidden = 0 AND id = ?", [number])
    if rows == []:
        return error(404, "No such product")
    found = rows[0]
    body = f"""<h1>{found['name']}</h1>
<form method="post" action="/buy">
<p>{found['price']} euros
<input type="hidden" name="id" value="{found['id']}">
{hidden_token(request)}
Address: <input name="address"> <button>Buy</button></p>
</form>
<p><a href="/manual?file=bell.txt">A manual, as an example</a></p>
<h2>Reviews</h2>
"""
    for review in REVIEWS:
        if review["product"] == str(found["id"]):
            body += f"<p><b>{html.escape(review['name'])}</b>: {html.escape(review['text'])}</p>\n"
    return page(body + f"""<form method="post" action="/review">
<p><input type="hidden" name="id" value="{found['id']}">{hidden_token(request)}<input name="text" size="50"> <button>Write a review</button></p>
</form>
""")


def write_review(request: Request) -> Answer:
    name = user_of(request)
    if name is None:
        return error(401, "Log in first")
    if not right_token(request):
        return error(403, "This form didn't come from our page")
    number = request["form"].get("id", "")
    if query(DB, "SELECT id FROM products WHERE hidden = 0 AND id = ?", [number]) == []:
        return error(404, "No such product")
    REVIEWS.append({"product": number, "name": name, "text": request["form"].get("text", "")})
    return redirect(f"/product?id={number}")


def buy(request: Request) -> Answer:
    name = user_of(request)
    if name is None:
        return error(401, "Log in first")
    if not right_token(request):
        return error(403, "This form didn't come from our page")
    rows = query(DB, "SELECT name, price FROM products WHERE hidden = 0 AND id = ?", [request["form"].get("id", "")])
    if rows == []:
        return error(404, "No such product")
    number = str(501 + len(ORDERS))
    ORDERS[number] = {"customer": name, "product": rows[0]["name"], "total": rows[0]["price"],
                      "address": request["form"].get("address", ""), "state": "paid"}
    return redirect(f"/order?id={number}")


def order(request: Request) -> Answer:
    name = user_of(request)
    if name is None:
        return error(401, "Log in first")
    found = ORDERS.get(request["query"].get("id", ""))
    if found is None:
        return error(404, "No such order")
    if found["customer"] != name and not is_staff(name):
        return error(403, "This isn't your order")
    return page(f"""<h1>Order</h1>
<p>{found['product']}, {found['total']} euros, {found['state']}</p>
<p>For {found['customer']}, {html.escape(found['address'])}</p>
<form method="post" action="/cancel"><input type="hidden" name="id" value="{request['query']['id']}">{hidden_token(request)}<button>Cancel this order</button></form>
""")


def cancel(request: Request) -> Answer:
    name = user_of(request)
    if name is None:
        return error(401, "Log in first")
    if not right_token(request):
        return error(403, "This form didn't come from our page")
    found = ORDERS.get(request["form"].get("id", ""))
    if found is None:
        return error(404, "No such order")
    if found["customer"] != name:
        return error(403, "This isn't your order")
    found["state"] = "cancelled"
    return redirect("/")


def manual(request: Request) -> Answer:
    path = (MANUALS / request["query"].get("file", "")).resolve()
    if not path.is_relative_to(MANUALS) or not path.is_file():
        return error(404, "No such manual")
    return answer(path.read_text(encoding="utf-8"), headers={"Content-Type": "text/plain; charset=utf-8"})


def staff(request: Request) -> Answer:
    """All orders, for the people of the shop."""
    if user_of(request) is None:
        return error(401, "Log in first")
    if not is_staff(user_of(request)):
        return error(403, "Only for staff")
    body = "<h1>All orders</h1>\n<ul>\n"
    for number in ORDERS:
        found = ORDERS[number]
        body += f"<li>{number}: {found['customer']}, {found['product']}, {html.escape(found['address'])}</li>\n"
    return page(body + "</ul>\n")


ROUTES = {
    "GET /": home,
    "GET /login": login_form,
    "POST /login": login,
    "POST /logout": log_out,
    "GET /search": search,
    "GET /product": product,
    "POST /review": write_review,
    "POST /buy": buy,
    "GET /order": order,
    "POST /cancel": cancel,
    "GET /manual": manual,
    "GET /staff": staff,
}
