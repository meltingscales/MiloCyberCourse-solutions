"""Demo for C6d: metro stations that know their neighbours on both sides."""
from collections.abc import Iterator


class Station:
    def __init__(self, name: str) -> None:
        self.name = name
        self.prev: "Station | None" = None
        self.next: "Station | None" = None


def connect(left: Station, right: Station) -> None:
    left.next = right
    right.prev = left


def ride(station: Station | None) -> Iterator[str]:
    while station is not None:
        yield station.name
        station = station.next


def ride_back(station: Station | None) -> Iterator[str]:
    while station is not None:
        yield station.name
        station = station.prev


harbour, museum, market, airport = Station("Harbour"), Station("Museum"), Station("Market"), Station("Airport")
connect(harbour, museum)
connect(museum, market)
connect(market, airport)
print(list(ride(harbour)))
print(list(ride_back(airport)))

# The museum station closes. Nobody has to search for its neighbours: it knows them.
print("the neighbours are", museum.prev.name, "and", museum.next.name)
connect(museum.prev, museum.next)
print(list(ride(harbour)))
print(list(ride_back(airport)))
