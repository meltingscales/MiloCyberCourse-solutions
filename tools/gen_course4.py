"""Generate course4's question files and practice files into BOTH repos (deterministic). (gen_course4_data.py is for the parked course904.)

    python tools/gen_course4.py ../MiloCyberCourse        # writes the learner copies there, and the references here

The small programs (.py) are written by hand; a repaired copy of each broken one is in this repo. Answers about a program are
calculated here by running it (or, for the debugger lesson, by stopping at each line), so rerun this after changing one.
In an accepted answer, | separates alternatives.
"""
import contextlib
import io
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
COURSE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parent / "MiloCyberCourse"
sys.path[:0] = [str(HERE / "tools")]
from gen_course01 import answers_file, write  # noqa: E402

T = "courses/course4-devEnvironment"


# ---------- answers that come from running the programs ----------
def printed(code: str) -> list[str]:
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        exec(compile(code, "given", "exec"), {})  # our own programs only
    return out.getvalue().splitlines()


def values_before(path: Path) -> dict[int, dict]:
    """{line number: the values of all names when the debugger is paused on that line}, for a program without functions."""
    seen: dict[int, dict] = {}
    code = compile(path.read_text(encoding="utf-8"), str(path), "exec")

    def trace(frame, event, arg):
        if frame.f_code is not code:
            return None
        if event == "line":
            seen[frame.f_lineno] = {k: v for k, v in frame.f_globals.items() if not k.startswith("__")}
        return trace

    with contextlib.redirect_stdout(io.StringIO()):
        sys.settrace(trace)
        try:
            exec(code, {})
        finally:
            sys.settrace(None)
    return seen


CITIES = 'city = "Oslo"\n# city = "Rome"\nprint("First:", city)\ncity = "Lima"\nprint("Then:", city)'
FIRST, THEN = printed(CITIES)
ORDER = (HERE / T / "4d_run_a_program/order.py").read_text(encoding="utf-8")
assert "boxes = 45\n" in ORDER
ORDER_BEFORE = printed(ORDER.replace("boxes = 45", "boxes = 30").replace('"customer.txt"', repr(str(HERE / T / "4d_run_a_program/customer.txt"))))[-1].split()[-1]
PARCEL = HERE / T / "4h_debugger/parcel.py"
STOPS = values_before(PARCEL)


def at(line: int, starts: str, name: str) -> str:
    """The value of a name when paused on a line; also checks that the line is still the one the question is about."""
    assert PARCEL.read_text(encoding="utf-8").splitlines()[line - 1].startswith(starts), (line, starts)
    value = STOPS[line][name]
    return f"{value} | {value:g}" if isinstance(value, float) and value == int(value) else str(value)


# ---------- 4b: four windows, and a long list ----------
WINDOWS = r"""Four colleagues ask why  py check.py 4b  doesn't work for them. This is what their VS Code windows show.
(Made up, but these are the real messages. The course folder is called MiloCyberCourse.)


ANA
  at the top of the explorer:   You have not yet opened a folder.
  open tab:                     check.py
  terminal:                     PS C:\Users\ana> py check.py 4b
                                python.exe: can't open file 'C:\\Users\\ana\\check.py': [Errno 2] No such file or directory

BEN
  at the top of the explorer:   COURSES
  below it:                     course0-computerFoundations, course1-terminal, course2-networks, ...
  terminal:                     PS C:\Users\ben\Documents\GitHub\MiloCyberCourse\courses> py check.py 4b
                                python.exe: can't open file 'C:\\Users\\ben\\Documents\\GitHub\\MiloCyberCourse\\courses\\check.py': [Errno 2] No such file or directory

CLEO
  at the top of the explorer:   MILOCYBERCOURSE
  below it:                     courses, docs, grader, guide, ..., check.py, README.md
  terminal:                     PS C:\Users\cleo\Documents\GitHub\MiloCyberCourse> py chekc.py 4b
                                python.exe: can't open file 'C:\\Users\\cleo\\Documents\\GitHub\\MiloCyberCourse\\chekc.py': [Errno 2] No such file or directory

DAN
  at the top of the explorer:   GITHUB
  below it:                     MiloCyberCourse, MiloCyberCourse-solutions
  terminal:                     PS C:\Users\dan\Documents\GitHub> py check.py 4b
                                python.exe: can't open file 'C:\\Users\\dan\\Documents\\GitHub\\check.py': [Errno 2] No such file or directory
"""
THINGS = ["desk lamp", "office chair", "power strip", "monitor", "keyboard", "coat rack", "whiteboard", "label printer", "paper tray", "door mat",
          "wall clock", "headset", "step ladder"]
PLACES = ["Lobby", "Room 1.01", "Room 1.02", "Room 2.07", "Workshop", "Cellar", "Canteen"]
STOCK = [f"{THINGS[n * 5 % 13]}, {PLACES[n * 3 % 7]}" for n in range(1, 151)]   # one thing per line: line n is STOCK[n - 1]
STOCK_LINE = 118

# ---------- 4c: a folder to search in ----------
OFFICE = {
    "readme.txt": "The office handbook of Harbor Bikes (made up).\nEvery folder is about one part of the office.\n",
    "building/doors.txt": "Front door: opens at 8:00, closes at 18:30.\nBack door: always locked. Rosa Lindt has the key.\nGarage: ask at the front desk.\n",
    "building/heating.txt": "The heating goes on at 6:30.\nToo cold? Call the janitor, and not the heating company.\n",
    "building/rooms/blue-room.txt": "Seats: 8\nScreen: yes\nCoffee machine: yes\n",
    "building/rooms/green-room.txt": "Seats: 14\nScreen: no\nProjector: in the cupboard on the left\n",
    "building/rooms/attic.txt": "Seats: 4\nScreen: no\nMind your head.\n",
    "contacts/suppliers.txt": "Paper: Birch and Sons\nCoffee: The Bean Counter\nBike parts: Spoke Supply\n",
    "contacts/staff.txt": "Front desk: Omar Reyes\nWorkshop: Rosa Lindt\nBooks: Yuki Mori\n",
    "contacts/old/suppliers-2019.txt": "Paper: Oak Office\nCoffee: none, we drank tea\n",
    "events/fire-drill.txt": "Twice a year, without a warning.\nMeet at the bike racks. Rosa Lindt counts the people.\n",
    "events/open-day.txt": "First Saturday in May.\nWe need: two tents, a coffee machine, 40 chairs.\n",
    "events/summer-party.txt": "Last Friday in June, in the yard.\nMusic: Omar brings his speaker.\n",
    "finance/travel.txt": "Trips of this year\n==================\n\nMarch   Utrecht    bike fair        2 people\nApril   Leeds      supplier visit   1 person\n"
                          "June    Bergen     training         3 people\nJune    Ghent      race day         4 people\nOctober Malmo      supplier visit   2 people\n",
    "finance/petty-cash.txt": "Coffee       18.40\nStamps        9.60\nLight bulbs  12.00\n",
    "finance/invoices/2204.txt": "Invoice 2204\nTo: Hillside School\nFor: 12 helmets\nPaid: yes\n",
    "finance/invoices/2205.txt": "Invoice 2205\nTo: City Courier\nFor: 3 cargo bikes\nPaid: no\n",
    "finance/invoices/2206.txt": "Invoice 2206\nTo: Lake Camping\nFor: 10 bikes for a week\nPaid: yes\n",
    "it/printers.txt": "Lobby: works\nWorkshop: out of toner\n",
    "it/laptops/loans.txt": "Laptop 1: Omar Reyes\nLaptop 2: nobody\nLaptop 3: Rosa Lindt, until Friday\n",
    "it/laptops/repairs.txt": "Laptop 4: the screen is broken. Sent away on Monday.\n",
    "post/parcels.txt": "Parcels wait behind the front desk.\nBig ones go to the workshop.\n",
}


def files_with(text: str) -> list[str]:
    return [name for name, body in OFFICE.items() if text.lower() in body.lower()]


ROSA, UNPAID, PROJECTOR = files_with("Rosa Lindt"), files_with("Paid: no"), files_with("projector")
assert len(UNPAID) == len(PROJECTOR) == 1 and len(ROSA) == 4
BERGEN = next(n for n, line in enumerate(OFFICE["finance/travel.txt"].splitlines(), 1) if "Bergen" in line)

# ---------- 4e: Ben's PC, and four extensions ----------
PYTHONS = r"""Ben's PC. In the terminal, everything works. With the Run button, the same program stops with an error.
(Made up. On your own PC, the list can look a little different.)


In the terminal:

  PS C:\Users\ben\Documents\GitHub\MiloCyberCourse> py --version
  Python 3.13.5
  PS C:\Users\ben\Documents\GitHub\MiloCyberCourse> py -0
   -V:3.13 *        Python 3.13 (64-bit)
   -V:3.12          Python 3.12 (64-bit)
   -V:3.9           Python 3.9 (64-bit)

At the bottom right of his VS Code window, with a .py file open:

  Python   3.9.13
"""
EXTENSIONS = """Four extensions, as the Extensions view might show them. (A is real. B, C and D are made up for this exercise.)


A   Python
    Identifier:   ms-python.python
    Publisher:    Microsoft, with a blue check mark (microsoft.com)
    Installs:     more than 100 million
    About:        run, debug and check Python programs

B   Python
    Identifier:   ms-pyhton.python
    Publisher:    Microsft, no check mark
    Installs:     1,904
    About:        run, debug and check Python programs. First published 5 days ago

C   Quiet Harbor Colors
    Identifier:   quiet-harbor.colors
    Publisher:    quiet-harbor, with a blue check mark (quiet-harbor.example.com)
    Installs:     62,000
    About:        dark colors for your editor
    Newest note:  "Now downloads a helper program from files.example.net, and starts it."

D   Spell Friend
    Identifier:   wordsmith.spell-friend
    Publisher:    wordsmith, no check mark
    Installs:     3.1 million, for 6 years
    About:        underlines spelling mistakes in text files. The source code is public, and questions get answers
"""

# ---------- 4f: three setup checks (the names and purposes are those of scripts/check_setup.py; tests/test_course4.py compares them) ----------
PURPOSE = {
    "Python 3.12 or newer": "runs your programs and the grader",
    "Terminal is in the main course folder": "the grader and the lessons' commands expect to start here",
    "Git": "GitHub Desktop and the grader use it to track your work",
    "Your own copy (fork) of the course": "pushing to your fork is how GitHub grades your work and backs it up",
    "pytest (the grader)": "checks your answers and prints the results table",
    "Reference solutions, next to the course": "the grader compares your results with them (don't open them!)",
    "VS Code": "where you read lessons, edit files and run code",
}
PIP = "py -m pip install -r requirements.txt"


def setup_check(who: str, story: str, prompt: str, wrong: dict[str, tuple[str, str, str]]) -> str:
    """wrong: {name: (mark, what it says, next step)} for the lines that aren't OK."""
    home = rf"C:\Users\{who.lower()}\Documents\GitHub"
    fine = {
        "Python 3.12 or newer": "you have 3.12.10", "Terminal is in the main course folder": rf"{home}\MiloCyberCourse", "Git": "git version 2.47.1.windows.1",
        "Your own copy (fork) of the course": f"https://github.com/{who.upper()}S-USERNAME/MiloCyberCourse.git", "pytest (the grader)": "installed",
        "Reference solutions, next to the course": rf"{home}\MiloCyberCourse-solutions",
        "VS Code": rf"C:\Users\{who.lower()}\AppData\Local\Programs\Microsoft VS Code\bin\code.CMD",
    }
    out = [f"{who}. {story}", "(Made up, but it's the real check.)", "", "", prompt, "Milo Cyber Course: setup check", ""]
    for name, purpose in PURPOSE.items():
        mark, detail, step = wrong.get(name, ("  OK  ", fine[name], ""))
        out += [f"[{mark}] {name}: {detail}", f"         what it's for: {purpose}"] + ([f"         next step: {step}"] if step else []) + [""]
    count = sum(mark == " FIX  " for mark, *_ in wrong.values())
    return "\n".join([*out, f"{count} thing(s) to fix above. Fix them in order, top first, then run this check again.",
                      "Stuck? This is a setup problem, not you: ask your mentor (guide/WHEN-YOU-ARE-STUCK.md, part 1).", ""])


NO_PYTEST = (" FIX  ", "not installed", PIP)
SETUPS = {
    "setup-ana.txt": setup_check("Ana", "She can open every lesson, but the grader doesn't start.",
                                 r"PS C:\Users\ana\Documents\GitHub\MiloCyberCourse> py scripts\check_setup.py",
                                 {"pytest (the grader)": NO_PYTEST,
                                  "VS Code": (" skip ", "'code' not found on PATH", "install VS Code (the setup script does), then open a NEW terminal")}),
    "setup-ben.txt": setup_check("Ben", "Yesterday everything worked. Today he opened VS Code in another way.",
                                 r"PS C:\Users\ben\Documents\GitHub> py MiloCyberCourse\scripts\check_setup.py",
                                 {"Terminal is in the main course folder": (" FIX  ", r"C:\Users\ben\Documents\GitHub",
                                                                            r'cd "C:\Users\ben\Documents\GitHub\MiloCyberCourse"')}),
    "setup-cleo.txt": setup_check("Cleo", "She has had this PC for years. pytest worked on it once, for another project.",
                                  r"PS C:\Users\cleo\Documents\GitHub\MiloCyberCourse> py scripts\check_setup.py",
                                  {"Python 3.12 or newer": (" FIX  ", "you have 3.10.11", "run the setup script again (guide/SETUP.md, step 4), then open a NEW terminal"),
                                   "pytest (the grader)": NO_PYTEST}),
}
PIP_MESSAGES = """Somebody typed the shopping list practice-requirements.txt by hand, and pip refused it. The first message was:

  ERROR: Invalid requirement: 'matplotlib=>3.8': Expected semicolon (after name with no version specifier) or end
      matplotlib=>3.8
                ^ (from line 6 of practice-requirements.txt)

They repaired that line. Then came the second one:

  ERROR: Could not find a version that satisfies the requirement pytset>=8 (from versions: none)
  ERROR: No matching distribution found for pytset>=8
"""
LIST = "# A shopping list for pip, with two mistakes. pip-messages.txt says what pip thinks of it.\n# (Don't install from this file. Only repair it.)\n"
LIST_BAD = LIST + "# FILLMEIN: delete this line when the list is right.\npytset>=8\npandas>=2.2\nmatplotlib=>3.8\nopenpyxl>=3.1\n"
LIST_GOOD = LIST + "pytest>=8\npandas>=2.2\nmatplotlib>=3.8\nopenpyxl>=3.1\n"
assert LIST_BAD.splitlines()[5] == "matplotlib=>3.8"

PRACTICE = {
    "4b_vs_code/windows.txt": WINDOWS,
    "4b_vs_code/stock-list.txt": "\n".join(STOCK) + "\n",
    **{f"4c_files_in_the_editor/office/{name}": body for name, body in OFFICE.items()},
    "4e_interpreters/pythons.txt": PYTHONS,
    "4e_interpreters/extensions.txt": EXTENSIONS,
    **{f"4f_setup_check/{name}": body for name, body in SETUPS.items()},
    "4f_setup_check/pip-messages.txt": PIP_MESSAGES,
}
ONLY_HERE = {   # what the learner makes themselves
    "4c_files_in_the_editor/my_notes/monday.txt": "Monday\nCall the printer company\nBack up the photos\n",
    "4c_files_in_the_editor/my_notes/hello.py": 'print("I made this file")\n',
    "4d_run_a_program/out/order.txt": "Customer: Harbor Bikes\nBoxes: 45\nTotal: 540\n",
    "4f_setup_check/practice-requirements.txt": LIST_GOOD,
}

# ---------- the questions ----------
CITIES_ASKED = "\n".join("     " + line for line in CITIES.splitlines())
QUESTIONS = {
    "4a_source_code/quiz.txt": ("4a", [
        ("q1", f"Read this program from top to bottom:\n{CITIES_ASKED}\nWhat does the first print show? Write the whole line.", FIRST, "The idea, part 2: which value does city have when that line is done? One line starts with #."),
        ("q2", "And what does the second print show?", THEN, "The idea, part 2: a later line can give the name a new value."),
        ("q3", "Which of these is a plain text file?\n  a) notepad.exe   b) photo.jpg   c) card.py", "c", "The idea, part 1: which one could you read in Notepad?"),
        ("q4", "Who reads a line that starts with # ?\n  a) only people   b) only Python   c) both", "a", "The idea, part 2: the comment."),
        ("q5", "You open a program in Notepad. The colors are gone. What happened to the file?\n  a) it's damaged   b) nothing: the editor makes the colors, they aren't in the file   c) Notepad deleted them", "b", "The idea, part 3: who makes the colors?"),
        ("q6", "Everything below line 8 suddenly has the color of a text in quotes. What is the likely reason?\n  a) a quote is missing at the end of a text   b) the file is too long   c) line 8 is a comment", "a", "The idea, part 3: the color goes on until the text ends."),
        ("q7", "A colleague writes a program in Word and saves it as plan.docx. Can Python run it? (yes or no)", "no", "The idea, part 4: what else is in a .docx?"),
    ]),
    "4b_vs_code/answers.txt": ("4b", [
        ("q1", "Look at windows.txt. Who opened no folder at all, only a single file?", "ana", "The idea, part 2: what does the explorer say when no folder is open?"),
        ("q2", "Who opened a folder that's too high: the one that contains the course folder?", "dan", "The idea, part 2: compare the top of the explorer with the picture."),
        ("q3", "And who opened a folder that's too low, inside the course folder?", "ben", "The idea, part 2: which name is at the top of the explorer?"),
        ("q4", "One colleague opened the right folder, and has another problem. Which kind is it? (setup / folder / typo / permission)", "typo", "The idea, part 2: find the window that's right, then read its command letter by letter."),
        ("q5", "Which menu entry do Ana, Ben and Dan need?\n  a) File > Open File...   b) File > Open Folder...   c) File > New File...", "b", "The idea, part 2: the first sentence."),
        ("q6", f"Open stock-list.txt and go to line {STOCK_LINE} (Ctrl+G). What does that line say?", STOCK[STOCK_LINE - 1], "Try it, step 3: Ctrl+G, then the number."),
        ("q7", "Which tab of the panel shows mistakes that the editor sees in your text, before you run it? (Terminal / Problems / Output)", "problems", "The idea, part 3: the table with the three tabs."),
        ("q8", "Your program prints a line. In which tab do you see it? (Terminal / Problems / Output)", "terminal", "The idea, part 3: the name of one of the tabs is misleading."),
        ("q9", "You forgot the shortcut for zooming in. Which keys open the list with every command?", "ctrl+shift+p | ctrl shift p | ctrl + shift + p | ctrl-shift-p | f1 | cmd+shift+p", "The idea, part 4."),
    ]),
    "4c_files_in_the_editor/answers.txt": ("4c", [
        ("q1", "Find the file loans.txt by its name. In which folder is it?", "laptops | it/laptops | office/it/laptops", "The idea, part 3: Ctrl+P. The folder is behind the name, in grey."),
        ("q2", "Which file in the office folder knows where the projector is?", "green-room.txt | green-room | office/building/rooms/green-room.txt | building/rooms/green-room.txt | rooms/green-room.txt", "The idea, part 3: you know a word from inside the file, and not its name."),
        ("q3", "How many files in the office folder mention Rosa Lindt?", f"{len(ROSA)} | four", "The idea, part 3: right-click the office folder, Find in Folder. The line under the box counts the files."),
        ("q4", "One invoice isn't paid yet. What's its number?", UNPAID[0].split("/")[-1][:-4], "The idea, part 3: every invoice has a line that starts with Paid: . Search for all of it."),
        ("q5", "Open finance\\travel.txt. On which line is the trip to Bergen? (the line number)", str(BERGEN), "The idea, part 3: Ctrl+F. The numbers on the left count the empty line too."),
        ("q6", "The tab of your file has a dot where the x should be. What does that mean?\n  a) the file has an error   b) your last changes aren't on the disk yet   c) the file is open twice", "b", "The idea, part 1: the picture."),
        ("q7", "You changed a file and forgot to save it. You run the grader. Which version does it see?\n  a) the one on your screen   b) the last one you saved   c) neither", "b", "The idea, part 1: programs read the disk."),
        ("q8", "A new program has no colors, and its full name is report.py.txt. What do you do?\n  a) rename it, so that it ends in .py   b) install it   c) type the colors", "a", "The idea, part 2: which ending counts?"),
        ("q9", "You saved something wrong over a good file, and closed the tab. Where does VS Code keep the earlier version?\n  a) in the Recycle Bin   b) in the Problems tab   c) in the Timeline", "c", "The idea, part 4."),
    ]),
    "4d_run_a_program/answers.txt": ("4d", [
        ("q1", "The terminal is in the main course folder, and you press the Run button on order.py. The program stops. What is the name of the error, in the last line?", "filenotfounderror", "The idea, part 2: the program looks for customer.txt in the terminal's folder."),
        ("q2", "Which kind of problem is that? (setup / folder / typo / permission)", "folder", "The idea, part 2: the file is there, but not where the program looks."),
        ("q3", "You go to the lesson's folder with cd, and run order.py from there, before you change anything. What is the total?", ORDER_BEFORE,
         "The idea, part 1: from inside the folder, type py and the name of the file. If you've changed the boxes already: put 30 back for a moment."),
        ("q4", "Run slow_backup.py, and stop it when nothing happens any more. What was the last line it printed before it hung?", "Waiting for a reply from the backup server...", "The idea, part 3: the line above the ^C and the traceback."),
        ("q5", "And what is the name of the error, after you stopped it?", "keyboardinterrupt", "The idea, part 3: read the last line. It isn't a mistake in the program."),
        ("q6", "You change order.py, don't save it, and type   py order.py   in the terminal. What runs?\n  a) the new version   b) the old version   c) nothing", "b", "The idea, part 1: what does Python read, your screen or the disk?"),
        ("q7", "You ran a program with   > out\\list.txt   at the end. Nothing shows in the terminal. Why?\n  a) the program is broken   b) the output went into the file   c) the terminal is full", "b", "The idea, part 4: what does > do?"),
    ]),
    "4e_interpreters/answers.txt": ("4e", [
        ("q1", "Run version_check.py. What is the code word?", "BLUE-HERON | blue heron", "Try it: py version_check.py, from this lesson's folder. No code word? Then see The idea, part 2."),
        ("q2", "Look at pythons.txt. How many Pythons are on Ben's PC?", "3 | three", "The idea, part 2: py -0 shows one per line."),
        ("q3", "Ben types   py order.py   . Which version runs it? (two numbers, like 3.10)", "3.13 | 3.13.5 | python 3.13", "The idea, part 2: what does the star mean?"),
        ("q4", "Ben presses the Run button. Which version runs it now?", "3.9 | 3.9.13 | python 3.9", "The idea, part 2: the Run button takes the one that VS Code shows."),
        ("q5", "Which command of the Command Palette repairs that?\n  a) Python: Select Interpreter   b) File: Save All   c) View: Zoom In", "a", "The idea, part 2: the two steps below the table."),
        ("q6", "Look at extensions.txt. Which one would you install to run Python? (the letter)", "a", "The idea, part 4: read the identifier and the publisher, letter by letter."),
        ("q7", "Which one pretends to be another one? (the letter)", "b", "The idea, part 4: compare the identifiers. This is 0b and 0d again."),
        ("q8", "Which one has a check mark, and now does something that its job doesn't need? (the letter)", "c", "The idea, part 4: why would colors need that?"),
        ("q9", "What does the blue check mark prove?\n  a) Microsoft tested the extension   b) the publisher owns that domain name   c) the extension is safe", "b", "The idea, part 4: what the check mark says, and what not."),
        ("q10", "An extension runs inside VS Code. What may it do with your files?\n  a) nothing   b) only read .py files   c) whatever you may do", "c", "The idea, part 3: with whose rights does it run?"),
    ]),
    "4f_setup_check/answers.txt": ("4f", [
        ("q1", "setup-ana.txt: which tool does Ana have to install?", "pytest | pytest (the grader)", "The idea, part 1: look for the mark FIX, and not for skip."),
        ("q2", "Does Ana have to do something about the line with skip? (yes or no)", "no", "The idea, part 1: the table with the three marks."),
        ("q3", "setup-ben.txt: what kind of problem does Ben have? (setup / folder / typo / permission)", "folder", "The idea, part 1: compare the line with FIX with his prompt."),
        ("q4", "setup-cleo.txt has two times FIX. Which one does Cleo repair first? (one word)", "python | python 3.12 | python 3.12 or newer", "The idea, part 1: in which order?"),
        ("q5", "Cleo installed the new Python. In the same terminal, the check still finds the old one. What does she try first?\n  a) install it again   b) open a new terminal   c) delete the course folder", "b", "The idea, part 1: the next step says it, in capitals. It's 1f again."),
        ("q6", "Now Python is fine, but pytest is still missing, although Cleo installed it last year. Why?\n  a) packages get too old after a year   b) it was installed for the old Python, and the new one has its own packages   c) Git deleted it", "b", "The idea, part 3: for which Python does pip install?"),
        ("q7", "What does the line   pytest>=8   ask for?\n  a) exactly version 8   b) version 8 or newer   c) eight copies of pytest", "b", "The idea, part 2: the shopping list."),
        ("q8", "Run the check on your own PC, and repair what it finds. When everything is right, which two words begin its last line?", "all set | all set.", "Your turn, step 1. If something doesn't get right, ask your mentor: it's a setup problem, not you."),
    ]),
    "4g_error_messages/quiz.txt": ("4g", [
        ("q1", "Here is an error:\n     Traceback (most recent call last):\n       File \"C:\\work\\guests.py\", line 12, in <module>\n         print(\"Coming:\", comming)\n                          ^^^^^^^\n     NameError: name 'comming' is not defined\nIn which line of the program did it happen? (the number)", "12", "The idea, part 1: the line that starts with File."),
        ("q2", "What do you do about that error?\n  a) install comming with pip   b) compare the spelling with the line where the name got its value   c) move the file", "b", "The idea, part 3: the row for NameError."),
        ("q3", "A program has a SyntaxError in line 20. How many of its lines run?\n  a) none   b) 19   c) all but line 20", "a", "The idea, part 2: when does Python check the whole text?"),
        ("q4", "A program has a NameError in line 20. Do the lines before it run? (yes or no)", "yes", "The idea, part 2: when does Python find this one?"),
        ("q5", "Which error do you get for   \"Rooms: \" + 5   ?", "typeerror", "The idea, part 3: a text and a number don't fit together with a plus."),
        ("q6", "ModuleNotFoundError: No module named 'pandas'. The name is spelled right. What do you do?\n  a) pip: install the packages of the course   b) write pandas in quotes   c) make a file with that name", "a", "The idea, part 3: the row for ModuleNotFoundError. It's 4f again."),
        ("q7", "You repaired one mistake, and now there's a different error, further down. Is that progress? (yes or no)", "yes", "The idea, part 4: Python shows one at a time."),
    ]),
    "4h_debugger/answers.txt": ("4h", [
        ("q1", "Put a breakpoint on line 5 of parcel.py (total = total + 16), and press F5. What is total while it's paused there?", at(5, "total = total + 16", "total"), "The idea, part 1: paused means: this line isn't done yet."),
        ("q2", "Press F10 once (step over). What is total now?", at(6, "boxes = boxes - 2", "total"), "The idea, part 2: now line 5 is done."),
        ("q3", "Go on with F10 until line 9 (total = 0) is the marked one. What is boxes?", at(9, "total = 0", "boxes"), "The idea, part 3: the list of variables on the left."),
        ("q4", "And weight, at the same moment?", at(9, "total = 0", "weight"), "The idea, part 3: the value has a point in it."),
        ("q5", "When the program is over, how could you see that total was once more than 0?\n  a) not at all, unless you pause it earlier   b) in the last line of the output   c) in the file parcel.py", "a", "The idea, part 1: a normal run doesn't stop to show you anything."),
        ("q6", "invoice.py: which value is the first one that isn't like on paper? (work / discount / after / tax / total)", "after", "The idea, part 4: compare after every F10. The later ones are only wrong because of this one."),
        ("q7", "A yellow mark is on line 7. Is line 7 done already? (yes or no)", "no", "The idea, part 1: the marked line is the next one."),
    ]),
}

ASSESSMENT = {
    "a": [
        ("q1", "Which of these files holds source code?\n  a) setup.exe   b) tidy.py   c) logo.png", "b", "4a: which one is plain text for an interpreter?"),
        ("q2", "Read this program:\n     color = \"red\"\n     color = \"blue\"\n     # color = \"green\"\n     print(color)\nWhat does it print?", "blue", "4a: from top to bottom, and what about the line with # ?"),
        ("q3", "The terminal says   PS C:\\Users\\eve\\Documents>   and the grader isn't found. What did Eve open in VS Code?\n  a) the course folder   b) a folder that isn't the course folder   c) the terminal of another PC", "b", "4b: the terminal starts in the folder that's open."),
        ("q4", "In which tab of the panel do you type commands? (Terminal / Problems / Output)", "terminal", "4b: three tabs, three jobs."),
        ("q5", "You want to find every file that mentions 192.0.2.14. Which keys?\n  a) Ctrl+P   b) Ctrl+S   c) Ctrl+Shift+F", "c", "4c: by name, or by the text inside?"),
        ("q6", "You fixed a mistake, but the program still does the old thing. The tab has a dot. What did you forget?\n  a) to save   b) to restart the PC   c) to close the terminal", "a", "4c: what does the dot mean?"),
        ("q7", "log_report.py opens the file log.txt by its plain name. In which folder does Python look for it?\n  a) in the folder of log_report.py   b) in the terminal's current folder   c) in every folder", "b", "4d: whose folder counts?"),
        ("q8", "A program hangs. Which keys stop it, in the terminal?", "ctrl+c | ctrl c | ctrl + c | ctrl-c | control+c", "4d: two keys."),
        ("q9", "What does an interpreter do?\n  a) it colors the code   b) it reads source code and runs it   c) it searches for files", "b", "4e: what is py?"),
        ("q10", "py -0 shows a star next to one version. What does the star mean?\n  a) it's the newest that exists   b) it's the one that py starts   c) it's broken", "b", "4e: several Pythons on one PC."),
        ("q11", "An extension for a clock wants to be installed. Its publisher is unknown, it's 3 days old and has 40 installs. Best choice?\n  a) install it: it's only a clock   b) don't install it, or look for a known one first   c) install it as administrator", "b", "4e: with whose rights does it run?"),
        ("q12", "The setup check shows   FIX   on the second and on the fifth line. Where do you start? (second or fifth)", "second", "4f: in which order?"),
        ("q13", "Which file is the shopping list of packages for this course?", "requirements.txt | requirements", "4f: pip reads it with -r."),
        ("q14", "Here is an error:\n     Traceback (most recent call last):\n       File \"C:\\work\\week.py\", line 8, in <module>\n         print(\"Days: \" + days)\n               ~~~~~~~~~^~~~~~\n     TypeError: can only concatenate str (not \"int\") to str\nWhat is wrong?\n  a) days has no value   b) a text and a number are joined with a plus   c) the file week.py is missing", "b", "4g: the row for TypeError."),
        ("q15", "SyntaxError: '(' was never closed. What is missing?", ") | a ) | bracket | a bracket | closing bracket | a closing bracket | the closing bracket | parenthesis | closing parenthesis | a closing parenthesis | the ) | a parenthesis", "4g: read the message as a sentence."),
        ("q16", "The debugger is paused on the line   total = 5   . The line before was   total = 2   . What is total now?", "2 | two", "4h: is the marked line done?"),
        ("q17", "Which key runs one line and pauses again at the next one?", "f10", "4h: step over."),
        ("q18", "A program can read a file, but isn't allowed to write into C:\\Windows. Which kind of problem is that? (setup / folder / typo / permission)", "permission", "0f: the four kinds of problem."),
    ],
    "b": [
        ("q1", "Why can you read tidy.py in Notepad, but not tidy.exe?\n  a) tidy.py is plain text   b) tidy.py is smaller   c) Notepad only opens Python files", "a", "4a: what is a program that you write yourself?"),
        ("q2", "Read this program:\n     seats = 4\n     print(\"Seats:\", seats)\n     seats = 6\nWhat does it print? Write the whole line.", "Seats: 4", "4a: which value does seats have when print's turn comes?"),
        ("q3", "At the top of the explorer you read GRADER. Which folder is open?\n  a) the main course folder   b) a folder inside the course folder   c) the folder that contains the course", "b", "4b: what should be at the top?"),
        ("q4", "A red number appears at the Problems tab, before you ran anything. Where does it come from?\n  a) the editor read your text and found something   b) the program failed   c) the internet is gone", "a", "4b: three tabs, three jobs."),
        ("q5", "You know that a file is called something with backup. Which keys find it fastest?\n  a) Ctrl+P   b) Ctrl+F   c) Ctrl+Z", "a", "4c: by name, or by the text inside?"),
        ("q6", "You make a new file, and its name should be plan.py. What happens if you call it plan.txt?\n  a) nothing: the ending is only decoration   b) VS Code treats it as text, and you can't use the Run button   c) Python deletes it", "b", "4c: the ending says what it is."),
        ("q7", "The Run button types a command into the terminal for you. Does it also change the terminal's folder? (yes or no)", "no", "4d: which folder does the terminal stay in?"),
        ("q8", "How do you keep the output of report.py in the file result.txt?\n  a) py report.py > result.txt   b) py result.txt report.py   c) Ctrl+C", "a", "4d: the arrow."),
        ("q9", "Which command shows the version of the Python that py starts?", "py --version | py -v | python --version | python3 --version", "4e: two words, and the second one starts with two dashes."),
        ("q10", "It works in the terminal, but not with the Run button. What do you compare first?\n  a) the two Python versions   b) the two keyboards   c) the size of the window", "a", "4e: who chooses the interpreter in each case?"),
        ("q11", "An extension has a blue check mark. Can it still do harm? (yes or no)", "yes", "4e: what does the check mark prove?"),
        ("q12", "The setup check says   skip   next to a tool. What does that mean?\n  a) you have to install it now   b) it's missing, but it isn't needed for the check to pass   c) it's broken", "b", "4f: the three marks."),
        ("q13", "Which program installs Python packages?", "pip | pip3 | py -m pip", "4f: a short word."),
        ("q14", "Here is an error:\n     Traceback (most recent call last):\n       File \"C:\\work\\plan.py\", line 5, in <module>\n         tasks = open(\"task.txt\").read()\n                 ~~~~^^^^^^^^^^^^\n     FileNotFoundError: [Errno 2] No such file or directory: 'task.txt'\nThe file next to it is called tasks.txt. What do you do?\n  a) repair the name in line 5   b) install task.txt   c) run it as administrator", "a", "4g: the row for FileNotFoundError."),
        ("q15", "Which part of a long error message do you read first? (the first line or the last line)", "the last line | last line | last | the last", "4g: from the bottom."),
        ("q16", "You want to see a value just before line 12 changes it. What do you put on line 12?", "breakpoint | a breakpoint | red dot | a red dot | the breakpoint", "4h: the red dot."),
        ("q17", "A program ends without an error, but the result is wrong. Which tool shows you every value, line by line?", "debugger | the debugger | a debugger | vs code debugger", "4h: a tool that pauses."),
        ("q18", "You type   py plan.py   and py isn't recognized, right after installing Python. What do you try first?\n  a) buy a new PC   b) open a new terminal   c) rename plan.py", "b", "1f: when does a terminal read PATH?"),
    ],
}


def main() -> None:
    for root, reference in ((COURSE, False), (HERE, True)):
        for rel, body in PRACTICE.items():
            write(root, f"{T}/{rel}", body)
        for rel, (item, questions) in QUESTIONS.items():
            write(root, f"{T}/{rel}", answers_file(item, questions, reference))
        for version, questions in ASSESSMENT.items():
            assert len(questions) == 18 and all(re.match(r"\d[a-z]: ", hint) for *_, hint in questions)
            write(root, f"{T}/4i_assessment/quiz_{version}.txt", answers_file("4i", questions, reference))
    write(COURSE, f"{T}/4f_setup_check/practice-requirements.txt", LIST_BAD)
    for rel, body in ONLY_HERE.items():
        write(HERE, f"{T}/{rel}", body)
    print(f"wrote {len(QUESTIONS)} question files, {len(ASSESSMENT)} versions of the assessment and {len(PRACTICE)} practice files into {COURSE} and {HERE}")


if __name__ == "__main__":
    main()
