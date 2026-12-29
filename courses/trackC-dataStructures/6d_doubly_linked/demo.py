"""Demo for C6d: metro stations that know their neighbours on both sides."""


class Station:
    def __init__(self, name):
        self.name = name
        self.prev = None
        self.next = None


def connect(left, right):
    left.next = right
    right.prev = left


def ride(station):
    while station is not None:
        yield station.name
        station = station.next


def ride_back(station):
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
