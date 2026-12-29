"""6c: a SINGLY LINKED LIST, from scratch.

Each Node holds a value and a pointer to the next node. The list remembers the FIRST node (head)
and, so that push_back is fast, the LAST node (tail). Draw it on paper before you code it!

    head -> [3] -> [7] -> [1] -> None
                           ^ tail

Big-O rules (the grader counts how many times your code follows `.next`):
  * push_front, push_back, pop_front, len()   must be O(1) (no walking the list)
  * find, remove, reverse                     are O(n)
No Python list/dict/deque as storage: only Nodes.
"""
from collections.abc import Iterator


class Node:
    """GIVEN, don't edit (the grader swaps in a version that counts .next reads)."""

    def __init__(self, value: object, next: "Node | None" = None) -> None:
        self.value = value
        self.next = next


class LinkedList:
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

    def push_front(self, value: object) -> None:
        self.head = Node(value, self.head)
        if self.tail is None:
            self.tail = self.head
        self._size += 1

    def push_back(self, value: object) -> None:
        node = Node(value)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def pop_front(self) -> object:
        """Remove and return the first value. IndexError if empty. Don't forget tail when it becomes empty!"""
        if self.head is None:
            raise IndexError("pop from empty LinkedList")
        node = self.head
        self.head = node.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return node.value

    def find(self, value: object) -> bool:
        node = self.head
        while node is not None:
            if node.value == value:
                return True
            node = node.next
        return False

    def remove(self, value: object) -> bool:
        """Remove the FIRST node holding value. Return True if something was removed."""
        prev, node = None, self.head
        while node is not None:
            if node.value == value:
                if prev is None:
                    self.head = node.next
                else:
                    prev.next = node.next
                if node is self.tail:
                    self.tail = prev
                self._size -= 1
                return True
            prev, node = node, node.next
        return False

    def reverse(self) -> None:
        """Reverse the list IN PLACE by re-pointing .next (don't create new nodes). Classic interview question!"""
        prev, node = None, self.head
        self.tail = self.head
        while node is not None:
            nxt = node.next
            node.next = prev
            prev, node = node, nxt
        self.head = prev


if __name__ == "__main__":
    ll = LinkedList()
    for v in (3, 7, 1):
        ll.push_back(v)
    ll.push_front(0)
    ll.reverse()
    print(list(ll), len(ll))  # [1, 7, 3, 0] 4
