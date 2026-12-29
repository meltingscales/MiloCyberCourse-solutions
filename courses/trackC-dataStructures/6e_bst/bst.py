"""6e: a BINARY SEARCH TREE, from scratch.

Every node has up to two children. Everything in the LEFT subtree is smaller than the node,
everything in the RIGHT subtree is bigger. So searching is like a guessing game:
each comparison throws away half the tree (when it's balanced): O(log n).

            8
          /   \\
         3     10
        / \\      \\
       1   6      14

Rules:
  * No duplicate keys: insert() of an existing key does nothing and returns False.
  * contains() must only walk ONE path from the root (the grader counts .left/.right reads).
  * height(): empty tree = 0, a single node = 1.
  * remove() of a node with two children: replace its key with the smallest key in its RIGHT subtree
    (the "in-order successor"), then remove that node instead. Draw this one on paper!
Recursion makes trees much easier: a tree is a node plus two smaller trees.
"""


class Node:
    """GIVEN, don't edit (the grader swaps in a version that counts .left/.right reads)."""

    def __init__(self, key: int) -> None:
        self.key = key
        self.left: "Node | None" = None
        self.right: "Node | None" = None


class BST:
    def __init__(self) -> None:
        self.root: Node | None = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def insert(self, key: int) -> bool:
        if self.root is None:
            self.root = Node(key)
            self._size = 1
            return True
        node = self.root
        while True:
            if key == node.key:
                return False
            side = "left" if key < node.key else "right"
            child = getattr(node, side)
            if child is None:
                setattr(node, side, Node(key))
                self._size += 1
                return True
            node = child

    def contains(self, key: int) -> bool:
        node = self.root
        while node is not None:
            if key == node.key:
                return True
            node = node.left if key < node.key else node.right
        return False

    def min(self) -> int:
        """Smallest key. ValueError if empty."""
        if self.root is None:
            raise ValueError("min() of empty BST")
        node = self.root
        while node.left is not None:
            node = node.left
        return node.key

    def max(self) -> int:
        if self.root is None:
            raise ValueError("max() of empty BST")
        node = self.root
        while node.right is not None:
            node = node.right
        return node.key

    def inorder(self) -> list[int]:
        """All keys in sorted order (left subtree, node, right subtree)."""
        out = []

        def walk(node: Node | None) -> None:
            if node is not None:
                walk(node.left)
                out.append(node.key)
                walk(node.right)

        walk(self.root)
        return out

    def height(self) -> int:
        def h(node: Node | None) -> int:
            return 0 if node is None else 1 + max(h(node.left), h(node.right))

        return h(self.root)

    def remove(self, key: int) -> bool:
        """Remove key if present; return True if it was removed. Cases: leaf, one child, two children."""
        def delete(node: Node | None, key: int) -> tuple[Node | None, bool]:
            if node is None:
                return None, False
            if key < node.key:
                node.left, removed = delete(node.left, key)
                return node, removed
            if key > node.key:
                node.right, removed = delete(node.right, key)
                return node, removed
            if node.left is None:
                return node.right, True
            if node.right is None:
                return node.left, True
            successor = node.right
            while successor.left is not None:
                successor = successor.left
            node.key = successor.key
            node.right, _ = delete(node.right, successor.key)
            return node, True

        self.root, removed = delete(self.root, key)
        if removed:
            self._size -= 1
        return removed


if __name__ == "__main__":
    t = BST()
    for k in (8, 3, 10, 1, 6, 14, 4, 7, 13):
        t.insert(k)
    print(t.inorder(), t.height(), t.contains(6), t.remove(3), t.inorder())
