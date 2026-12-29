"""Demo for D1: a notice board with two pages. Start it in the folder trackD-webSecurity:  py web_lab.py D1 demo"""
from web_lab import Answer, Request, error

NOTICES = {
    "lift": "The lift is broken until Friday.",
    "soup": "Today: tomato soup.",
    "keys": "Somebody left keys at the front desk.",
}


def home(request: Request) -> str:
    """The page /"""
    page = "<h1>Notice board</h1>\n<ul>\n"
    for about in NOTICES:
        page += f'<li><a href="/notice?about={about}">{about}</a></li>\n'
    return page + "</ul>\n"


def notice(request: Request) -> str | Answer:
    """The page /notice?about=lift"""
    about = request["query"].get("about", "")
    if about not in NOTICES:
        return error(404, "There's no such notice")
    return f'<h1>{about}</h1>\n<p>{NOTICES[about]}</p>\n<p><a href="/">Back</a></p>\n'


ROUTES = {
    "GET /": home,
    "GET /notice": notice,
}
