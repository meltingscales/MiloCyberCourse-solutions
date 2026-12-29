"""Demo for D8: a page that opens files. Start it in the folder trackD-webSecurity:  py web_lab.py D8 demo

Every page shows the path that the app got, and where that really is.
"""
import html
from pathlib import Path

from web_lab import Answer, Request, error

POSTERS = Path(__file__).resolve().parent / "demo_site" / "posters"


def home(request: Request) -> str:
    return """<h1>Posters</h1>
<ul>
<li><a href="/glued?name=concert.txt">concert.txt</a>, without a check</li>
<li><a href="/safe?name=concert.txt">concert.txt</a>, with a check</li>
</ul>
"""


def show(path: Path) -> str:
    return f"""<p>Path: <code>{html.escape(str(path))}</code></p>
<p>Really: <code>{html.escape(str(path.resolve()))}</code></p>
<pre>{html.escape(path.read_text(encoding="utf-8"))}</pre>
"""


def glued(request: Request) -> str | Answer:
    path = POSTERS / request["query"].get("name", "")
    if not path.is_file():
        return error(404, "No such poster")
    return show(path)


def safe(request: Request) -> str | Answer:
    path = (POSTERS / request["query"].get("name", "")).resolve()   # first find out where it really is
    if not path.is_relative_to(POSTERS) or not path.is_file():      # then ask if that's in our folder
        return error(404, "No such poster")
    return show(path)


ROUTES = {
    "GET /": home,
    "GET /glued": glued,
    "GET /safe": safe,
}
