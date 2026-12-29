"""C6i, version B, part 2: a sorted array of port numbers. A colleague wrote it, and the example at the end looks fine.
The reference: all four bugs are repaired.

What it should do:
  * add(port)       puts a port in at the right place, and returns True. A port that's already there isn't put in again: then it returns False.
  * contains(port)  True or False. It halves the part where the port can still be.
  * ports()         a normal list of all ports, from small to big
  * biggest()       the biggest port, or None when there are none
  * len(box)        how many ports

Three of the bugs give a wrong answer or a crash, but only with some ports. One gives the right answer, and is much too slow.
The four are in four different methods. You don't need to change a line that has nothing to do with them. Try it:  py b2_fix_ports.py
"""


class FixedArray:
    """GIVEN, and right. (The grader swaps in a version that counts the writes.)"""

    def __init__(self, capacity: int) -> None:
        self._slots: list[int | None] = [None] * capacity

    def __len__(self) -> int:
        return len(self._slots)

    def __getitem__(self, index: int) -> int | None:
        if not 0 <= index < len(self._slots):
            raise IndexError(index)
        return self._slots[index]

    def __setitem__(self, index: int, value: int) -> None:
        if not 0 <= index < len(self._slots):
            raise IndexError(index)
        self._slots[index] = value


class SortedPorts:
    def __init__(self) -> None:
        self._data = FixedArray(1)
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def _make_room(self) -> None:
        """When the array is full, move everything into a bigger one."""
        if self._size < len(self._data):
            return
        bigger = FixedArray(len(self._data) * 2)
        for i in range(self._size):
            bigger[i] = self._data[i]
        self._data = bigger

    def add(self, port: int) -> bool:
        place = 0
        while place < self._size and self._data[place] < port:
            place += 1
        if place < self._size and self._data[place] == port:
            return False
        self._make_room()
        for i in range(self._size, place, -1):
            self._data[i] = self._data[i - 1]
        self._data[place] = port
        self._size += 1
        return True

    def contains(self, port: int) -> bool:
        low, high = 0, self._size - 1
        while low <= high:
            middle = (low + high) // 2
            if self._data[middle] == port:
                return True
            if self._data[middle] < port:
                low = middle + 1
            else:
                high = middle - 1
        return False

    def ports(self) -> list[int]:
        found = []
        for i in range(self._size):
            found.append(self._data[i])
        return found

    def biggest(self) -> int | None:
        if self._size == 0:
            return None
        return self._data[self._size - 1]


if __name__ == "__main__":
    box = SortedPorts()
    for port in (443, 22, 80):
        box.add(port)
    print(box.ports(), len(box), box.biggest())   # [22, 80, 443] 3 443
    print(box.contains(80), box.contains(8080))   # True False
