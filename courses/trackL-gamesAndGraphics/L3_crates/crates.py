"""L3: the rules of the crates game. Fill in the five functions, then play:  py play.py

A place is a tuple (x, y). x grows to the right, y grows DOWN. (0, 0) is the corner at the top left.

level   what never changes: a dictionary with two sets of places
            level["walls"]     {(0, 0), (1, 0), ...}
            level["goals"]     where the crates have to go
state   what changes with each step: a dictionary
            state["player"]    one place
            state["crates"]    a set of places
"""

Place = tuple[int, int]         # (x, y)
Level = dict[str, set[Place]]   # "walls" and "goals"
State = dict                    # "player" is one place, "crates" is a set of places
DIRECTIONS = {"left": (-1, 0), "right": (1, 0), "up": (0, -1), "down": (0, 1)}


def next_place(place: Place, direction: str) -> Place:
    """The place next to this one. next_place((3, 1), "down") gives (3, 2). direction is a key of DIRECTIONS."""
    x, y = place
    dx, dy = DIRECTIONS[direction]
    return (x + dx, y + dy)


def can_move(level: Level, state: State, direction: str) -> bool:
    """May the player go one step in this direction? Give back True or False, and change nothing.

    A wall: no.   A crate: only if the place BEHIND it has no wall and no other crate.   Otherwise: yes.
    """
    front = next_place(state["player"], direction)
    if front in level["walls"]:
        return False
    if front in state["crates"]:
        behind = next_place(front, direction)
        return behind not in level["walls"] and behind not in state["crates"]
    return True


def move(level: Level, state: State, direction: str) -> State:
    """Do the step, and give back a NEW state. The old state must stay as it is, because undo needs it.

    If the step isn't possible, give back the old state. If there's a crate in front, it moves one place on, too.
    """
    if not can_move(level, state, direction):
        return state
    front = next_place(state["player"], direction)
    crates = set(state["crates"])
    if front in crates:
        crates.discard(front)
        crates.add(next_place(front, direction))
    return {"player": front, "crates": crates}


def is_solved(level: Level, state: State) -> bool:
    """True if there is a crate on every goal. (Every level has as many crates as goals.)"""
    return state["crates"] == level["goals"]


def undo(history: list[State]) -> None:
    """history is a list of states. The last one is the state that we see now. Take it away, so that the one before it counts again.

    The first state always stays, however often somebody presses undo. This function changes the list, and gives nothing back.
    """
    if len(history) > 1:
        history.pop()
