"""C6i, version A, part 2: a search tree of user names. A colleague wrote it, and the example at the end looks fine.
The reference: all four bugs are repaired.

What it should do:
  * insert(name)    puts a name in, and returns True. A name that's already there isn't put in again: then it returns False.
  * contains(name)  True or False, and it walks down only ONE path.
  * names()         a sorted list of all names
  * height()        the number of levels: 0 for an empty tree, 1 for a single name
  * first()         the first name in the alphabet, or None when the tree is empty
  * len(tree)       how many names

Three of the bugs give a wrong answer or a crash, but only with some names. One gives the right answer, and is much too slow.
The four are in four different methods. You don't need to change a line that has nothing to do with them. Try it:  py a2_fix_names.py
"""


class Node:
    """GIVEN, and right. (The grader swaps in a version that counts .left and .right.)"""

    def __init__(self, name: str) -> None:
        self.name = name
        self.left: "Node | None" = None
        self.right: "Node | None" = None


class NameTree:
    def __init__(self) -> None:
        self.root: Node | None = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def insert(self, name: str) -> bool:
        if self.root is None:
            self.root = Node(name)
            self._size += 1
            return True
        node = self.root
        while True:
            if name == node.name:
                return False
            if name < node.name:
                if node.left is None:
                    node.left = Node(name)
                    self._size += 1
                    return True
                node = node.left
            else:
                if node.right is None:
                    node.right = Node(name)
                    self._size += 1
                    return True
                node = node.right

    def contains(self, name: str) -> bool:
        return self._contains(self.root, name)

    def _contains(self, node: Node | None, name: str) -> bool:
        if node is None:
            return False
        if name == node.name:
            return True
        if name < node.name:
            return self._contains(node.left, name)
        return self._contains(node.right, name)

    def names(self) -> list[str]:
        found = []
        self._collect(self.root, found)
        return found

    def _collect(self, node: Node | None, found: list[str]) -> None:
        if node is not None:
            self._collect(node.left, found)
            found.append(node.name)
            self._collect(node.right, found)

    def height(self) -> int:
        return self._height(self.root)

    def _height(self, node: Node | None) -> int:
        if node is None:
            return 0
        return 1 + max(self._height(node.left), self._height(node.right))

    def first(self) -> str | None:
        node = self.root
        if node is None:
            return None
        while node.left is not None:
            node = node.left
        return node.name


if __name__ == "__main__":
    tree = NameTree()
    for name in ("mia", "ben", "ada"):
        tree.insert(name)
    print(tree.names(), len(tree), tree.height(), tree.first())   # ['ada', 'ben', 'mia'] 3 3 ada
    print(tree.contains("ben"), tree.contains("zoe"))             # True False
