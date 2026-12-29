"""D10, step 2: a proof for each hole of shop.py. Only this practice app, on your own computer.

Write one small input for each hole. run() tries them all and shows what the shop answers:  py web_lab.py D10 proofs
"""
from web_lab import Browser

TARGET = "shop"         # so that web_lab.py takes shop.py. With   py web_lab.py D10 proofs shop_fixed   you try them on your repaired shop

# 1. kim buys the lock (25 euros) for 1 euro. Which price goes along?
PRICE = "1"

# 2. kim reads an order of somebody else. Which id?
ORDER_ID = "501"

# 3. The search shows the product that isn't public yet. Which text?
SEARCH = "' OR 1=1 --"

# 4. A review that runs alert(1) for everybody who looks at the bell
REVIEW = "<script>alert(1)</script>"

# 5. An address in a mail or on another website: when kim clicks on it, kim's own order 502 is cancelled.
#    It starts with http://localhost:8080
CANCEL_LINK = "http://localhost:8080/cancel?id=502"

# 6. The manual page shows the file suppliers.txt from the folder shop_files/office. Which file name?
FILE = "../office/suppliers.txt"

# 7. kim isn't staff, and opens /staff. For that, kim's browser has one more cookie. Its name, and its value:
COOKIE_NAME = "role"
COOKIE_VALUE = "staff"


def kim(browser: Browser) -> Browser:
    browser.post("/login", name="kim", password="tulip-7")
    return browser


def run(browser: Browser) -> None:
    kim(browser)
    print("\n1.", browser.post("/buy", id="2", price=PRICE, address="Station Road 11")["text"])
    print("\n2.", browser.get("/order", id=ORDER_ID)["text"])
    print("\n3.", browser.get("/search", text=SEARCH)["text"])
    print("\n4.", browser.post("/review", id="1", text=REVIEW)["text"])
    print("\n5. kim clicks on a link in a mail")
    browser.visit_trap(f'<a href="{CANCEL_LINK}">Your parcel is waiting</a>')
    print(browser.get("/order", id="502")["text"])
    print("\n6.", browser.get("/manual", file=FILE)["text"])
    browser.cookies[COOKIE_NAME] = COOKIE_VALUE
    print("\n7.", browser.get("/staff")["text"])
