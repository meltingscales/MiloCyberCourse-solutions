"""Demo for D3: a page that recognizes you. Start it in the folder trackD-webSecurity:  py web_lab.py D3 demo --show"""
import secrets

from web_lab import Answer, Request, answer

VISITS = {}     # visitor id -> how often this visitor was here


def home(request: Request) -> Answer:
    visitor = request["cookies"].get("visitor", "")
    if visitor not in VISITS:
        visitor = secrets.token_hex(16)     # a new visitor gets an id that nobody can guess
        VISITS[visitor] = 0
    VISITS[visitor] += 1
    page = f"<h1>Welcome</h1>\n<p>Your visit number {VISITS[visitor]}. I know {len(VISITS)} visitor(s).</p>\n"
    return answer(page, cookies=[f"visitor={visitor}; HttpOnly"])


ROUTES = {"GET /": home}
