"""Demo for D2: book a parking place. Start it in the folder trackD-webSecurity:  py web_lab.py D2 demo --show"""
from web_lab import Answer, Request, error

PLACES = {"roof": 4, "cellar": 9}   # the place, and its price for a day


def home(request: Request) -> str:
    return """<h1>Parking</h1>
<form method="post" action="/book">
<input type="hidden" name="place" value="roof">
<p>Days on the roof: <input type="number" name="days" min="1" max="7" value="1" required></p>
<button>Book</button>
</form>
"""


def book(request: Request) -> str | Answer:
    place = request["form"].get("place", "")
    if place not in PLACES:
        return error(400, "We don't have that place")
    days = int(request["form"].get("days", ""))     # oops: nobody checks if days is from 1 to 7
    return f"<h1>Booked</h1>\n<p>{place}, {days} days: {days * PLACES[place]} euros</p>\n"


ROUTES = {
    "GET /": home,
    "POST /book": book,
}
