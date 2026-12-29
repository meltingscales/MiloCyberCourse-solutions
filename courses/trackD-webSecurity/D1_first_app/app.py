"""D1: the meeting rooms of an office, as a web app.

    /                 all the rooms, each with a link to its page
    /room?name=lab    one room
    /free?seats=10    the rooms with 10 seats or more

Start it in the folder trackD-webSecurity:  py web_lab.py D1 app      Then open http://localhost:8080
"""
from web_lab import Answer, Request, error

ROOMS = {"lab": 12, "attic": 4, "hall": 80, "library": 12}


def room_list(names: list[str]) -> str:
    """Give back a list in HTML, with a link for each name. For ["lab", "attic"]:

    <ul>
    <li><a href="/room?name=lab">lab</a></li>
    <li><a href="/room?name=attic">attic</a></li>
    </ul>
    """
    page = "<ul>\n"
    for name in names:
        page += f'<li><a href="/room?name={name}">{name}</a></li>\n'
    return page + "</ul>\n"


def home(request: Request) -> str:
    """The page /: the heading, and the list of all rooms.

    <h1>Meeting rooms</h1>
    <ul> ... </ul>
    """
    return "<h1>Meeting rooms</h1>\n" + room_list(list(ROOMS))


def room(request: Request) -> str | Answer:
    """The page /room?name=lab

    <h1>lab</h1>
    <p>Seats: 12</p>

    If there's no such room, or no name in the address: error(404, "No such room")
    """
    name = request["query"].get("name", "")
    if name not in ROOMS:
        return error(404, "No such room")
    return f"<h1>{name}</h1>\n<p>Seats: {ROOMS[name]}</p>\n"


def free(request: Request) -> str | Answer:
    """The page /free?seats=10

    <h1>Rooms with 10 seats or more</h1>
    <ul> ... </ul>

    If no room is big enough, the page says <p>Nothing found</p> in place of the list.
    If seats is missing, or isn't a whole number: error(400, "seats must be a whole number")
    """
    try:
        seats = int(request["query"].get("seats", ""))
    except ValueError:
        return error(400, "seats must be a whole number")
    names = []
    for name in ROOMS:
        if ROOMS[name] >= seats:
            names.append(name)
    page = f"<h1>Rooms with {seats} seats or more</h1>\n"
    if names == []:
        return page + "<p>Nothing found</p>\n"
    return page + room_list(names)


ROUTES = {
    "GET /": home,
    "GET /room": room,
    "GET /free": free,
}
