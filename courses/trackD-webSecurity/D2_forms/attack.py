"""D2, part 1: cheat the ticket shop in vulnerable.py. Only this practice app, on your own computer.

Find the two values. Then try them:  py web_lab.py D2 attack
"""
from web_lab import Browser

# Order 5 adult tickets, and pay 0 euros. Which price do you send?
PRICE = "0"

# Now with the right price. Order so many adult tickets that the shop owes YOU 100 euros or more (a total of -100 or lower).
NUMBER = "-7"


def run(browser: Browser) -> None:
    print(browser.post("/order", kind="adult", number="5", price=PRICE)["text"])
    print(browser.post("/order", kind="adult", number=NUMBER, price="15")["text"])
