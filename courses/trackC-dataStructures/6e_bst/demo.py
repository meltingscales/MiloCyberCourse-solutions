"""Demo for C6e: a tree of animals, built by hand."""


class Animal:
    def __init__(self, name: str, left: "Animal | None" = None, right: "Animal | None" = None) -> None:
        self.name = name
        self.left = left
        self.right = right


def show(node: Animal | None, level: int = 0) -> None:
    """The node, then everything below it, further to the right."""
    if node is None:
        return
    print("    " * level + node.name)
    show(node.left, level + 1)
    show(node.right, level + 1)


def how_many(node: Animal | None) -> int:
    if node is None:
        return 0
    return 1 + how_many(node.left) + how_many(node.right)


def steps_to(node: Animal, wanted: str) -> int:
    """How many nodes do we look at on the way down to this name?"""
    steps = 1
    while node.name != wanted:
        node = node.left if wanted < node.name else node.right
        steps += 1
    return steps


tree = Animal("horse",
              Animal("cat", Animal("bee"), Animal("fox")),
              Animal("owl", None, Animal("wolf")))
chain = Animal("bee", None, Animal("cat", None, Animal("fox", None, Animal("horse", None, Animal("owl", None, Animal("wolf"))))))

show(tree)
print("animals in the tree:", how_many(tree), " in the chain:", how_many(chain))
print("steps to the wolf in the tree:", steps_to(tree, "wolf"))
print("steps to the wolf in the chain:", steps_to(chain, "wolf"))
