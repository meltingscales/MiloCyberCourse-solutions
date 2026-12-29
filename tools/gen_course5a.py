"""Generate the quizzes of course5's first half (5a to 5k) into both repos.

    python tools/gen_course5a.py ../MiloCyberCourse        # writes the learner copies there, and the references here

Each quiz starts with short programs: "what does this print?" Their answers are calculated by running them, never typed here.
The programs of the lessons (demo.py, guided.py, exercise.py) are written by hand. In an accepted answer, | separates alternatives.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
COURSE = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(HERE / "tools")]
from gen_course01 import answers_file, write  # noqa: E402

C5 = "courses/course5-pythonFromZero"


def run(code: str, typed: str = "") -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-c", code], input=typed, capture_output=True, text=True, timeout=10)


def prints(code: str, hint: str, typed: str = "") -> tuple[str, str, str]:
    """A question "what does this print?", with the answer from a real run."""
    proc = run(code, "" if not typed else typed + "\n")
    assert proc.returncode == 0, proc.stderr
    lines = proc.stdout.splitlines()
    question, answer = "What does this print?", lines[0]
    if typed:  # the question stands in front of the first line, because nobody pressed Enter on a screen
        assert len(lines) == 1 and "? " in lines[0]
        question, answer = f"Somebody types   {typed}   and presses Enter. What does the last line on the screen say?", lines[0].split("? ", 1)[1]
    elif len(lines) > 1:
        question += f" ({len(lines)} lines. Write them behind each other, with a space in between)"
        answer = " | ".join([" ".join(lines), ", ".join(lines)])
    return question + "\n" + "\n".join("    " + line for line in code.splitlines()), answer, hint


def stops(code: str, error: str) -> None:
    """Make sure that a program from a question really ends with this error."""
    assert error in run(code).stderr, (code, error)


stops('"7" + 1', "TypeError")
stops('int("4.5")', "ValueError")
stops('age = int(input("Age? ")', "SyntaxError: '(' was never closed")
stops("print(Good morning)", "SyntaxError")
stops("print(\"Good morning')", "SyntaxError")
assert run('x = [1]\nx = x.append(5)\nprint(x)').stdout == "None\n"

QUIZ = {
    "5a_print": [
        prints('print("Gate", 7, "closed")', "The idea, part 3: what does a comma put between two things?"),
        prints('print("2 * 3")', "The idea, part 2: does Python think about what's between the quotes?"),
        prints('print("Monday")\n# print("Tuesday")\nprint("Friday")', "The idea, part 4: what does a # do with the rest of its line?"),
        ("Which line works?\n  a) print(Good morning)   b) print(\"Good morning')   c) print('Good morning')", "c", "The idea, part 2: a text needs quotes, and both ends have to be the same."),
        ("What is a comment good for?\n  a) it appears on the screen in another color   b) it explains the code to people   c) it makes the program faster", "b", "The idea, part 4: who is it for?"),
        ("You want an empty line between two texts. Which instruction do you write there?", 'print() | print("") | print | print(" ")', "The idea, part 3: the same instruction as always, with nothing in it."),
    ],
    "5b_numbers_and_text": [
        prints('print("10" + "5")', "The idea, part 1: are these numbers or texts?"),
        prints("print(9 / 3)", "The idea, part 3: what kind of number does / always give?"),
        prints('print(len("a b c"))', "The idea, part 2: what does len count? Everything between the quotes."),
        ("Which type does the value   0.5   have? (int / float / str)", "float", "The idea, part 1: the table. Look at the point."),
        ('What does Python do with   "7" + 1   ?\n  a) it gives 8   b) it gives 71   c) it stops with an error', "c", "The idea, part 1: does Python guess what you want?"),
        ("You see   >>>   and want to go back to PowerShell. What do you type?", "exit() | exit | quit() | quit | ctrl+z | ctrl+d", "The idea, part 4: the last lines."),
    ],
    "5c_variables": [
        prints('city = "Rome"\ncity = "Oslo"\nprint(city)', "The idea, part 3: what happens to the old value?"),
        prints("a = 2\nb = a + 3\na = 10\nprint(b)", "The idea, part 3: does b follow along when a changes?"),
        prints('n = 6\nprint(f"{n} and {n + 1}")', "The idea, part 4: everything in { } is replaced by its value."),
        ("Which name is allowed for a variable?\n  a) 2nd_try   b) second try   c) second_try", "c", "The idea, part 2: spaces, and digits at the start."),
        ('You wrote   price = 3   and then   print("price")   . What appears on the screen?', "price", "The idea, part 1: what do the quotes say?"),
        ('The screen shows   Hello {user}   and not the name. Which letter is missing in front of the quotes?', "f", "The idea, part 4: the last sentences."),
    ],
    "5d_operators": [
        prints("print(20 - 3 * 5)", "The idea, part 1: what goes first?"),
        prints("print(23 // 6, 23 % 6)", "The idea, part 2: boxes of 6. How many are full, and what's left?"),
        prints('print(f"{2.5 * 3:.2f}")', "The idea, part 4: how many digits come after the point?"),
        ("A film has 95 minutes. Which line gives the minutes that are left after the full hours?\n  a) 95 / 60   b) 95 // 60   c) 95 % 60", "c", "The idea, part 3: the first two rows of the table."),
        ("n % 2   is 1. What do you know about n? (even / odd)", "odd", "The idea, part 3: make pairs. What's left?"),
        ("What does   :.2f   change?\n  a) the value of the variable   b) only what you see   c) both", "b", "The idea, part 4: the last lines."),
    ],
    "5e_input": [
        prints('n = input("Number? ")\nprint(n * 3)', "The idea, part 2: is n a number or a text?", typed="4"),
        prints('print("  Main Door ".strip().upper())', "The idea, part 3: from left to right. First the spaces, then the letters."),
        ('name   is   "  Kim"   with two spaces. There\'s a line   name.strip()   and nothing else. What is in name afterwards?\n  a) "Kim"   b) still "  Kim"   c) nothing', "b", "The idea, part 3: the method gives you a new text. Did anybody store it?"),
        ("Your program shows   Port?   and then nothing happens. What's going on?\n  a) it has crashed   b) it waits for you to type something   c) Python isn't installed", "b", "The idea, part 1: what does input do after the question?"),
        ("Which method makes   server-01   out of   SERVER-01   ?", "lower | lower() | .lower() | .lower | text.lower()", "The idea, part 3: the table."),
    ],
    "5f_converting": [
        prints('print(int("30") + 11)', "The idea, part 1: what does int make of the text?"),
        prints('a = "6"\nprint(a + a, int(a) * 2)', "The idea, part 1: the first half is about texts, and the second one about numbers."),
        ('What does   int("4.5")   do?\n  a) it gives 4   b) it gives 4.5   c) it stops with a ValueError', "c", "The idea, part 3: is this a whole number?"),
        ('price = float(input("Price? "))   What does Python do first? (float / input)', "input", "The idea, part 2: from the inside out."),
        ('You wrote   age = int(input("Age? ")   and Python says "SyntaxError". What\'s missing?\n  a) a quote   b) a closing bracket   c) a colon', "b", "The idea, part 2: count what opens, and what closes."),
        ("You ask how many people work in an office. Which one fits? (int / float)", "int", "The idea, part 1: do you count, or do you measure?"),
    ],
    "5g_comparisons": [
        prints("x = 8\nprint(x > 8, x >= 8)", "The idea, part 2: the border itself."),
        prints('print("Admin" == "admin")', "The idea, part 4: do capitals count?"),
        prints("ready = 3 + 3 == 6\nprint(ready)", "The idea, part 3: first the question is answered, and then the answer is stored."),
        ("Which line STORES the value 5 under the name n?\n  a) n == 5   b) n = 5   c) n >= 5", "b", "The idea, part 1: the sentence below the table."),
        ("A name may have 20 characters or fewer. Which question fits?\n  a) len(name) < 20   b) len(name) <= 20   c) len(name) >= 20", "b", "The idea, part 2: does 20 itself count?"),
        ('Why is   "9" > "18"   True?\n  a) 9 is bigger than 18   b) both are texts, and the first character decides   c) it\'s a bug in Python', "b", "The idea, part 4: the last trap."),
    ],
    "5h_if_else": [
        prints('n = 7\nif n > 10:\n    print("big")\nelif n > 5:\n    print("medium")\nelif n > 3:\n    print("small")', "The idea, part 2: how many branches run?"),
        prints('x = 2\nif x > 5:\n    print("A")\nprint("B")', "The idea, part 1: which line belongs to the if?"),
        prints("hour = 7\nprint(hour < 6 or hour > 20)", "The idea, part 3: is at least one of them true?"),
        ("if n >= 3:   prints A, and   elif n >= 10:   below it prints B. When do you see B?\n  a) from 10 on   b) never   c) always", "b", "The idea, part 2: what happens with 12 at the first question?"),
        ("Which character stands at the end of the line with the if? (its name)", "colon | : | a colon", "The idea, part 1: look at the end of the first line."),
        ('What about   if day == "Sat" or "Sun":   ?\n  a) it does what you think   b) it\'s always true   c) Python stops with an error', "b", "The idea, part 3: the point about whole questions."),
    ],
    "5i_lists": [
        prints('colors = ["red", "green", "blue"]\nprint(colors[1])', "The idea, part 1: which number does the first one have?"),
        prints("n = [5]\nn.append(7)\nprint(len(n), n[-1])", "The idea, part 2: where does append put it?"),
        prints('words = "disk is full".split()\nprint(words[0], len(words))', "The idea, part 4: how many parts are there?"),
        prints('print(80 in ["22", "80"])', "The idea, part 3: a number, or a text?"),
        ("A list has 10 entries. Which index does the last one have? (counted from the start)", "9 | nine", "The idea, part 1: the first one has 0."),
        ("x is a list. What happens with   x = x.append(5)   ?\n  a) x has one more entry   b) your list is lost   c) x is 5", "b", "The idea, part 2: what's different from the methods in 5e?"),
    ],
    "5j_for_loops": [
        prints("for n in [3, 1, 2]:\n    print(n * 2)", "The idea, part 1: one round for each entry."),
        prints("total = 0\nfor n in range(4):\n    total += n\nprint(total)", "The idea, part 3: write down the numbers of range(4), and add them."),
        prints('c = 0\nfor w in ["ok", "fail", "ok"]:\n    if w == "ok":\n        c += 1\nprint(c)', "The idea, part 2: in which rounds is something added?"),
        ("How many numbers does   range(1, 10)   give?", "9 | nine", "The idea, part 3: where does it start, and where does it stop?"),
        ("You want to see the total once, when everything is added up. Where does   print(total)   go?\n  a) above the loop   b) into the loop, indented   c) below the loop, not indented", "c", "The idea, part 2: before, during, after."),
        ("Somebody wrote   total = 0   as the first line IN the loop. What is the total at the end?\n  a) right   b) only the last number   c) always 0", "b", "The idea, part 2: what happens in every round?"),
    ],
    "5k_while_loops": [
        prints("n = 1\nwhile n < 20:\n    n = n * 3\nprint(n)", "The idea, part 1: write down n after each round. When is the question asked?"),
        prints("x = 0\nwhile True:\n    x += 1\n    if x == 4:\n        break\nprint(x)", "The idea, part 3: when does break run, and where does it go on?"),
        prints("n = 3\nwhile n > 0:\n    print(n)\n    n = n - 1", "The idea, part 1: is 0 still bigger than 0?"),
        ("Your program prints lines without end. Which keys stop it?", "ctrl+c | ctrl c | ctrl-c | control+c | control c | strg+c", "The idea, part 2: the same keys as in the terminal."),
        ("n is 1. What does   while n < 5:   do, if the only line below it is   print(n)   ?\n  a) it prints 1 to 4   b) it prints 1 forever   c) it prints 1 four times", "b", "The idea, part 2: what changes n?"),
        ("You have a list of 200 users and want to check each one. Which loop fits? (for / while)", "for", "The idea, part 4: do you know the list?"),
    ],
}


def main() -> None:
    for folder, questions in QUIZ.items():
        numbered = [(f"q{n}", *question) for n, question in enumerate(questions, start=1)]
        for root, reference in ((COURSE, False), (HERE, True)):
            write(root, f"{C5}/{folder}/quiz.txt", answers_file(folder[:2], numbered, reference))
    print(f"wrote {len(QUIZ)} quizzes into {COURSE} and {HERE}")


if __name__ == "__main__":
    main()
