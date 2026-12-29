"""Demo for D6: a guest book that shows every message twice. Start it in the folder trackD-webSecurity:  py web_lab.py D6 demo"""
import html

from web_lab import Answer, Request, redirect

MESSAGES = ["What a nice town!"]


def home(request: Request) -> str:
    page = """<h1>Guest book</h1>
<form method="post" action="/sign"><p>Message: <input name="message" size="60"> <button>Sign</button></p></form>
<h2>Without escaping</h2>
"""
    for message in MESSAGES:
        page += f"<p>{message}</p>\n"
    page += "<h2>With escaping</h2>\n"
    for message in MESSAGES:
        page += f"<p>{html.escape(message)}</p>\n"
    return page


def sign(request: Request) -> Answer:
    MESSAGES.append(request["form"].get("message", ""))
    return redirect("/")


ROUTES = {
    "GET /": home,
    "POST /sign": sign,
}
