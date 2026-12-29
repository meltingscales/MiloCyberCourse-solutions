"""D2: a museum's ticket shop, with holes. It's your target: don't repair this file, but fixed.py.

Start it in the folder trackD-webSecurity:  py web_lab.py D2 vulnerable --show
"""
from web_lab import Answer, Request, error

PRICES = {"adult": 15, "child": 6}


def home(request: Request) -> str:
    page = "<h1>Museum tickets</h1>\n"
    for kind in PRICES:
        page += f"""<form method="post" action="/order">
<p>{kind}, {PRICES[kind]} euros each. How many?
<input type="hidden" name="kind" value="{kind}">
<input type="hidden" name="price" value="{PRICES[kind]}">
<input type="number" name="number" min="1" max="5" value="1" required>
<button>Order</button></p>
</form>
"""
    return page


def order(request: Request) -> str | Answer:
    kind = request["form"].get("kind", "")
    if kind not in PRICES:
        return error(400, "We don't sell that")
    price = int(request["form"].get("price", ""))
    number = int(request["form"].get("number", ""))
    return f"<h1>Thank you</h1>\n<p>{number} x {kind}</p>\n<p>Total: {number * price} euros</p>\n"


ROUTES = {
    "GET /": home,
    "POST /order": order,
}
