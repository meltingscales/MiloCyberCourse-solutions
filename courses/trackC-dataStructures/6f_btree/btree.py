"""6f: a B-TREE (search + insert). This is how databases and file systems index data on disk.

A BST node has 1 key and 2 children. A B-tree node has MANY keys and children, so the tree is
very short and wide: a B-tree with a billion keys can be just 4-5 levels deep. Disks read
big blocks at a time, so fewer levels = fewer slow disk reads.

Rules for minimum degree t (we use the definition from the CLRS textbook, chapter 18):
  * every node has at most 2t-1 keys, kept in sorted order
  * every node except the root has at least t-1 keys
  * an internal node with k keys has exactly k+1 children; keys in children[i] are between keys[i-1] and keys[i]
  * ALL leaves are at the same depth (the tree grows at the ROOT, never at the leaves!)

Insert (the "split full nodes on the way down" method):
  1. If the root is full (2t-1 keys), split it: make a new root with the old root as its only child, then split that child.
  2. Walk down. Before stepping into a child that is full, SPLIT it: its middle key moves UP into the current node,
     and its left/right halves become two separate children.
  3. Insert the key into the leaf you end at.
Watch a visualization first: https://www.cs.usfca.edu/~galles/visualization/BTree.html
The grader checks the rules above after every insert, not the exact shape of your tree.
Duplicates: inserting an existing key does nothing.
"""


class BTreeNode:
    """GIVEN. Plain Python lists are fine inside a node (in a real database each node is one disk block)."""

    def __init__(self, leaf: bool = True) -> None:
        self.keys: list[int] = []
        self.children: "list[BTreeNode]" = []
        self.leaf = leaf


class BTree:
    def __init__(self, t: int = 2) -> None:
        if t < 2:
            raise ValueError("minimum degree t must be >= 2")
        self.t = t
        self.root = BTreeNode(leaf=True)

    def contains(self, key: int) -> bool:
        node = self.root
        while True:
            i = 0
            while i < len(node.keys) and key > node.keys[i]:
                i += 1
            if i < len(node.keys) and node.keys[i] == key:
                return True
            if node.leaf:
                return False
            node = node.children[i]

    def keys(self) -> list[int]:
        """All keys in sorted order."""
        out = []

        def walk(node: BTreeNode) -> None:
            for i, key in enumerate(node.keys):
                if not node.leaf:
                    walk(node.children[i])
                out.append(key)
            if not node.leaf:
                walk(node.children[-1])

        walk(self.root)
        return out

    def height(self) -> int:
        """Number of levels (a tree with just a root = 1)."""
        levels, node = 1, self.root
        while not node.leaf:
            node = node.children[0]
            levels += 1
        return levels

    def _split_child(self, parent: BTreeNode, i: int) -> None:
        """parent.children[i] is full (2t-1 keys). Split it in two and move its middle key up into parent."""
        t = self.t
        full = parent.children[i]
        right = BTreeNode(leaf=full.leaf)
        middle = full.keys[t - 1]
        right.keys = full.keys[t:]
        full.keys = full.keys[:t - 1]
        if not full.leaf:
            right.children = full.children[t:]
            full.children = full.children[:t]
        parent.keys.insert(i, middle)
        parent.children.insert(i + 1, right)

    def insert(self, key: int) -> None:
        if self.contains(key):
            return
        if len(self.root.keys) == 2 * self.t - 1:
            old = self.root
            self.root = BTreeNode(leaf=False)
            self.root.children.append(old)
            self._split_child(self.root, 0)
        node = self.root
        while not node.leaf:
            i = 0
            while i < len(node.keys) and key > node.keys[i]:
                i += 1
            if len(node.children[i].keys) == 2 * self.t - 1:
                self._split_child(node, i)
                if key > node.keys[i]:
                    i += 1
            node = node.children[i]
        i = 0
        while i < len(node.keys) and key > node.keys[i]:
            i += 1
        node.keys.insert(i, key)


if __name__ == "__main__":
    tree = BTree(t=2)
    for k in [10, 20, 5, 6, 12, 30, 7, 17, 3, 4, 2, 1]:
        tree.insert(k)
    print(tree.keys(), "height", tree.height(), "root keys", tree.root.keys)
