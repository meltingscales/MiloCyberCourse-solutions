"""D8, part 2: repair the handbook.

page()      gives only files that really are in the folder HANDBOOK, or in a folder inside it, like forms/holiday.txt.
            For everything else:  error(404, "No such page")

upload()    takes only pictures. Three checks:
                the name ends with .png or .jpg (.PNG counts too)
                the content isn't bigger than MAX_SIZE bytes
                a .png begins with the bytes of SIGNATURES[".png"], and a .jpg with those of SIGNATURES[".jpg"]
            Otherwise:  error(400, "Only .png and .jpg pictures, up to 100 KB")
            It saves the picture in UPLOADS under a NEW name: secrets.token_hex(8), and then the ending in small letters.
            The page is the same as before, with the new name in it.

Try it:  py web_lab.py D8 fixed      And your attack on it:  py web_lab.py D8 attack fixed
"""
import html
import secrets
import shutil
from pathlib import Path

from web_lab import Answer, Request, answer, error, new_folder

SITE = new_folder()
shutil.copytree(Path(__file__).resolve().parent / "site", SITE, dirs_exist_ok=True)
HANDBOOK = SITE / "handbook"        # the pages that everybody may read
UPLOADS = SITE / "uploads"          # the pictures that people send
UPLOADS.mkdir()
MAX_SIZE = 100_000
SIGNATURES = {".png": b"\x89PNG", ".jpg": b"\xff\xd8\xff"}      # how the files of this kind begin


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
    path = (HANDBOOK / request["query"].get("name", "")).resolve()
    if not path.is_relative_to(HANDBOOK) or not path.is_file():
        return error(404, "No such page")
    return answer(path.read_text(encoding="utf-8"), headers={"Content-Type": "text/plain; charset=utf-8"})


def upload(request: Request) -> str | Answer:
    """Save the picture that somebody sends. content is bytes: the raw data of the file."""
    photo = request["files"].get("photo", {"name": "", "content": b""})
    name, content = photo["name"], photo["content"]
    ending = Path(name).suffix.lower()
    if ending not in SIGNATURES or len(content) > MAX_SIZE or not content.startswith(SIGNATURES[ending]):
        return error(400, "Only .png and .jpg pictures, up to 100 KB")
    new_name = secrets.token_hex(8) + ending
    (UPLOADS / new_name).write_bytes(content)
    return f"<h1>Saved</h1>\n<p>{new_name}</p>\n"


ROUTES = {
    "GET /": home,
    "GET /page": page,
    "POST /upload": upload,
}
