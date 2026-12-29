"""Demo for C6c: a train. Each wagon knows only the next one."""
from collections.abc import Iterator


class Wagon:
    def __init__(self, load: str, next: "Wagon | None" = None) -> None:
        self.load = load
        self.next = next


def show(first: Wagon | None) -> None:
    wagon = first
    while wagon is not None:
        print(f"[{wagon.load}]", end=" -> ")
        wagon = wagon.next
    print("None")


def count_down(n: int) -> Iterator[int]:
    while n > 0:
        yield n
        n -= 1


# Build it from the back: the last wagon has nobody behind it.
coal = Wagon("coal")
milk = Wagon("milk", coal)
mail = Wagon("mail", milk)
show(mail)

# A new wagon between mail and milk: first hook up the new one, then change the old one.
cars = Wagon("cars")
cars.next = mail.next
mail.next = cars
show(mail)
print("steps to the coal: mail.next.next.next is", mail.next.next.next.load)

for number in count_down(3):
    print("yield gives", number)
print(list(count_down(5)))
