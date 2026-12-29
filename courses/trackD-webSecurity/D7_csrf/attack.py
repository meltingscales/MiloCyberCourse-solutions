"""D7: this opens your trap.html while kim is logged in to the bank. It's finished: write in trap.html, not here.

    py web_lab.py D7 attack            the bank with holes
    py web_lab.py D7 attack fixed      your repaired bank
"""
from pathlib import Path

from web_lab import Browser

TRAP = Path(__file__).resolve().parent / "trap.html"


def run(browser: Browser) -> None:
    reply = browser.post("/login", name="kim", password="tulip-7")
    print("Kim logs in, and sees:\n")
    print(reply["text"])
    replies = browser.visit_trap(TRAP.read_text(encoding="utf-8"))
    print("Kim opens trap.html, and clicks on the link. The browser sent", len(replies), "request(s) to the bank.")
    for reply in replies:
        print("  ", reply["method"], reply["address"], " cookies:", ", ".join(reply["sent_cookies"]) or "none")
    print("\nLater, the bank says:\n")
    print(browser.get("/")["text"])
