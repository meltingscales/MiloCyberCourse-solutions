"""D8: the handbook of a company, with holes. It's your target: don't repair this file, but fixed.py.

Start it in the folder trackD-webSecurity:  py web_lab.py D8 vulnerable

At every start, the folder site/ is copied to a new temporary folder, and the app only works there. So an upload can't break anything.
"""
import html
import shutil
from pathlib import Path

from web_lab import Answer, Request, answer, error, new_folder

SITE = new_folder()
shutil.copytree(Path(__file__).resolve().parent / "site", SITE, dirs_exist_ok=True)
HANDBOOK = SITE / "handbook"        # the pages that everybody may read
UPLOADS = SITE / "uploads"          # the pictures that people send
UPLOADS.mkdir()


def home(request: Request) -> str:
    welcome = (HANDBOOK / "welcome.txt").read_text(encoding="utf-8")
    return f"""<h1>Handbook</h1>
<pre>{html.escape(welcome)}</pre>
<ul>
<li><a href="/page?name=menu.txt">Menu</a></li>
<li><a href="/page?name=forms/holiday.txt">Holiday form</a></li>
</ul>
<form method="post" action="/upload" enctype="multipart/form-data">
<p>Send us a picture: <input type="file" name="photo"> <button>Send</button></p>
</form>
"""


def page(request: Request) -> Answer:
    """One file of the handbook, as plain text."""
    path = HANDBOOK / request["query"].get("name", "")
    if not path.is_file():
        return error(404, "No such page")
    return answer(path.read_text(encoding="utf-8"), headers={"Content-Type": "text/plain; charset=utf-8"})


def upload(request: Request) -> str:
    """Save the picture that somebody sends. content is bytes: the raw data of the file."""
    photo = request["files"].get("photo", {"name": "", "content": b""})
    name, content = photo["name"], photo["content"]
    (UPLOADS / name).write_bytes(content)
    return f"<h1>Saved</h1>\n<p>{html.escape(name)}</p>\n"


ROUTES = {
    "GET /": home,
    "GET /page": page,
    "POST /upload": upload,
}
