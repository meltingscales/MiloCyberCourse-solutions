"""Prove that the grader catches typical wrong solutions of trackC, one at a time, and show the message the learner gets.

    python tools/prove_trackC.py ../MiloCyberCourse          # needs pytest; exit code 1 if a wrong solution passes

Each case takes the right file, changes one thing, and runs one test on it. The four bugs of each repair task (C6i) are here too, each one alone.
"""
import shutil
import sys
import tempfile
from pathlib import Path

import pytest

SOL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(sys.argv[1]).resolve() / "grader"))
import helpers  # noqa: E402

helpers.SOLUTIONS = SOL
import test_trackC_data_structures as T  # noqa: E402

quiet = lambda *_: None  # noqa: E731
line_a = ("History", "page", ["visit", "visit", "back", "back", "forward"], "pages")
line_b = ("Playlist", "song", ["add", "add", "next", "next", "previous", "remove_current"], "songs")
A1, A2, B1, B2 = (f"{T.C6I}/{n}.py" for n in ("a1_history", "a2_fix_names", "b1_playlist", "b2_fix_ports"))
folders = lambda name: lambda: T.test_C1c_folders(name)  # noqa: E731
rps = lambda name, need: lambda: T.test_C6h_rps(name, need, quiet)  # noqa: E731

CASES = [  # (file, what's wrong, the right text, the wrong text, the test)
    (T.ACC, "locks one too late", "self.failed >= self.limit", "self.failed > self.limit", T.test_C1a_account),
    (T.ACC, "goes on counting when locked", "        if self.locked:\n            return\n", "", T.test_C1a_account),
    (T.ACC, "right password doesn't reset", "        self.failed = 0\n        return True", "        return True", T.test_C1a_account),
    (T.ACC, "forgets return True", "        self.failed = 0\n        return True", "        self.failed = 0", T.test_C1a_account),
    (T.ACC, "self. is missing", "        self.failed = 0\n        self.locked = False\n\n    def wrong", "        failed = 0\n        self.locked = False\n\n    def wrong", T.test_C1a_account),
    (T.ACC, "self is missing in the parentheses", "def unlock(self)", "def unlock()", T.test_C1a_account),
    (T.ACC, "one list for all", "        self.accounts = []", "        self.accounts = SHARED", T.test_C1a_account_list),
    (T.ACC, "find returns the name", "return account\n", "return account.name\n", T.test_C1a_account_list),
    (T.ACC, "find gives up at the first one", "                return account\n        return None", "                return account\n            return None", T.test_C1a_account_list),
    (T.STEPS, "reads all, also after finding it, and gives the last", "            return i\n    return -1", "            found = i\n    return found if 'found' in dir() else -1", lambda: T.test_C1b_position(quiet)),
    (T.STEPS, "misses the last candidate", "while low <= high", "while low < high", lambda: T.test_C1b_position_sorted(quiet)),
    (T.STEPS, "never ends", "low = middle + 1", "low = middle", lambda: T.test_C1b_position_sorted(quiet)),
    (T.STEPS, "goes one by one", "    low, high = 0, len(names) - 1\n", "    return position(names, wanted)\n    low, high = 0, len(names) - 1\n", lambda: T.test_C1b_position_sorted(quiet)),
    (T.STEPS, "compares everything with everything", "    seen = set()\n", "    for i in range(len(names)):\n        for j in range(i):\n            if names[j] == names[i]:\n                return names[i]\n    return None\n    seen = set()\n", lambda: T.test_C1b_first_double(quiet)),
    (T.STEPS, "uses a slice", "    seen = set()\n", "    for i in range(len(names)):\n        if names[i] in names[:i]:\n            return names[i]\n    return None\n", lambda: T.test_C1b_first_double(quiet)),
    (T.FOLDERS, "only one level", "total += total_size(thing)", "pass", folders("total_size")),
    (T.FOLDERS, "throws the result away", "total += total_size(thing)", "total_size(thing)", folders("total_size")),
    (T.FOLDERS, "calls itself with the same folder", "total += total_size(thing)", "total += total_size(folder)", folders("total_size")),
    (T.FOLDERS, "forgets return", "    return total", "    print(total)", folders("total_size")),
    (T.FOLDERS, "counts instead of taking the deepest", "deepest = max(deepest, depth(thing))", "deepest += depth(thing)", folders("depth")),
    (T.FOLDERS, "starts at 0", "return 1 + deepest", "return deepest", folders("depth")),
    (T.FOLDERS, "loses the path", 'path + name + "/"', 'name + "/"', folders("find_files")),
    (T.FOLDERS, "append instead of extend", "found.extend(", "found.append(", folders("find_files")),
    (T.FOLDERS, "one list for all calls", "    found = []\n    for name, thing", "    found = SHARED\n    for name, thing", folders("find_files")),
    (T.DA, "grows by one", "self._resize(2 * len(self._data))\n        self._data[self._size]", "self._resize(1 + len(self._data))\n        self._data[self._size]", lambda: T.test_C6a_amortized(quiet)),
    (T.DA, "never grows", "        if self._size == len(self._data):\n            self._resize(2 * len(self._data))\n        self._data[self._size]", "        self._data[self._size]", T.test_C6a_behavior),
    (T.DA, "looks at the capacity, not the size", "if not 0 <= index < self._size:\n            raise IndexError(\"Dyn", "if not 0 <= index < len(self._data):\n            raise IndexError(\"Dyn", T.test_C6a_behavior),
    (T.DA, "no negative index", "            index += self._size\n", "            pass\n", T.test_C6a_behavior),
    (T.DA, "shifts from the wrong end", "for i in range(self._size, index, -1)", "for i in range(index + 1, self._size + 1)", T.test_C6a_behavior),
    (T.TUP, "starts with 0", "    lo = hi = None\n    for", "    lo = hi = 0\n    for", T.test_C6b_functions),
    (T.TUP, "returns a list", "return (lo, hi)", "return [lo, hi]", T.test_C6b_functions),
    (T.TUP, "one too far", "0 <= a < width", "0 <= a <= width", T.test_C6b_functions),
    (T.TUP, "x and y swapped", "x, y = cell", "y, x = cell", T.test_C6b_functions),
    (T.LL, "tail is forgotten", "        if self.head is None:\n            self.tail = None\n", "", T.test_C6c_behavior),
    (T.LL, "remove forgets the tail", "                if node is self.tail:\n                    self.tail = prev\n", "", T.test_C6c_behavior),
    (T.LL, "size is forgotten", "            self.tail = self.head\n        self._size += 1", "            self.tail = self.head", T.test_C6c_behavior),
    (T.LL, "reverse makes a ring", "        self.head = prev\n", "        self.head = prev\n        if self.tail: self.tail.next = self.head\n", T.test_C6c_behavior),
    (T.LL, "a loop without the next step", "                return True\n            node = node.next", "                return True", T.test_C6c_behavior),
    (T.LL, "no check for an empty list", "        if self.tail is None:\n            self.head = self.tail = node\n        else:\n            self.tail.next = node\n            self.tail = node", "        self.tail.next = node\n        self.tail = node", T.test_C6c_behavior),
    (T.LL, "walks to the end", "        node = Node(value)\n        if self.tail", "        node = Node(value)\n        last = self.head\n        while last is not None and last.next is not None:\n            last = last.next\n        if self.tail", lambda: T.test_C6c_big_o(quiet)),
    (T.DQ, "prev is forgotten", "            self.head.prev = node\n", "            pass\n", T.test_C6d_behavior),
    (T.DQ, "doesn't return the node", "        self.tail = node\n        self._size += 1\n        return node", "        self.tail = node\n        self._size += 1", T.test_C6d_behavior),
    (T.DQ, "remove forgets the tail", "            self.tail = node.prev\n", "            pass\n", T.test_C6d_behavior),
    (T.DQ, "searches for the node", "        if node.prev is None:\n            self.head", "        n = self.head\n        while n is not node:\n            n = n.next\n        if node.prev is None:\n            self.head", T.test_C6d_big_o),
    (T.BST, "doubles are counted", "            if key == node.key:\n                return False\n            side", "            side", T.test_C6e_behavior),
    (T.BST, "height of one node is 0", "return 0 if node is None else 1 +", "return -1 if node is None else 1 +", T.test_C6e_behavior),
    (T.BST, "removes both children's side", "            if node.left is None:\n                return node.right, True", "            if node.left is None:\n                return None, True", T.test_C6e_behavior),
    (T.BST, "takes the biggest of the left side", "            node.key = successor.key\n            node.right, _ = delete(node.right, successor.key)",
     "            successor = node.left\n            while successor.right is not None:\n                successor = successor.right\n            node.key = successor.key\n            node.left, _ = delete(node.left, successor.key)", T.test_C6e_behavior),
    (T.BST, "min of an empty tree", "        if self.root is None:\n            raise ValueError(\"min() of empty BST\")\n", "", T.test_C6e_behavior),
    (T.BST, "searches everything", "        node = self.root\n        while node is not None:", "        return key in self.inorder()\n        node = self.root\n        while node is not None:", lambda: T.test_C6e_big_o(quiet)),
    (T.BT, "never splits", "if len(node.children[i].keys) == 2 * self.t - 1:", "if False:", lambda: T.test_C6f_btree(2, quiet)),
    (T.BT, "the middle key stays below too", "right.keys = full.keys[t:]", "right.keys = full.keys[t - 1:]", lambda: T.test_C6f_btree(2, quiet)),
    (T.BT, "children aren't shared out", "        if not full.leaf:\n            right.children = full.children[t:]\n            full.children = full.children[:t]\n", "", lambda: T.test_C6f_btree(2, quiet)),
    (T.BT, "goes left after a split", "                if key > node.keys[i]:\n                    i += 1\n            node", "            node", lambda: T.test_C6f_btree(2, quiet)),
    (T.BT, "doubles go in", "        if self.contains(key):\n            return\n", "", lambda: T.test_C6f_btree(3, quiet)),
    (T.SNAKE, "crashes into the leaving tail", "(eating or new_head != self.body[-1])", "True", T.test_C6g_rules),
    (T.SNAKE, "can turn back", " and direction != OPPOSITE[self.direction]", "", T.test_C6g_rules),
    (T.SNAKE, "occupied isn't kept up", "        self.occupied.add(new_head)\n", "", T.test_C6g_rules),
    (T.SNAKE, "food may be on the snake", " if (x, y) not in self.occupied)", ")", T.test_C6g_rules),
    (T.SNAKE, "no wall at the bottom", "0 <= new_head[1] < self.height", "0 <= new_head[1]", lambda: T.test_C6g_random(11)),
    (T.SNAKE, "a step after the end", "        if self.game_over:\n            return\n", "", T.test_C6g_rules),
    (T.RPS, "only beats the favorite", "        self.last_candidates = self._candidates(my_history, their_history)\n", "        return COUNTER[self._frequency(their_history) or 'R']\n", rps("cycler", 0.25)),
    (T.RPS, "forgets the first round", "        if their_history and self.last_candidates:", "        their_history[-1]\n        if their_history and self.last_candidates:", rps("rock", 0.25)),
    (T.RPS, "returns a word", "return self.last_candidates[best]", "return 'rock'", rps("rock", 0.25)),
    (A1, "new pages don't know the one before", "            node.prev = self.here\n", "", lambda: T.grade_line(A1, *line_a)),
    (A1, "back runs off the first page", " and self.here.prev is not None", "", lambda: T.grade_line(A1, *line_a)),
    (A1, "walks to the last page", "        node = Node(page)\n", "        node = Node(page)\n        n = self.first\n        while n is not None:\n            n = n.next\n", lambda: T.grade_line(A1, *line_a)),
    (A1, "adds at the end instead of forgetting", "        if self.here is None:\n            self.first = node\n        else:", "        while self.here and self.here.next:\n            self.here = self.here.next\n        if self.here is None:\n            self.first = node\n        else:", lambda: T.grade_line(A1, *line_a)),
    (B1, "removing the last song leaves last", "            self.last = node.prev\n", "            pass\n", lambda: T.grade_line(B1, *line_b)),
    (B1, "removing the last song leaves nothing", "node.next if node.next is not None else node.prev", "node.next", lambda: T.grade_line(B1, *line_b)),
    (B1, "removing doesn't fix prev", "            node.next.prev = node.prev\n", "            pass\n", lambda: T.grade_line(B1, *line_b)),
    (A2, "PLANTED doubles", "            if name == node.name:\n                return False\n", "", lambda: T.grade_tree(A2)),
    (A2, "PLANTED searches both sides", "        if name < node.name:\n            return self._contains(node.left, name)\n        return self._contains(node.right, name)",
     "        return self._contains(node.left, name) or self._contains(node.right, name)", lambda: T.grade_tree(A2)),
    (A2, "PLANTED height adds", "1 + max(self._height(node.left), self._height(node.right))", "1 + self._height(node.left) + self._height(node.right)", lambda: T.grade_tree(A2)),
    (A2, "PLANTED first() of an empty tree", "        if node is None:\n            return None\n        while", "        while", lambda: T.grade_tree(A2)),
    (B2, "PLANTED grows by one", "len(self._data) * 2", "len(self._data) + 1", lambda: T.grade_sorted(B2)),
    (B2, "PLANTED doubles", "        if place < self._size and self._data[place] == port:\n            return False\n", "", lambda: T.grade_sorted(B2)),
    (B2, "PLANTED misses the last candidate", "while low <= high", "while low < high", lambda: T.grade_sorted(B2)),
    (B2, "PLANTED biggest() of an empty box", "        if self._size == 0:\n            return None\n", "", lambda: T.grade_sorted(B2)),
]


def main() -> int:
    passed = []
    with tempfile.TemporaryDirectory() as temp:
        helpers.ROOT = Path(temp)
        shutil.copytree(SOL / T.P, helpers.ROOT / T.P)
        for rel, what, right, wrong, test in CASES:
            path, text = helpers.ROOT / rel, (SOL / rel).read_text(encoding="utf-8")
            assert text.count(right) == 1, f"{rel}, {what}: the text to change is there {text.count(right)} times"
            path.write_text(text.replace(right, wrong) + "\nSHARED = []\n", encoding="utf-8")
            try:
                test()
            except (AssertionError, pytest.fail.Exception) as err:
                print(f"{Path(rel).name}, {what}\n    {str(err).splitlines()[0]}")
            else:
                passed.append(f"{rel}: {what}")
                print(f"{Path(rel).name}, {what}\n    NOT CAUGHT")
            path.write_text(text, encoding="utf-8")
    print(f"{len(CASES)} wrong solutions, {len(passed)} not caught", *passed, sep="\n")
    return bool(passed)


if __name__ == "__main__":
    sys.exit(main())
