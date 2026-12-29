"""D11, part 1, version B: repair this app. A small guest house: its rooms, its bookings and its guests.

It works, and it has FOUR holes, in four different functions. The other functions are fine. Find them, and repair them.

    * Everything that honest guests do keeps working, with the same pages.
    * When you refuse something, use one of these:
          error(401, "Log in first")       nobody is logged in
          error(403, "Not for you")        somebody is logged in, but may not have this
          error(404, "Not found")          there's nothing like that, or it isn't public
          error(400, "That doesn't work")  the input makes no sense
    * People book from 1 to 14 nights. The list of all guests is only for the manager.

Start it in the folder trackD-webSecurity:  py web_lab.py D11 b_rooms      Accounts: kim with tulip-7, vera (the manager) with 9-owls-on-a-roof
"""
import html

from web_lab import Answer, Request, error, log_in, log_out, open_database, query, redirect

DB = open_database("""
CREATE TABLE users (name TEXT, password TEXT, role TEXT);
INSERT INTO users VALUES ('kim', 'tulip-7', 'guest'), ('vera', '9-owls-on-a-roof', 'manager'), ('o''hara', 'green-door-4', 'guest');
""")
ROOMS = {"blue": 60, "green": 75, "attic": 40}      # the room, and its price for a night
BOOKINGS: list[dict] = [
    {"guest": "o'hara", "room": "green", "nights": 3, "total": 225},
    {"guest": "kim", "room": "attic", "nights": 2, "total": 80},
]


def home(request: Request) -> str:
    name = request["session"].get("user")
    page = "<h1>Guest house</h1>\n"
    if name is None:
        page += """<form method="post" action="/login">
<p>Name: <input name="name"> Password: <input name="password" type="password"> <button>Log in</button></p>
</form>
"""
    else:
        page += f"<p>Hello, {html.escape(name)}. <a href=\"/bookings\">Your bookings</a></p>\n"
    return page + '<form action="/rooms"><p>Room: <input name="text"> <button>Search</button></p></form>\n'


def login(request: Request) -> Answer:
    name, password = request["form"].get("name", ""), request["form"].get("password", "")
    rows = query(DB, "SELECT name FROM users WHERE name = ? AND password = ?", [name, password])
    if rows == []:
        return error(401, "Wrong name or password")
    return log_in(rows[0]["name"])


def rooms(request: Request) -> str:
    """The rooms with this text in their name, each with a form to book it."""
    text = request["query"].get("text", "")
    page = f"""<h1>Rooms</h1>
<form action="/rooms"><p>Room: <input name="text" value="{html.escape(text)}"> <button>Search</button></p></form>
"""
    for room in ROOMS:
        if text.lower() in room:
            page += f"""<form method="post" action="/book">
<p>{room}, {ROOMS[room]} euros a night. Nights: <input type="number" name="nights" min="1" max="14" value="1">
<input type="hidden" name="room" value="{room}"><button>Book</button></p>
</form>
"""
    return page


def book(request: Request) -> Answer:
    name = request["session"].get("user")
    if name is None:
        return error(401, "Log in first")
    room = request["form"].get("room", "")
    if room not in ROOMS:
        return error(404, "Not found")
    try:
        nights = int(request["form"].get("nights", ""))
    except ValueError:
        nights = 0
    if nights < 1 or nights > 14:
        return error(400, "That doesn't work")
    BOOKINGS.append({"guest": name, "room": room, "nights": nights, "total": nights * ROOMS[room]})
    return redirect("/bookings")


def bookings(request: Request) -> str | Answer:
    """The bookings of the guest who is logged in."""
    name = request["session"].get("user")
    if name is None:
        return error(401, "Log in first")
    page = "<h1>Your bookings</h1>\n<ul>\n"
    for booking in BOOKINGS:
        if booking["guest"] == name:
            page += f"<li>{booking['room']}, {booking['nights']} nights, {booking['total']} euros</li>\n"
    return page + "</ul>\n"


def guests(request: Request) -> str | Answer:
    """Everybody who booked a room."""
    name = request["session"].get("user")
    if name is None:
        return error(401, "Log in first")
    if query(DB, "SELECT role FROM users WHERE name = ?", [name])[0]["role"] != "manager":
        return error(403, "Not for you")
    page = "<h1>All guests</h1>\n<ul>\n"
    for booking in BOOKINGS:
        page += f"<li>{html.escape(booking['guest'])}: {booking['room']}</li>\n"
    return page + "</ul>\n"


ROUTES = {
    "GET /": home,
    "POST /login": login,
    "POST /logout": log_out,
    "GET /rooms": rooms,
    "POST /book": book,
    "GET /bookings": bookings,
    "GET /guests": guests,
}
