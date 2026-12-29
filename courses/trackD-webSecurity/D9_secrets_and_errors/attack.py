"""D9, part 1: let the club's page in vulnerable.py tell you a secret. Only this practice app, on your own computer.

Try it:  py web_lab.py D9 attack
"""
from web_lab import Browser

# 1. The address /news?number=1 works. Which number makes the app crash?
NUMBER = "abc"

# 2. Read the error page. Which code opens the page of the treasurer?
CODE = "winter-2291"


def run(browser: Browser) -> None:
    print(browser.get("/news", number=NUMBER)["text"])
    print(browser.post("/treasurer", code=CODE)["text"])
