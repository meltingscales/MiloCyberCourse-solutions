"""D2, part 2: repair the ticket shop. order() has to check everything by itself, whatever the browser sends:

    kind isn't in PRICES                                    error(400, "We don't sell that")
    number isn't a whole number from 1 to 5, or is missing  error(400, "The number must be from 1 to 5")
    otherwise                                               the same page as before, with the price from PRICES

It has to work without the field price, and it mustn't use it if somebody sends one.

Try it:  py web_lab.py D2 fixed      And your attack on it:  py web_lab.py D2 attack fixed
"""
from web_lab import Answer, Request, error

PRICES = {"adult": 15, "child": 6}


def home(request: Request) -> str:
    page = "<h1>Museum tickets</h1>\n"
    for kind in PRICES:
        page += f"""<form method="post" action="/order">
<p>{kind}, {PRICES[kind]} euros each. How many?
<input type="hidden" name="kind" value="{kind}">
<input type="number" name="number" min="1" max="5" value="1" required>
<button>Order</button></p>
</form>
"""
    return page


def order(request: Request) -> str | Answer:
    kind = request["form"].get("kind", "")
    if kind not in PRICES:
        return error(400, "We don't sell that")
    try:
        number = int(request["form"].get("number", ""))
    except ValueError:
        number = 0
    if number < 1 or number > 5:
        return error(400, "The number must be from 1 to 5")
    return f"<h1>Thank you</h1>\n<p>{number} x {kind}</p>\n<p>Total: {number * PRICES[kind]} euros</p>\n"


ROUTES = {
    "GET /": home,
    "POST /order": order,
}
