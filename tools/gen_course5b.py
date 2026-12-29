"""Generate the question files of course5's second half: the quizzes of 5l to 5w, and the assessment (5x) in two versions.

    python tools/gen_course5b.py ../MiloCyberCourse        # writes the learner copies there, and the references here

The answers to "What does this print?" aren't typed: shows() runs the snippet. seen() runs it like a debugger, and reads a variable at a stop.
The .py references are written by hand. In an accepted answer, | separates alternatives.
"""
import contextlib
import io
import os
import sys
import tempfile
import types
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
COURSE = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(HERE / "tools")]
from gen_course01 import answers_file, write  # noqa: E402

T = "courses/course5-pythonFromZero"


def output(code: str) -> list[str]:
    """The lines that the snippet prints. It runs in an empty folder of its own."""
    screen, before = io.StringIO(), os.getcwd()
    with tempfile.TemporaryDirectory() as folder:
        os.chdir(folder)
        try:
            with contextlib.redirect_stdout(screen):
                exec(compile(code, "snippet", "exec"), {"__name__": "__main__"})
        finally:
            os.chdir(before)
    return screen.getvalue().splitlines()


def shows(key, code, hint, ask="What does this program print?", line=None, count=False, also=""):
    """A question about the output of a snippet: its only line, line number `line` (-1 = the last), or how many lines there are."""
    lines = output(code)
    assert count or line is not None or len(lines) == 1, (key, lines)
    answer = str(len(lines)) if count else lines[line if line is not None else 0]
    assert "|" not in answer
    return key, ask + "\n" + "\n".join("    " + row for row in code.strip().splitlines()), " | ".join([answer, *([also] if also else [])]), hint


def seen(key, code, marked, nth, variable, hint, ask):
    """A question about the value of a variable, when the debugger stops for the nth time in front of the line `marked`."""
    number = next(i for i, row in enumerate(code.strip().splitlines(), 1) if marked in row)
    stops = []

    def trace(frame, event, _):
        if frame.f_code.co_filename != "snippet":
            return None
        if event == "line" and frame.f_lineno == number:
            stops.append(frame.f_locals.get(variable))
        return trace

    sys.settrace(trace)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(code.strip(), "snippet", "exec"), {})
    finally:
        sys.settrace(None)
    return key, ask + "\n" + "\n".join("    " + row for row in code.strip().splitlines()), str(stops[nth - 1]), hint


def calculator(keys: str) -> str:
    """What the reference calculator (5w) shows after these keys. A stand-in for tkinter is enough, because no window is needed."""
    class Thing:
        def __init__(self, *_, value="", **__):
            self.value = value

        def __getattr__(self, _):
            return lambda *a, **k: None

        def get(self):
            return self.value

        def set(self, value):
            self.value = value

    tk = types.ModuleType("tkinter")
    tk.Tk = tk.StringVar = tk.Label = tk.Button = Thing
    real = sys.modules.get("tkinter")
    sys.modules["tkinter"] = tk
    space = {"__name__": "calculator"}
    try:
        exec((HERE / T / "5w_calculator/calculator.py").read_text(encoding="utf-8"), space)
    finally:
        sys.modules.pop("tkinter") if real is None else sys.modules.__setitem__("tkinter", real)
    app = space["CalculatorApp"](Thing())
    for key in keys:
        app.press(key)
    return app.display.get()


def reference(rel: str) -> dict:
    space = {"__name__": "reference"}
    exec((HERE / T / rel).read_text(encoding="utf-8"), space)
    return space


SLOTS = reference("5u_slots/slots.py")

QUIZ = {
    "5l_functions": [
        shows("q1", '''
def hello():
    print("Hi")
print("A")
hello()
print("B")
''', "The idea, part 2: follow the arrows. When does the line with Hi run?", "What is the SECOND line that this program prints?", line=1),
        shows("q2", '''
def alarm():
    print("Beep")
print("Ready")
''', "The idea, part 2: is there a call of alarm?"),
        shows("q3", '''
def small():
    print("x")
def big():
    small()
    small()
big()
small()
''', "The idea, part 3: go through the calls one by one, and make a mark for each x.", "How many times does this program print x?", count=True),
        ("q4", "A function is called   backup   . Which line starts it?\n  a) def backup():   b) backup()   c) backup", "b", "The idea, part 2: one line teaches it, another one makes it happen."),
        ("q5", "You run a file, and nothing appears. There's no error either. The file has three functions, and nothing else. Why?\n  a) print doesn't work in functions   b) nobody calls the functions   c) functions need a file of their own", "b", "The idea, part 2: what does def do by itself?"),
        ("q6", "How does Python know which lines belong to a function?\n  a) they're indented under the def line   b) they stand in braces   c) all the lines up to the end of the file belong to it", "a", "The idea, part 1: look at the start of the lines."),
    ],
    "5m_return_values": [
        shows("q1", '''
def with_shipping(price):
    return price + 5
print(with_shipping(20))
''', "The idea, part 1: write 20 in place of price."),
        shows("q2", '''
def size(files):
    if files > 10:
        return "big"
    return "small"
print(size(10))
''', "The idea, part 3: is the condition true for exactly 10?"),
        shows("q3", '''
def double(n):
    print(n * 2)
x = double(4)
print(x)
''', "The idea, part 2: this function prints something, but what does it give back?", "What is the LAST line that this program prints?", line=-1),
        ("q4", "How many parameters does this function have?   def lock(door, minutes):", "2 | two", "The idea, part 1: count the names in the brackets."),
        ("q5", "The program runs   total = add(2, 3)   . What is in total afterwards?\n  a) the function   b) what add prints   c) what add gives back", "c", "The idea, part 2: what does a call turn into?"),
        ("q6", "In a function, the line   print(\"ready\")   stands directly under   return total   . When does it run?\n  a) never   b) after the function has given back total   c) the next time the function is called", "a", "The idea, part 3: what else does return do?"),
    ],
    "5n_dictionaries": [
        shows("q1", '''
prices = {"tea": 3, "soup": 5}
print(prices["soup"])
''', "The idea, part 1: which value belongs to this key?"),
        shows("q2", '''
seats = {"A1": "kim"}
seats["A1"] = "ada"
seats["B2"] = "ben"
print(len(seats))
''', "The idea, part 1: which line adds a key, and which one only changes a value?"),
        shows("q3", '''
count = {}
for color in ["red", "blue", "red", "red"]:
    count[color] = count.get(color, 0) + 1
print(count["red"])
''', "The idea, part 3: go through the loop with the table."),
        ("q4", "rooms = {\"lab\": 12}   . What does   rooms[\"hall\"]   do?\n  a) it gives 0   b) it gives None   c) it stops with a KeyError", "c", "The idea, part 2: a key that isn't there."),
        ("q5", "And what does   rooms.get(\"hall\", 0)   give?", str({"lab": 12}.get("hall", 0)) + " | zero", "The idea, part 2: what's the second value in the brackets for?"),
        ("q6", "for x in rooms:   What is x?\n  a) a key   b) a value   c) a number that counts up from 0", "a", "The idea, part 4: what does a loop over a dictionary go through?"),
    ],
    "5o_tuples_sets": [
        shows("q1", '''
printer = ("floor 2", 9100)
place, port = printer
print(port)
''', "The idea, part 1: unpacking goes from left to right."),
        shows("q2", '''
seen = {"kim", "ada"}
seen.add("kim")
seen.add("ben")
print(len(seen))
''', "The idea, part 3: what happens to something that's already in the set?"),
        shows("q3", '''
print(len(set([22, 80, 22, 443, 80, 22])))
''', "The idea, part 3: cross out everything that you've already seen."),
        shows("q4", '''
mine = {1, 2, 3, 4}
yours = {3, 4, 5}
print(len(mine - yours))
''', "The idea, part 4: what is only in the first set?"),
        ("q5", "place = (\"desk\", 4)   . What does   place[1] = 5   do?\n  a) it changes the 4 into a 5   b) it adds a 5   c) it stops with a TypeError", "c", "The idea, part 1: what can't you do with a tuple?"),
        ("q6", "You have a list of 50,000 forbidden passwords, and you only want to ask: is this one in there? What fits best?\n  a) a set   b) a tuple   c) one long text", "a", "The idea, part 3: which of them is made for this question?"),
    ],
    "5p_exceptions": [
        shows("q1", '''
try:
    age = int("4O")
    print("a number")
except ValueError:
    print("no number")
''', "The idea, part 2: look closely at the text in the quotes. Is it a zero?"),
        shows("q2", '''
try:
    n = int("7")
except ValueError:
    n = 0
print(n + 1)
''', "The idea, part 2: does the except part run here?"),
        shows("q3", '''
print("start")
try:
    print(10 / 0)
    print("done")
except ZeroDivisionError:
    print("stopped")
print("end")
''', "The idea, part 2: where does the program jump from the line that fails?", "How many lines does this program print?", count=True),
        ("q4", "A program only has   except ValueError:   . Then a KeyError happens inside the try. What does the program do?\n  a) it runs the except part anyway   b) it stops with a traceback   c) it ignores the error", "b", "The idea, part 3: what does the name behind except do?"),
        ("q5", "Why don't you write   except:   without a name?\n  a) Python doesn't allow it   b) it's slower   c) it also hides mistakes that you didn't expect, like a typo in a name", "c", "The idea, part 3: what gets lost?"),
        ("q6", "text = \"0\"   . Does   if text:   run its block? (yes or no)", "yes" if "0" else "no", "The idea, part 4: is this text empty?"),
    ],
    "5q_modules": [
        shows("q1", '''
from datetime import date
a = date.fromisoformat("2026-06-10")
b = date.fromisoformat("2026-06-01")
print((a - b).days)
''', "The idea, part 1: one date minus another one."),
        shows("q2", '''
import random
a = random.Random(5)
b = random.Random(5)
print(a.randint(1, 100) == b.randint(1, 100))
''', "The idea, part 2: what do two generators with the same seed do?"),
        ("q3", "greet.py has one line:   print(\"hello\")   . Another program says   import greet   . What happens?\n  a) nothing   b) it prints hello   c) an error, because there's no function in greet.py", "b", "The idea, part 3: what does import do with the lines of the file?"),
        ("q4", "Which word is missing?   if __name__ == \"____\":   (the lines below it only run when you start the file yourself)", "__main__ | main", "The idea, part 3: look at the last lines of office.py."),
        ("q5", "You call your own file random.py, and in it   import random   . Then random.choice doesn't work. Why?\n  a) Python takes your file, because it looks in the folder of the program first   b) random needs a password   c) a file can't use import", "a", "The idea, part 1: where does Python look for a module?"),
        ("q6", "You need a new, secret password. Which module is made for that? (random or secrets)", "secrets", "The idea, part 2: which numbers can somebody else repeat?"),
    ],
    "5r_files": [
        shows("q1", '''
with open("a.txt", "w", encoding="utf-8") as file:
    file.write("one\\n")
    file.write("two\\n")
with open("a.txt", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
''', "The idea, part 1: one round of the loop for each line.", "What is the LAST line that this program prints?", line=-1),
        shows("q2", '''
with open("b.txt", "w", encoding="utf-8") as file:
    file.write("red")
with open("b.txt", "w", encoding="utf-8") as file:
    file.write("blue")
with open("b.txt", encoding="utf-8") as file:
    print(file.read())
''', "The idea, part 2: what does w do with a file that's already there?"),
        shows("q3", '''
with open("c.txt", "w", encoding="utf-8") as file:
    file.write("red")
with open("c.txt", "a", encoding="utf-8") as file:
    file.write("blue")
with open("c.txt", encoding="utf-8") as file:
    print(file.read())
''', "The idea, part 2: does write start a new line by itself?"),
        ("q4", "A program should add one line to a log each day, and keep the old ones. Which mode? (w or a)", "a", "The idea, part 2: the table with the modes."),
        ("q5", "open(\"list.txt\") stops with FileNotFoundError, but you can see list.txt next to your program. What's the most likely reason?\n  a) the file is empty   b) the terminal is in another folder   c) you need administrator rights", "b", "The idea, part 3: where does Python look?"),
        ("q6", "Your loop reads the line   kim   from a file. Why isn't   line == \"kim\"   true?\n  a) there's a line break at the end of line   b) files only have numbers   c) == doesn't work with texts", "a", "The idea, part 1: what's at the end of each line?"),
    ],
    "5s_small_functions": [
        shows("q1", '''
def clean(name):
    return name.strip().lower()
def may_enter(name, guests):
    return clean(name) in guests
print(may_enter(" Kim ", ["kim", "ada"]))
''', "The idea, part 2: first find out what clean gives back."),
        shows("q2", '''
def how_many(items):
    return len(items)
def headline(items):
    return f"{how_many(items)} tickets"
print(headline(["T-1", "T-2", "T-3"]))
''', "The idea, part 2: which function runs first, and what does it give back?"),
        ("q3", "You have to write a bigger program. What do you do first?\n  a) write the first line of code   b) write the steps in plain words   c) write everything in one go, and then test it", "b", "The idea, part 1: what comes before the code?"),
        ("q4", "Which function is easiest to test?\n  a) one that reads a file, counts, and prints   b) one that takes a list, and gives back a number   c) one that asks the user, and writes a file", "b", "The idea, part 2: one job, with something in and something out."),
        ("q5", "The report shows a wrong total. You tried the function count with a small list, and it's right. Where do you look next?\n  a) in count again   b) in the steps before and after it   c) in all the lines, from the top", "b", "The idea, part 3: which part is already proven?"),
        ("q6", "What is main() for?\n  a) it calls the steps in the right order   b) Python starts it by itself, without a call   c) it makes the program faster", "a", "The idea, part 1: step 4 of the plan."),
    ],
    "5t_debugging": [
        seen("q1", '''
total = 0
for n in [4, 1, 3]:
    total += n
print(total)
''', "total += n", 2, "total", "The idea, part 1: the marked line hasn't run yet.", "The breakpoint is on the line   total += n   . The program stops there for the SECOND time. What is total?"),
        seen("q2", '''
def fee(days):
    price = 2
    price += days * 3
    return price
fee(4)
''', "return price", 1, "price", "The idea, part 1: all the lines above the marked one have run.", "The breakpoint is on the line   return price   . What is price when the program stops there?"),
        ("q3", "The yellow line is   total += points(minutes)   . Which key takes you INTO the function points? (F5, F10 or F11)", "F11", "The idea, part 2: the table with the keys."),
        ("q4", "The CALL STACK shows three lines, from top to bottom:   helper   ,   mystery   ,   <module>   . Who called helper?\n  a) mystery   b) <module>   c) nobody", "a", "The idea, part 3: what stands directly under a function?"),
        ("q5", "A program gives a wrong result for a file with 5,000 lines. What do you do first?\n  a) change a line, and see if it helps   b) look for a small input that shows the same mistake   c) write the program again", "b", "The idea, part 4: step 1."),
        ("q6", "You've found the bug and repaired it. What is still missing?\n  a) run the small input again, and one or two others   b) remove the comments   c) nothing", "a", "The idea, part 4: the last step."),
    ],
    "5u_slots": [
        shows("q1", '''
reels = ["BELL", "STAR", "BELL"]
print(len(set(reels)))
''', "The idea, part 1: how many different symbols are there?"),
        shows("q2", '''
for bet in [5, -1, 3]:
    if bet < 1:
        continue
    print(bet)
''', "The idea, part 3: what does continue skip?", "How many lines does this program print?", count=True),
        shows("q3", '''
won = 0
print(f"won {won}" if won else "no luck")
''', "The idea, part 3: is 0 true or false?"),
        ("q4", "Your bet is 5, and the reels show BELL, BELL, BELL. How much do you win?", str(SLOTS["payout"](["BELL"] * 3, 5)), "The idea, part 1: the table. Are they sevens?"),
        ("q5", "Your bet is 2, and the reels show SEVEN, SEVEN, STAR. How much do you win?", str(SLOTS["payout"](["SEVEN", "SEVEN", "STAR"], 2)), "The idea, part 1: the table. How many are the same?"),
        ("q6", "With SLOTS_SEED you get the same spins each time. What is that good for?\n  a) you win more often   b) you can test the program, and see the same mistake again   c) the program is faster", "b", "The idea, part 2: who needs the same spins twice?"),
    ],
    "5v_yesno_gui": [
        shows("q1", '''
class Door:
    def __init__(self, name):
        self.name = name
        self.is_open = False
    def push(self):
        self.is_open = True
front = Door("front")
back = Door("back")
front.push()
print(back.is_open)
''', "The idea, part 1: did anybody push this door?"),
        ("q2", "tk.Button(root, text=\"Save\", command=self.on_save)   Why is there no () behind on_save?\n  a) you hand over the function itself, for later   b) it's a typo   c) on_save has no parameters", "a", "The idea, part 3: who calls the function, and when?"),
        ("q3", "And what happens with   command=self.on_save()   ?\n  a) the same   b) on_save runs right away, while the window is being built   c) on_save runs twice for each click", "b", "The idea, part 3: what do the brackets do?"),
        ("q4", "What does   root.mainloop()   do?\n  a) it draws the window, and ends   b) it waits for clicks, and calls the functions for them, until the window is closed   c) it repeats the program from the top", "b", "The idea, part 2: the picture."),
        ("q5", "Which method closes a window? Write its name.", "destroy | destroy() | root.destroy | root.destroy() | .destroy() | self.root.destroy()", "The idea, part 2: the last sentence."),
    ],
    "5w_calculator": [
        shows("q1", '''
current = ""
for key in ["4", "2", "0"]:
    current += key
print(current)
''', "The idea, part 1: are these numbers, or texts?"),
        shows("q2", '''
double = lambda n: n * 2
print(double(6))
''', "The idea, part 3: a lambda is a small function."),
        ("q3", "You press   8 - 3 +   . What does the display show?", calculator("8-3+"), "The idea, part 2: what happens at the second operator?"),
        ("q4", "You press   1 + 2 * 3 =   . What does this calculator show?", calculator("1+2*3="), "The idea, part 2: from left to right."),
        ("q5", "You press   5 / 0 =   . What does the display show?", calculator("5/0="), "Read the rules at the top of calculator.py: dividing by zero."),
        ("q6", "Why does the calculator keep the operator in self.op, and not in a variable of press?\n  a) it's shorter   b) a variable of press is gone when press ends, and the next click needs it   c) press can't have variables", "b", "The idea, part 1: what does the object remember between two clicks?"),
    ],
}

ASSESSMENT = {
    "a": [
        shows("q1", 'print("7" + "2")', "5b: are these numbers, or texts?"),
        shows("q2", '''
name = "ada"
tickets = 4
print(f"{name}: {tickets + 1}")
''', "5c: what stands in the { } gets calculated."),
        shows("q3", "print(17 // 5, 17 % 5)", "5d: how often does it fit, and what's left over?", also="3, 2"),
        ("q4", "input() gives you what somebody typed. What type is it, even if they typed 25? (text / number / list)", "text", "5e: what does input always give?"),
        shows("q5", 'print(int(" 12 ") * 2)', "5f: int doesn't mind spaces around the number."),
        shows("q6", "print(5 != 5)", "5g: != asks whether they're different."),
        shows("q7", '''
failed = 10
if failed > 10:
    print("lock")
elif failed > 3:
    print("warn")
else:
    print("fine")
''', "5h: the first condition that's true decides."),
        shows("q8", '''
names = ["kim", "ada", "ben"]
names.append("zoe")
print(names[1])
''', "5i: which number does the first one have?"),
        shows("q9", '''
total = 0
for n in range(4):
    total += n
print(total)
''', "5j: which number does range start with, and which one doesn't come?"),
        shows("q10", '''
n = 20
while n > 3:
    n = n // 2
print(n)
''', "5k: write down n after each round."),
        ("q11", "A file has a function, but its lines never run. What is missing?\n  a) a comment   b) a call   c) a second def", "b", "5l: def alone does nothing."),
        shows("q12", '''
def fee(days):
    if days < 3:
        return 0
    return days * 2
print(fee(3))
''', "5m: is the condition true for 3?"),
        shows("q13", '''
stock = {"mouse": 4}
stock["mouse"] = stock.get("mouse", 0) + 1
stock["cable"] = stock.get("cable", 0) + 1
print(stock["mouse"] + stock["cable"])
''', "5n: which key is there already, and which one isn't?"),
        shows("q14", '''
a = {"kim", "ada", "ben"}
b = {"ben", "zoe"}
print(len(a & b))
''', "5o: & keeps what's in both."),
        ("q15", "Which exception does   int(\"ten\")   raise?", "ValueError | value error", "5p: you catch it when a text is no number."),
        ("q16", "You open a file with   \"w\"   , and it already exists. What happens to its old content?\n  a) it stays, and new lines come behind it   b) it's gone   c) Python asks you", "b", "5r: the table with the modes."),
        ("q17", "The debugger has stopped at a line. Has that line run already? (yes or no)", "no", "5t: what does the marked line mean?"),
        ("q18", "Two files have the same hash. What does that tell you?\n  a) they have the same name   b) their content is the same   c) they're encrypted", "b", "3f: a hash is a fingerprint."),
    ],
    "b": [
        shows("q1", 'print("ab" * 3)', "5b: what does * do with a text?"),
        shows("q2", '''
count = 5
count = count + 2
print(count)
''', "5c: the right side first, then the name gets the new value."),
        shows("q3", "print(2 + 3 * 4)", "5d: what's calculated first?"),
        ("q4", "A program says   age = input(\"Age: \")   , and then   age + 1   stops with an error. Why?\n  a) age is a text   b) age is empty   c) + needs brackets", "a", "5e: what does input always give?"),
        shows("q5", 'print(int("8") + float("0.5"))', "5f: both texts become numbers first."),
        shows("q6", 'print("Admin" == "admin")', "5g: do capital letters count?"),
        shows("q7", '''
hour = 18
weekend = False
if hour >= 18 or weekend:
    print("closed")
else:
    print("open")
''', "5h: or needs only one of them. And what about exactly 18?"),
        shows("q8", '''
ports = [22, 80, 443]
print(len(ports), 80 in ports)
''', "5i: the number of values, and then a question with yes or no.", also="3, True"),
        shows("q9", '''
word = "a;bb;ccc"
longest = 0
for part in word.split(";"):
    if len(part) > longest:
        longest = len(part)
print(longest)
''', "5s: split(\";\") cuts the text at each semicolon."),
        shows("q10", '''
tries = 0
while True:
    tries += 1
    if tries == 3:
        break
print(tries)
''', "5k: what does break do?"),
        shows("q11", '''
def note():
    print("saved")
note()
print("bye")
note()
''', "5l: count the calls, and the other print.", "How many lines does this program print?", count=True),
        ("q12", "A function prints its result, but has no return. The program runs   x = that_function()   . What is in x?", "None | nothing", "5m: print is for people, return is for the program."),
        ("q13", "ages = {\"kim\": 31}   . Which one gives 0 for a name that isn't in there, and no error?\n  a) ages[\"ada\"]   b) ages.get(\"ada\", 0)   c) ages.ada", "b", "5n: asking carefully."),
        shows("q14", '''
def limits(values):
    return min(values), max(values)
low, high = limits([8, 3, 9])
print(low)
''', "5o: unpacking goes from left to right."),
        shows("q15", '''
rooms = {"lab": 3}
try:
    print(rooms["hall"])
except KeyError:
    print("unknown")
''', "5p: which line fails, and where does the program go on?"),
        ("q16", "Below   if __name__ == \"__main__\":   there are some lines. When do they run?\n  a) always   b) only when the file is imported   c) only when you start this file itself", "c", "5q: the name of the program that you start."),
        ("q17", "A program has one function of 80 lines that does everything. What makes it easier to test?\n  a) more comments   b) several functions with one job each   c) shorter names", "b", "5s: something in, something out."),
        ("q18", "A log shows 40 failed logins for the account kim in one minute, and then one that works. What is most likely?\n  a) somebody guessed kim's password   b) kim logged out 40 times   c) the server made a backup", "a", "3j: one line says little, the pattern says a lot."),
    ],
}


def main() -> None:
    for root, solved in ((COURSE, False), (HERE, True)):
        for folder, questions in QUIZ.items():
            write(root, f"{T}/{folder}/quiz.txt", answers_file(folder[:2], questions, solved))
        for version, questions in ASSESSMENT.items():
            assert all(": " in hint[:4] for *_, hint in questions)
            write(root, f"{T}/5x_assessment/quiz_{version}.txt", answers_file("5x", questions, solved))
    print(f"wrote {len(QUIZ)} quizzes and {len(ASSESSMENT)} versions of the assessment into {COURSE} and {HERE}")


if __name__ == "__main__":
    main()
