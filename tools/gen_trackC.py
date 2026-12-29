"""Generate trackC's question files: the quick quiz of each lesson, and the assessment (6i) in two versions.

    python tools/gen_trackC.py ../MiloCyberCourse        # writes the learner copies there, and the references here

The .py references are written by hand. In an accepted answer, | separates alternatives. CODE holds the answers that Python itself can give:
they're checked on each run.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
COURSE = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(HERE / "tools")]
from gen_course01 import answers_file, write  # noqa: E402

T = "courses/trackC-dataStructures"

QUIZ = {
    "1a_classes": [
        ("q1", "a = Door() and b = Door(). Now a.open() changes a.is_open to True. Is b open too? (yes or no)", "no", "The idea, part 1: how many filled-in forms are there?"),
        ("q2", "Which method runs by itself when you write   Door(\"cellar\") ?", "__init__ | __init__() | init", "The idea, part 2: who fills in the form?"),
        ("q3", "The class Lamp has   def dim(self, percent):   and you write   desk.dim(20)   . What is self?\n  a) 20   b) desk   c) the class Lamp", "b", "The idea, part 3: look at what stands in front of the dot."),
        ("q4", "x = Box()   y = x   y.put(\"pen\")   Is the pen in x too? (yes or no)", "yes", "The idea, part 4: how often was a class called?"),
        ("q5", "Which method do you write, so that len(box) works for your own class?", "__len__ | __len__() | __len__(self)", "The idea, part 5: the names with two underscores on each side."),
    ],
    "1b_counting_steps": [
        ("q1", "A program goes through all n lines of a file, and then through all of them once more. What is that?\n  a) O(1)   b) O(n)   c) O(n^2)", "b", "The idea, part 2: which details don't count?"),
        ("q2", "A job is O(n^2). With 1,000 names it takes 1 second. About how many seconds does it take with 3,000 names?", "9 | 9 seconds | nine", "The idea, part 2: what happened to the steps when n doubled? Now it's three times as big."),
        ("q3", "A sorted list has 1,000,000 names. You halve it again and again. About how many looks into the middle do you need?\n  a) 20   b) 1,000   c) 500,000", "a", "The idea, part 3: 1,000 names needed about 10, and 1,000,000 is 1,000 times 1,000."),
        ("q4", "Can you search by halving in a list that isn't sorted? (yes or no)", "no", "The idea, part 3: why may you throw one half away?"),
        ("q5", "low is 0 and high is 10. The name in the middle comes before the one you want. What is low now?", "6 | six", "The idea, part 3: the middle itself is ruled out too."),
        ("q6", "You ask   if name in blocked:   for thousands of names. What should blocked be? (list / set / string)", "set | a set", "The idea, part 4: which one answers in one step?"),
    ],
    "1c_recursion": [
        ("q1", "Here is a function:\n  def f(n):\n      if n == 0:\n          return 0\n      return 2 + f(n - 1)\nWhat is f(4)?", "8 | eight", "The idea, part 3: write down every call, down to 0, and then go back up."),
        ("q2", "What do you call the case that returns without calling the function again? (two words)", "base case | the base case | base-case", "The idea, part 2: the first of the two halves."),
        ("q3", "Here is a function:\n  def g(n):\n      return 1 + g(n - 1)\nWhat happens when you call g(3)?\n  a) it returns 3   b) it stops with a RecursionError   c) it returns 0", "b", "The idea, part 2: which half is missing?"),
        ("q4", "f(2) calls f(1), and f(1) calls f(0). Which of the three is the first to finish? Write it like f(2).", "f(0)", "The idea, part 3: who is waiting for whom?"),
        ("q5", "Here is a function:\n  def count(x):\n      if not isinstance(x, list):\n          return 1\n      total = 0\n      for part in x:\n          count(part)\n      return total\nWhy is the answer 0 for every list?\n  a) the base case is missing   b) lists can't hold lists   c) nobody adds up what the calls return", "c", "The idea, part 4: where does the result of a call go?"),
    ],
    "6a_dynamic_array": [
        ("q1", "The capacity is 8 and the size is 5. How many more values fit in before anything has to be copied?", "3 | three", "The idea, part 1: two different numbers."),
        ("q2", "Now both are 16, and you append one more value. The array doubles. How many old values are copied?", "16 | sixteen", "The idea, part 2: what has to move into the new block?"),
        ("q3", "And what is the capacity after that?", "32", "The idea, part 2: twice as big."),
        ("q4", "Why is doubling better than making the block one bigger each time?\n  a) it needs less memory   b) copying happens more and more rarely   c) the values stay sorted", "b", "The idea, part 2: compare the columns of the table."),
        ("q5", "An array has 6 values, and you insert one at index 2. How many values have to move?", "4 | four", "The idea, part 3: count those at index 2 and after it."),
        ("q6", "An array has 4 values. Which index does a[-1] mean?", "3 | three", "The idea, part 3: size plus the negative number."),
    ],
    "6b_tuples": [
        ("q1", "point = (7, 2)   x, y = point   What is y?", "2 | two", "The idea, part 1: unpacking goes from left to right."),
        ("q2", "a = 1   b = 5   a, b = b, a   What is a now?", "5 | five", "The idea, part 1: the whole right side is read first."),
        ("q3", "Which one can be a key in a dictionary?\n  a) [1, 2]   b) (1, 2)   c) {1, 2}", "b", "The idea, part 3: which of them never changes?"),
        ("q4", "Why can't a list be a key?\n  a) it could change, and then its hash wouldn't fit any more   b) it's too long   c) it has an order", "a", "The idea, part 3: what does a dictionary do with the hash?"),
        ("q5", "On a grid, x grows to the right and y grows DOWN. Which cell is directly above (4, 2)? Write it like (4, 2).", "(4, 1) | (4,1) | 4, 1 | 4,1", "The idea, part 4: which of the two numbers changes, and does it get smaller or bigger?"),
    ],
    "6c_singly_linked": [
        ("q1", "You want the 500th value of a linked list. How many links do you follow?\n  a) 1   b) about 500   c) none", "b", "The idea, part 2: is there a way to jump?"),
        ("q2", "You put a new node in front. What do you do first?\n  a) let head point to the new node   b) let the new node's next point to the old head", "b", "The idea, part 3: what would be lost the other way round?"),
        ("q3", "The list is A -> B -> C, and you remove B. Whose next do you change? (A / B / C)", "A", "The idea, part 3: who points at B?"),
        ("q4", "A list has one node, and you take it out. head is None now. What else has to be None?", "tail | self.tail | the tail | ll.tail", "The idea, part 2: the list remembers two nodes."),
        ("q5", "Here is a function:\n  def two():\n      yield 5\n      yield 8\nWhat does   list(two())   give?", "[5, 8] | [5,8] | 5, 8 | 5 8 | 5,8", "The idea, part 5: each yield hands out one value."),
    ],
    "6d_doubly_linked": [
        ("q1", "You remove a node from the middle. In how many OTHER nodes does a link change?", "2 | two", "The idea, part 2: both neighbours."),
        ("q2", "node.prev is None. What is this node?\n  a) the head   b) the tail   c) one in the middle", "a", "The idea, part 3: who has nobody in front?"),
        ("q3", "A deque has one value, and you call pop_back(). What is head after that?", "None", "The idea, part 3: the last row of the table."),
        ("q4", "Removing a node you hold is O(1) here, but O(n) in a singly linked list. Why?\n  a) the list is shorter   b) the node knows the one before it   c) the values are sorted", "b", "The idea, part 2: whose next has to change, and how do you find it?"),
        ("q5", "push_front(1), push_front(2), push_back(3). What's in the deque, from the front? Write the three numbers.", "2 1 3 | 2, 1, 3 | 2,1,3 | 213 | [2, 1, 3] | [2,1,3]", "The idea, part 4: draw it after each step."),
    ],
    "6e_bst": [
        ("q1", "The root is 50, with 30 on the left and 70 on the right. Where does 60 go?\n  a) to the right of 30   b) to the left of 70   c) to the right of 70", "b", "The idea, part 2: compare with 50 first, then with the next one."),
        ("q2", "You put 1, 2, 3, 4 and 5 into an empty tree, in this order. How high is it?", "5 | five", "The idea, part 3: draw where each of them goes."),
        ("q3", "Which order gives you all keys sorted?\n  a) node, left, right   b) left, right, node   c) left, node, right", "c", "The idea, part 4: what's smaller comes first."),
        ("q4", "The left side of a node has height 2, and the right side has height 4. What is the height of the tree from this node on?", "5 | five", "The idea, part 4: the higher side counts, and the node itself."),
        ("q5", "You remove 20, which has two children. On its right side are 25, 22 and 28. Which key takes the place of 20?", "22", "The idea, part 5: which of them is next in the order after 20?"),
        ("q6", "A balanced tree has 1,000 keys, then 2,000. How many more steps does a search need?\n  a) about 1   b) about 2 times as many   c) 1,000", "a", "The idea, part 2: what does one more level give you?"),
    ],
    "6f_btree": [
        ("q1", "The minimum degree t is 3. How many keys can a node hold at most?", "5 | five", "The idea, part 2: 2t - 1."),
        ("q2", "A node has 4 keys and isn't a leaf. How many children does it have?", "5 | five", "The idea, part 2: one door before each key, and one behind the last."),
        ("q3", "A node has the keys [10, 20, 30]. You're looking for 25. Which index in children do you go to?", "2 | two | children[2]", "The idea, part 3: the index of the first key that isn't smaller."),
        ("q4", "The full block [3, 6, 9, 12, 15] is split. Which key moves up?", "9 | nine", "The idea, part 4: the one in the middle."),
        ("q5", "Where does a B-tree get a new level? (at the root / at the leaves)", "at the root | root | the root", "The idea, part 4: which split makes a new node on top?"),
        ("q6", "Why do databases like this kind of tree?\n  a) it holds fewer keys   b) nothing has to be sorted   c) a search reads only a few blocks from the disk", "c", "The idea, part 1: what's slow?"),
    ],
    "6g_snake": [
        ("q1", "The body is (5, 5), (4, 5), (3, 5), with the head first. The snake goes one step to the right and doesn't eat. Which cell becomes free? Write it like (5, 5).", "(3, 5) | (3,5) | 3, 5 | 3,5", "The idea, part 1: only the two ends change."),
        ("q2", "The same snake goes up instead. Where is its new head?", "(5, 4) | (5,4) | 5, 4 | 5,4", "The idea, part 3: up is (0, -1)."),
        ("q3", "The snake eats. Which step do you leave out?\n  a) adding the new head   b) removing the tail   c) checking for the wall", "b", "The idea, part 1: why does it get longer?"),
        ("q4", "Why is there a set next to the deque?\n  a) to answer 'is this cell taken?' in one step   b) to keep the order   c) to save memory", "a", "The idea, part 2: what does a deque have to do for that question?"),
        ("q5", "The head moves into the cell that the tail leaves in the same step, and the snake doesn't eat. Is that a crash? (yes or no)", "no", "The idea, part 4: is anybody there after the step?"),
        ("q6", "Two games start with the same seed, and get the same moves. Is the food in the same places? (yes or no)", "yes", "The idea, part 5: what does a seed do?"),
    ],
    "6h_rps_bot": [
        ("q1", "You expect that the opponent plays R (rock). What do you play? (R / P / S)", "P | paper", "The idea, part 1: COUNTER."),
        ("q2", "So far the opponent played R P S R P S R P. What comes next, if the pattern goes on? (R / P / S)", "S | scissors", "The idea, part 2: what came after the last P?"),
        ("q3", "counts = {\"R\": 2, \"P\": 5, \"S\": 1}   What does   max(counts, key=counts.get)   give?", "P | 'P'", "The idea, part 5: it gives the key, not the number."),
        ("q4", "You want to use the last two moves as a key of a dictionary. Into what do you turn the list?", "tuple | a tuple | into a tuple", "The idea, part 5: this is C6b again."),
        ("q5", "Your opponent copies your last move. In whose moves do you look for the pattern? (mine / theirs)", "mine | my moves | my own", "The idea, part 3: what does this opponent look at?"),
        ("q6", "What's the most you can expect against a bot that is truly random?\n  a) to win nearly always   b) to win 25% more often than you lose   c) about as many wins as losses", "c", "The idea, part 1: is there anything to predict?"),
    ],
}

ASSESSMENT = {
    "a": [
        ("q1", "p = Printer(\"hall\")   What is \"hall\" for the class Printer?\n  a) self   b) a value for __init__   c) the name of the object p", "b", "C1a: who fills in the form?"),
        ("q2", "a = Counter()   b = a   c = Counter()   How many Counter objects are there?", "2 | two", "C1a: count how often the class was called."),
        ("q3", "For each of n users, a program goes through all n log lines. Which Big-O is that? (O(n) / O(n^2) / O(log n))", "O(n^2) | O(n2) | O(n**2) | O(n*n) | O(n²)", "C1b: a loop inside a loop."),
        ("q4", "A job is O(n). With 1,000 lines it takes 2 seconds. About how many seconds with 5,000 lines?", "10 | 10 seconds | ten", "C1b: five times as many lines."),
        ("q5", "A sorted list has 64 names. After how many halvings is one name left?", "6 | six", "C1b: 64, 32, 16, and so on."),
        ("q6", "Here is a function:\n  def f(n):\n      if n == 1:\n          return 1\n      return n * f(n - 1)\nWhat is f(4)?", "24", "C1c: write down every call."),
        ("q7", "f(4) from the last question waits for f(3), f(3) for f(2), and f(2) for f(1). Which call is the base case? Write it like f(4).", "f(1)", "C1c: which one returns without another call?"),
        ("q8", "A dynamic array has size 4 and capacity 4. You append one value, and it doubles. What is the capacity now?", "8 | eight", "C6a: size and capacity."),
        ("q9", "You insert a value at the very front of an array with 1,000 values. How many values have to move?", "1000 | 1,000 | all | all of them", "C6a: all those at the index and after it."),
        ("q10", "Which one can go into a set?\n  a) a list   b) a dictionary   c) a tuple with two numbers", "c", "C6b: what has a hash?"),
        ("q11", "Which is slow in a singly linked list with a head and a tail?\n  a) putting a value in front   b) taking out the last value   c) taking out the first value", "b", "C6c: whose next has to become None, and how do you find it?"),
        ("q12", "You remove the node B from A <-> B <-> C. C.prev should point at ... (A / B / C)", "A", "C6d: both neighbours need a new link."),
        ("q13", "A search tree has the root 40. You look for 55. Which side do you go to? (left / right)", "right", "C6e: smaller goes left."),
        ("q14", "A tree got its keys in sorted order. Why is searching slow then?\n  a) it's one long chain   b) the keys are doubled   c) the root is missing", "a", "C6e: draw 1, 2, 3, 4."),
        ("q15", "In a B-tree with t = 2, a node has 3 keys, and one more has to go there. What happens first?\n  a) the node gets 4 keys   b) the smallest key is thrown away   c) the node is split, and its middle key goes up", "c", "C6f: a full node."),
        ("q16", "Snake keeps its cells in a deque AND in a set. What's the risk?\n  a) one is changed and the other forgotten   b) sets are slow   c) a deque can't hold tuples", "a", "C6g: two copies of the same thing."),
        ("q17", "A bot counts what usually came after the opponent's last move. Against whom does that help?\n  a) a truly random bot   b) a bot that repeats R, P, S   c) nobody", "b", "C6h: is there a pattern?"),
        ("q18", "Two files have the same SHA-256 hash. What do you know?\n  a) both have the same name   b) both are encrypted   c) their contents are the same", "c", "3f: what is a hash calculated from?"),
    ],
    "b": [
        ("q1", "Inside a method you write   count = 0   and not   self.count = 0   . What happens?\n  a) the object forgets it when the method ends   b) all objects share it   c) it's an error", "a", "C1a: where do values live that should stay?"),
        ("q2", "The class Team has   def __len__(self):   . What do you write to call it for the object team?", "len(team) | team.__len__()", "C1a: the methods with two underscores have a short way."),
        ("q3", "Reading the first line of a file takes the same time for 10 lines and for 10 million. Which Big-O is that?", "O(1) | O1 | 1", "C1b: it doesn't depend on n."),
        ("q4", "A job is O(n^2). With 100 names it needs about 10,000 steps. How many with 200 names?", "40000 | 40,000 | 40.000", "C1b: n doubles. What happens to n times n?"),
        ("q5", "low is 4 and high is 8. Which index do you look at next?", "6 | six", "C1b: the middle."),
        ("q6", "Here is a function:\n  def f(n):\n      if n == 0:\n          return 0\n      return 3 + f(n - 1)\nWhat is f(5)?", "15 | fifteen", "C1c: write down every call."),
        ("q7", "A recursive function always calls itself with the same value. Which error do you get?", "RecursionError | recursion error", "C1c: it never gets to the base case."),
        ("q8", "Appending to a dynamic array is O(1) on average, although one append sometimes copies everything. Why?\n  a) copying is free   b) that happens so rarely that it's few copies per append   c) the array is sorted", "b", "C6a: the table with the three ways to grow."),
        ("q9", "An array has 10 values and capacity 16. What should a[12] do?\n  a) return None   b) make the array longer   c) raise an IndexError", "c", "C6a: which of the two numbers decides?"),
        ("q10", "row, col = (3, 8)   row, col = col, row   What is row now?", "8 | eight", "C6b: the whole right side is read first."),
        ("q11", "The list is A -> B -> C. You write   head = head.next   . What is the first node now? (A / B / C)", "B", "C6c: follow one link."),
        ("q12", "In a doubly linked list, node.next is None. What is this node?\n  a) the head   b) the tail   c) it isn't in the list", "b", "C6d: who has nobody behind?"),
        ("q13", "How do you find the smallest key of a search tree?\n  a) always go left   b) look at every node   c) it's the root", "a", "C6e: where are the smaller ones?"),
        ("q14", "A balanced search tree has 15 keys. How many levels does it have?", "4 | four", "C6e: 1, then 2, then 4, then 8."),
        ("q15", "A B-tree node has the keys [100, 200]. Behind which index of children is 150?", "1 | one | children[1]", "C6f: the index of the first key that isn't smaller."),
        ("q16", "What do you do with a deque's pop() in Snake, when the snake doesn't eat?\n  a) add the new head   b) take away the tail   c) place new food", "b", "C6g: which end is which?"),
        ("q17", "Why does a bot that plays at random never win a long match clearly?\n  a) it doesn't predict anything   b) it plays too slowly   c) it always plays rock", "a", "C6h: where would an advantage come from?"),
        ("q18", "Somebody has a list of leaked password hashes, and tries billions of guesses. Why are password hashes made slow on purpose?\n  a) so that logging in is safer over Wi-Fi   b) so that each guess costs the attacker time   c) so that the hash is shorter", "b", "3g: one step for you, billions for the attacker."),
    ],
}


def f_times(n, base, step):
    return base if n == 0 else step + f_times(n - 1, base, step)


def factorial(n):
    return 1 if n == 1 else n * factorial(n - 1)


def halvings(n):
    return 0 if n <= 1 else 1 + halvings(n // 2)


counts = {"R": 2, "P": 5, "S": 1}
CODE = {  # (file, question): the answer, calculated
    ("1c_recursion", "q1"): f_times(4, 0, 2), ("6h_rps_bot", "q3"): max(counts, key=counts.get),
    ("a", "q5"): halvings(64), ("a", "q6"): factorial(4), ("b", "q5"): (4 + 8) // 2, ("b", "q6"): f_times(5, 0, 3),
    ("1b_counting_steps", "q5"): (0 + 10) // 2 + 1, ("6f_btree", "q4"): [3, 6, 9, 12, 15][5 // 2], ("b", "q14"): halvings(15) + 1,
}


def main() -> None:
    everything = {**QUIZ, **ASSESSMENT}
    for (name, key), value in CODE.items():
        accepted = next(q[2] for q in everything[name] if q[0] == key)
        assert str(value) in [a.strip() for a in accepted.split("|")], f"{name} {key}: calculated {value}, accepted {accepted}"
    assert halvings(1_000_000) in (19, 20)
    for root, reference in ((COURSE, False), (HERE, True)):
        for folder, questions in QUIZ.items():
            write(root, f"{T}/{folder}/quiz.txt", answers_file("C" + folder[:2], questions, reference))
        for version, questions in ASSESSMENT.items():
            assert len(questions) == 18 and all(": " in hint[:5] for *_, hint in questions)
            write(root, f"{T}/6i_assessment/quiz_{version}.txt", answers_file("C6i", questions, reference))
    print(f"wrote {len(QUIZ)} quizzes and {len(ASSESSMENT)} versions of the assessment into {COURSE} and {HERE}")


if __name__ == "__main__":
    main()
