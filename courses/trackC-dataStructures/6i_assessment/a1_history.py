"""C6i, version A, part 1: the history of a browser, with the buttons Back and Forward.

    h = History()
    h.visit("mail")
    h.visit("shop")
    h.visit("news")
    h.back()            # "shop"
    h.back()            # "mail"
    h.forward()         # "shop"
    h.visit("maps")     # we went on from shop, so news is forgotten
    h.pages()           # ["mail", "shop", "maps"]

Rules:
  * Pages live in Nodes, not in a Python list, tuple, dict or set.
  * visit, current, back and forward need only a few steps, no matter how many pages there are. The grader counts .next and .prev.
  * Only pages() may walk through the nodes, and it returns a normal list.

Try it:  py a1_history.py
"""


class Node:
    """GIVEN, don't edit (the grader swaps in a version that counts .next and .prev)."""

    def __init__(self, value: str) -> None:
        self.value = value
        self.prev: "Node | None" = None
        self.next: "Node | None" = None


class History:
    def __init__(self) -> None:
        self.first = None
        self.here = None

    def visit(self, page: str) -> None:
        """Go to a new page. Everything that was ahead of the current page is forgotten."""
        node = Node(page)
        if self.here is None:
            self.first = node
        else:
            self.here.next = node
            node.prev = self.here
        self.here = node

    def current(self) -> str | None:
        """The page you're on, or None before the first visit."""
        return None if self.here is None else self.here.value

    def back(self) -> str | None:
        """Go one page back, and return the page you're on now. On the first page (or before any visit) nothing moves."""
        if self.here is not None and self.here.prev is not None:
            self.here = self.here.prev
        return self.current()

    def forward(self) -> str | None:
        """Go one page forward, and return the page you're on now. On the last page (or before any visit) nothing moves."""
        if self.here is not None and self.here.next is not None:
            self.here = self.here.next
        return self.current()

    def pages(self) -> list[str]:
        """A list of all pages, the oldest first, also those ahead of the current one."""
        found, node = [], self.first
        while node is not None:
            found.append(node.value)
            node = node.next
        return found


if __name__ == "__main__":
    h = History()
    for page in ("mail", "shop", "news"):
        h.visit(page)
    print(h.back(), h.back(), h.forward())   # shop mail shop
    h.visit("maps")
    print(h.pages(), h.current())            # ['mail', 'shop', 'maps'] maps
