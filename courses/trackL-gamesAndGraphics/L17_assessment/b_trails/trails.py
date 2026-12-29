"""L17, version B, part 1: the rules of Trails. Fill in the five functions, then play:  py play.py

You and the computer drive over a field, always straight on, and you can only turn left and right. Each of you leaves a trail behind.
Nobody can drive through a trail. Whoever crashes into one, or into the edge of the field, has lost.

place    a tuple (x, y). x grows to the right, y grows DOWN. (0, 0) is the corner at the top left of the field.
trails   a dictionary with two lists of places: {"you": [(3, 5), (4, 5)], "computer": [(9, 2), (9, 3)]}
         The oldest place comes first, and the LAST one is where the driver is now. A list always has at least one place.
"""

Place = tuple[int, int]         # (x, y)
Trails = dict[str, list[Place]] # "you" and "computer", as described above
DIRECTIONS = {"left": (-1, 0), "right": (1, 0), "up": (0, -1), "down": (0, 1)}


def is_free(place: Place, trails: Trails, width: int, height: int) -> bool:
    """Can somebody drive to this place? True or False.

    No if it isn't on the field (the field is `width` places wide and `height` places high; x and y can be any whole numbers, also below 0),
    and no if it's in one of the two trails.
    """
    x, y = place
    if not (0 <= x < width and 0 <= y < height):
        return False
    return place not in trails["you"] and place not in trails["computer"]


def room(place: Place, trails: Trails, width: int, height: int) -> int:
    """How much room is there if you drive to this place? The number of free places that you can reach from there. The place itself counts, too.

    You get from one free place to the next over the four DIRECTIONS. Not over a corner. If the place itself isn't free, it's 0.
    """
    if not is_free(place, trails, width, height):
        return 0
    found, todo = {place}, [place]
    while todo:
        x, y = todo.pop()
        for dx, dy in DIRECTIONS.values():
            new = (x + dx, y + dy)
            if new not in found and is_free(new, trails, width, height):
                found.add(new)
                todo.append(new)
    return len(found)


def best_direction(name: str, trails: Trails, width: int, height: int) -> str:
    """Where should this driver go? name is "you" or "computer". Give back a key of DIRECTIONS.

    For each direction, look at the place next to the driver, and ask how much room there is. The most room wins.
    If several have the same room, take the one that comes first in DIRECTIONS. (Also if it's 0 everywhere.)
    """
    x, y = trails[name][-1]
    best, most = "", -1
    for direction, (dx, dy) in DIRECTIONS.items():
        size = room((x + dx, y + dy), trails, width, height)
        if size > most:
            best, most = direction, size
    return best


def drive(trails: Trails, directions: dict[str, str]) -> Trails:
    """Both drive one step at the same time. Give back a NEW dictionary with two NEW lists. The old trails stay as they are.

    directions says where they go: {"you": "left", "computer": "up"}. Each trail gets one more place at the end.
    Don't ask here whether the place is free: `result` does that afterwards.
    """
    after = {}
    for name, trail in trails.items():
        x, y = trail[-1]
        dx, dy = DIRECTIONS[directions[name]]
        after[name] = trail + [(x + dx, y + dy)]
    return after


def result(trails: Trails, width: int, height: int) -> str | None:
    """Both have just driven one step. Who has won? "you", "computer", "draw", or None if the game goes on.

    A driver has crashed if the last place of the trail isn't on the field, or if one of the two trails went through it before,
    or if both drivers are at the same place now. If one has crashed, the other one has won. If both have: "draw".
    """
    before = {name: trail[:-1] for name, trail in trails.items()}
    you, computer = trails["you"][-1], trails["computer"][-1]
    you_crash = you == computer or not is_free(you, before, width, height)
    computer_crash = you == computer or not is_free(computer, before, width, height)
    if you_crash and computer_crash:
        return "draw"
    if you_crash:
        return "computer"
    if computer_crash:
        return "you"
    return None
