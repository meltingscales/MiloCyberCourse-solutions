"""6a: build Python's `list` yourself: a DYNAMIC ARRAY.

Real memory comes in fixed-size blocks: you can't make an array longer after you create it.
A dynamic array fakes growing: when it's full, it allocates a BIGGER FixedArray and copies everything over.

The trick that makes append() fast: when full, DOUBLE the capacity (don't just add 1).
Copying is expensive, but doubling means it happens rarely, so append() is O(1) *on average* ("amortized").
The grader counts every write into FixedArray, so growing by +1 each time (O(n) per append) will FAIL.

Rules:
  * Store items ONLY in FixedArray objects. No Python list / tuple / dict as storage (the grader checks).
  * Start with capacity 1.
  * len() must be O(1): keep a counter, don't count items.

Try it:  python dynamic_array.py
"""
from collections.abc import Iterator


class FixedArray:
    """GIVEN, don't edit (the grader swaps in a copy that counts reads and writes).
    A block of `capacity` slots, all None at first. It can't grow or shrink."""

    def __init__(self, capacity: int) -> None:
        self._slots: list[object] = [None] * capacity

    def __len__(self) -> int:
        return len(self._slots)

    def __getitem__(self, index: int) -> object:
        if not 0 <= index < len(self._slots):
            raise IndexError(index)
        return self._slots[index]

    def __setitem__(self, index: int, value: object) -> None:
        if not 0 <= index < len(self._slots):
            raise IndexError(index)
        self._slots[index] = value


class DynamicArray:
    def __init__(self) -> None:
        self._data = FixedArray(1)
        self._size = 0

    @property
    def capacity(self) -> int:
        return len(self._data)

    def __len__(self) -> int:
        return self._size

    def _resize(self, new_capacity: int) -> None:
        """Allocate a new FixedArray(new_capacity) and copy the items over."""
        new = FixedArray(new_capacity)
        for i in range(self._size):
            new[i] = self._data[i]
        self._data = new

    def append(self, value: object) -> None:
        """Add to the end. If full, double the capacity first."""
        if self._size == len(self._data):
            self._resize(2 * len(self._data))
        self._data[self._size] = value
        self._size += 1

    def __getitem__(self, index: int) -> object:
        """a[i]. Support negative indexes like Python (-1 = last). Raise IndexError if out of range."""
        return self._data[self._index(index)]

    def _index(self, index: int) -> int:
        if index < 0:
            index += self._size
        if not 0 <= index < self._size:
            raise IndexError("DynamicArray index out of range")
        return index

    def __setitem__(self, index: int, value: object) -> None:
        """a[i] = value. Same index rules as __getitem__."""
        self._data[self._index(index)] = value

    def pop(self) -> object:
        """Remove and return the LAST item. IndexError if empty. (No need to shrink.)"""
        if self._size == 0:
            raise IndexError("pop from empty DynamicArray")
        self._size -= 1
        value = self._data[self._size]
        self._data[self._size] = None
        return value

    def insert(self, index: int, value: object) -> None:
        """Insert before position index (0 <= index <= len), shifting later items right. O(n), that's fine."""
        if not 0 <= index <= self._size:
            raise IndexError("insert index out of range")
        if self._size == len(self._data):
            self._resize(2 * len(self._data))
        for i in range(self._size, index, -1):
            self._data[i] = self._data[i - 1]
        self._data[index] = value
        self._size += 1

    def __iter__(self) -> Iterator[object]:
        for i in range(self._size):
            yield self._data[i]


if __name__ == "__main__":
    a = DynamicArray()
    for i in range(10):
        a.append(i * i)
        print(f"len={len(a):2}  capacity={a.capacity:2}")
    a.insert(0, "first")
    print(list(a), a[-1], a.pop())
