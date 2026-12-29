"""6d: a DOUBLY LINKED LIST used as a DEQUE (double-ended queue), from scratch.

Each node points both ways (prev and next), so you can add/remove at BOTH ends in O(1),
and remove a node you already hold in O(1). Python's collections.deque works like this inside.

    None <- [a] <-> [b] <-> [c] -> None
            head            tail

Big-O rules (the grader counts .next/.prev reads):
  * push_front, push_back, pop_front, pop_back, len()   O(1)
  * remove_node(node)                                    O(1): you already have the node!
No Python list/dict/deque as storage.
"""
from collections.abc import Iterator


class Node:
    """GIVEN, don't edit (the grader swaps in a version that counts .next/.prev reads)."""

    def __init__(self, value: object) -> None:
        self.value = value
        self.prev: "Node | None" = None
        self.next: "Node | None" = None


class Deque:
    def __init__(self) -> None:
        self.head: Node | None = None
        self.tail: Node | None = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[object]:
        node = self.head
        while node is not None:
            yield node.value
            node = node.next

    def __reversed__(self) -> Iterator[object]:
        node = self.tail
        while node is not None:
            yield node.value
            node = node.prev

    def push_front(self, value: object) -> Node:
        """Add at the front and RETURN the new node (so callers can remove it later in O(1))."""
        node = Node(value)
        node.next = self.head
        if self.head is None:
            self.tail = node
        else:
            self.head.prev = node
        self.head = node
        self._size += 1
        return node

    def push_back(self, value: object) -> Node:
        node = Node(value)
        node.prev = self.tail
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self._size += 1
        return node

    def pop_front(self) -> object:
        """Remove and return the first value. IndexError if empty."""
        if self.head is None:
            raise IndexError("pop from empty Deque")
        node = self.head
        self.remove_node(node)
        return node.value

    def pop_back(self) -> object:
        if self.tail is None:
            raise IndexError("pop from empty Deque")
        node = self.tail
        self.remove_node(node)
        return node.value

    def remove_node(self, node: Node) -> None:
        """Unlink `node` (which is in this deque). Handle: it's the head, the tail, both, or in the middle."""
        if node.prev is None:
            self.head = node.next
        else:
            node.prev.next = node.next
        if node.next is None:
            self.tail = node.prev
        else:
            node.next.prev = node.prev
        node.prev = node.next = None
        self._size -= 1


if __name__ == "__main__":
    d = Deque()
    middle = None
    for v in "abcde":
        n = d.push_back(v)
        if v == "c":
            middle = n
    d.remove_node(middle)
    print(list(d), list(reversed(d)), d.pop_front(), d.pop_back(), len(d))  # [a b d e] [e d b a] a e 2
