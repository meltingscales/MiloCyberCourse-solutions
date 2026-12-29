"""L16, extras: optional, and not graded. Each of these three functions brings something to life:  py play.py

As long as they aren't written, the water stands still, it's always noon, and the little robot waits where it is.
"""
import math

Place = tuple[int, int, int]    # (x, y, z): a block, in whole numbers
World = dict[Place, str]        # which block is where


def flow(world: World) -> set[Place]:
    """Water runs. Which places get water next? Returns a set of places. play.py asks again and again, until nothing new comes.

    For every place with "water": is there air directly below it? Then the water goes there. If not, it goes to each of the four sides that has air.
    (The to-do list of L4 isn't needed, because play.py repeats the step. That's why you can watch the water run.)
    """
    new = set()
    for (x, y, z), block in world.items():
        if block != "water":
            continue
        if y > 0 and (x, y - 1, z) not in world:
            new.add((x, y - 1, z))
        elif y > 0:
            for place in ((x + 1, y, z), (x - 1, y, z), (x, y, z + 1), (x, y, z - 1)):
                if place not in world:
                    new.add(place)
    return new


def daylight(seconds: float) -> float:
    """How bright is it, this many seconds after the start? From 0.25 (midnight) to 1.0 (noon). One day lasts 240 seconds.

    A cosine goes up and down like this: 1 at the start, -1 after half a day, 1 again after a day. Bring it to the numbers from 0.25 to 1.0.
    """
    return 0.625 + 0.375 * math.cos(math.radians(seconds / 240 * 360))


def friend_step(world: World, friend: Place, you: Place) -> Place:
    """Somebody follows you. friend and you are places (whole numbers). Returns the friend's next place.

    Closer than 3 steps (x and z together): it stays. Otherwise, try the four places around it. On each, it may also go one up or one down.
    A place is possible if there's air, and a block under it. Take the one that's nearest to you.
    """
    def away(place: Place) -> int:
        return abs(place[0] - you[0]) + abs(place[2] - you[2])

    if away(friend) < 3:
        return friend
    x, y, z = friend
    best = friend
    for next_x, next_z in ((x + 1, z), (x - 1, z), (x, z + 1), (x, z - 1)):
        for next_y in (y + 1, y, y - 1):
            place = (next_x, next_y, next_z)
            if place not in world and (next_x, next_y - 1, next_z) in world and away(place) < away(best):
                best = place
    return best
