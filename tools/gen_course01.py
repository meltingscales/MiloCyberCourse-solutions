"""Generate course0 and course1's answer files and practice data into BOTH repos (deterministic).

    python tools/gen_course01.py ../MiloCyberCourse

For every lesson it writes:
  * answers.txt: the learner's copy (questions as comments, `FILLMEIN` answers) into the course repo, and the reference copy
    (answers, `a | b` alternatives, `#hint` lines) here. The grader's check_answers() compares the two.
  * practice files (sample folders, logs, small programs) into both repos.
  * 1d_build: the starting inbox into the course repo only, the finished tree here only. Its BUILD-HERE.md (both repos) tells
    the grader's whole-tree check not to expect the finished tree in a fresh skeleton.
Re-running it overwrites these files, so run it only on upstream, never on a learner's fork.
"""
import sys
from pathlib import Path

SOL = Path(__file__).resolve().parent.parent
COURSE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else SOL.parent / "MiloCyberCourse"
C0 = "courses/course0-computerFoundations"
C1 = "courses/course1-terminal"

# (key, question lines, accepted answers "a | b", hint)
Q = tuple[str, str, str, str]

LESSONS: dict[str, tuple[str, list[Q]]] = {
    f"{C0}/0a_operating_system": ("0a", [
        ("q1", "Which of these is an operating system?\n  a) Microsoft Word   b) Windows 11   c) Google Chrome   d) a .docx file",
         "b", "The idea, part 1: the OS runs the whole computer; the others run on top of it."),
        ("q2", "You double-click report.docx. What happens?\n  a) the file runs itself\n  b) Windows starts the program for .docx files (like Word), and that program opens the file\n  c) Windows turns the file into a program\n  d) nothing: documents can't be opened",
         "b", "The idea, part 2: documents never run by themselves."),
        ("q3", "Which one of these is a program?\n  a) notes.txt   b) photo.jpg   c) notepad.exe   d) budget.xlsx",
         "c", "Programs do things; files hold things. Look at the endings."),
        ("q4", "Your music app saves a song. Who actually writes it onto the disk?\n  a) the app, directly   b) the operating system, when the app asks it to   c) the internet   d) the keyboard",
         "b", "The idea, part 3: programs have to ask."),
        ("q5", "Name one operating system that isn't Windows.",
         "macos | mac os | mac os x | os x | osx | mac | linux | ubuntu | debian | fedora | mint | linux mint | android | ios | ipados | chromeos | chrome os | freebsd | unix",
         "The idea, part 1 names several: what runs Macs, phones and most servers?"),
        ("q6", "Why does it help security that programs have to ask the OS before touching files?\n  a) it makes programs faster\n  b) the OS can say no, so a program only gets what it's allowed\n  c) it saves disk space\n  d) it doesn't help",
         "b", "The idea, part 3: the OS can refuse."),
    ]),
    f"{C0}/0b_files_and_extensions": ("0b", [
        ("q1", "How many FILES are in the sample_downloads folder?", "6 | six", "Count files only; turn on extensions first."),
        ("q2", "What is the real extension of invoice.pdf.exe?", ".exe | exe", "The extension is only what comes after the LAST dot."),
        ("q3", "To Windows, is invoice.pdf.exe a document or a program?", "program | a program", "Look at its real extension in the table in The idea."),
        ("q4", "Which file in sample_downloads has no extension at all?", "readme", "Look for a name with no dot in it."),
        ("q5", "With extensions hidden, what name would File Explorer show for invoice.pdf.exe?", "invoice.pdf",
         "Hiding extensions removes only the last one."),
        ("q6", "Which app would Windows usually open budget.csv with?\n  a) Excel or another spreadsheet app   b) Photos   c) a music player   d) the web browser",
         "a", "See the table in The idea, part 1."),
        ("q7", "Why do attackers name files like invoice.pdf.exe?\n  a) to make the file smaller\n  b) so it looks like a harmless document when it's really a program\n  c) because Windows needs two extensions\n  d) it's a typo",
         "b", "The idea, part 2."),
    ]),
    f"{C0}/0c_local_and_remote": ("0c", [
        ("q1", "A Google Doc you edit in your browser is stored...\n  a) on your computer (local)   b) on Google's computers (remote)", "b",
         "The idea, part 1: your browser shows a copy."),
        ("q2", "A file in your Downloads folder is...\n  a) local   b) remote", "a", "The idea, part 1: it's on your own disk."),
        ("q3", "You download setup.exe. Has anything been installed yet?\n  a) yes   b) no: you only have the installer file", "b",
         "The idea, part 2: downloading is not installing."),
        ("q4", "What does installing a program usually do?\n  a) copies its files into Program Files and adds it to the Start menu (sometimes to the PATH too)\n  b) deletes the download\n  c) uploads it to the internet\n  d) nothing",
         "a", "The idea, part 2."),
        ("q5", "What's the name of the folder where browsers save downloads by default?", "downloads", "It's in your user folder, next to Documents."),
        ("q6", "Which is the safest place to get software?\n  a) a link in an unexpected email\n  b) a pop-up saying your PC is infected\n  c) the official website or app store of the software's maker\n  d) a random file-sharing site",
         "c", "The idea, part 3."),
        ("q7", "When is a downloaded file most likely to harm you?\n  a) as soon as it's downloaded\n  b) when you open or run it\n  c) never", "b",
         "The idea, part 3: the risky moment."),
    ]),
    f"{C0}/0d_processes": ("0d", [
        ("q1", "In tasklist.txt, how many chrome.exe processes are running?", "3 | three", "Count the lines that start with chrome.exe."),
        ("q2", "Notepad was opened twice. How many notepad.exe processes are in tasklist.txt?", "2 | two", "The idea, part 1: one program, many processes."),
        ("q3", "What is the PID of explorer.exe?", "4120", "The PID is the number in the second column."),
        ("q4", "Which single process uses the most memory? Write its name.", "chrome.exe | chrome | chrome.exe 6012 | 6012",
         "Compare the Mem Usage column as whole numbers (412,880 K is bigger than 98,304 K)."),
        ("q5", "One process name is a fake made to look like a real Windows process. Which name?", "svch0st.exe | svch0st",
         "Compare each name letter by letter with the real Windows ones in the same list."),
        ("q6", "You end a process in Task Manager. What happens?\n  a) the program is uninstalled\n  b) that running copy stops right away (unsaved work in it is lost)\n  c) the program file is deleted\n  d) the computer restarts",
         "b", "The idea, part 3."),
        ("q7", "What does PID stand for?", "process id | process identifier | process id number | process identification", "New words, at the top."),
    ]),
    f"{C0}/0e_users_and_admin": ("0e", [
        ("q1", "You open a PDF from an email and Windows asks \"Do you want to allow this app to make changes to your device?\" What should you do?\n  a) click Yes: it's probably fine\n  b) click No: opening a PDF never needs admin rights, so something is wrong\n  c) restart the computer\n  d) forward the email to a friend",
         "b", "The idea, part 3: did you just do something that should need this?"),
        ("q2", "Which of these needs administrator rights?\n  a) writing a Word document in your Documents folder\n  b) installing a program for every user of the PC\n  c) browsing a website\n  d) changing your own desktop background",
         "b", "The idea, part 2: admin is for things that affect everyone."),
        ("q3", "Why use a standard (non-admin) account day to day?\n  a) it's faster\n  b) if malware runs as you, it can do less damage\n  c) admins can't browse the web\n  d) there's no reason",
         "b", "The idea, part 4, and the Example."),
        ("q4", "On Linux, which command runs one command as the administrator?", "sudo", "The idea, part 2: \"superuser do\"."),
        ("q5", "What is the Linux administrator account called?", "root", "New words, at the top."),
        ("q6", "\"Give every person and program only the access it needs\" is called...", "least privilege | principle of least privilege | the principle of least privilege",
         "New words, at the top."),
    ]),
    f"{C0}/0f_reading_errors": ("0f", [
        ("q1", "Error 1: in which FILE did it happen? (just the file name)", "add.py", "Look at the line that starts with File, just above the last lines."),
        ("q2", "Error 1: on which LINE number?", "7", "Same line as the file name: \"line ...\"."),
        ("q3", "Error 1: what is the error's name (the word before the colon on the last line)?", "typeerror", "The last line starts with it."),
        ("q4", "Error 2: which kind of problem? (setup / folder / typo / permission)", "setup", "\"is not recognized\": see the table in The idea, part 3."),
        ("q5", "Error 3: which kind of problem? (setup / folder / typo / permission)", "folder", "\"No such file or directory\"."),
        ("q6", "Error 4: which kind of problem? (setup / folder / typo / permission)", "typo", "A SyntaxError means the code isn't written correctly."),
        ("q7", "Error 5: which kind of problem? (setup / folder / typo / permission)", "permission", "\"Permission denied\"."),
        ("q8", "Error 6: which kind of problem? (setup / folder / typo / permission)", "setup", "\"No module named ...\" means something isn't installed."),
        ("q9", "Error 4: on which LINE number is the mistake?", "12", "The File line just above it gives the number."),
    ]),
    f"{C1}/1a_meet_the_terminal": ("1a", [
        ("q1", "Your prompt shows   PS C:\\Users\\milo\\Documents>   Which folder are you in? (write the full path)",
         "c:\\users\\milo\\documents", "The idea, part 3: everything between PS and >."),
        ("q2", "In the command   py add.py --verbose   which program runs?", "py", "The idea, part 4: the first word."),
        ("q3", "In that same command, how many arguments are there?", "2 | two", "Everything after the command, split at the spaces."),
        ("q4", "Which key brings back the command you typed before?", "up | up arrow | arrow up | the up arrow | uparrow | ↑", "The idea, part 5."),
        ("q5", "Which key finishes typing a file or folder name for you?", "tab | the tab key", "The idea, part 5."),
        ("q6", "A command is stuck and won't stop. Which keys stop it?", "ctrl+c | ctrl c | ctrl-c | control+c | control c | control-c", "The idea, part 5."),
        ("q7", "Run   echo \"hello terminal\"   What does it print?", "hello terminal", "Try it in the VS Code terminal and copy what it prints."),
    ]),
    f"{C1}/1b_look_around": ("1b", [
        ("q1", "How many FOLDERS are directly inside maze (not counting folders inside those)?", "3 | three", "cd into maze and run ls."),
        ("q2", "What is the code word in treasure.txt?", "lantern", "Follow the notes: cat them as you go."),
        ("q3", "Write the path from the maze folder to the folder that holds treasure.txt (like  folder\\folder\\folder).",
         "cave\\right\\deeper | .\\cave\\right\\deeper | maze\\cave\\right\\deeper", "List the folders you cd'd into after maze, in order."),
        ("q4", "What does   cd ..   do?\n  a) goes into a folder named ..\n  b) goes up one level, to the folder that contains the current one\n  c) deletes the folder\n  d) goes to the C: drive",
         "b", "See the table in The idea, part 2."),
        ("q5", "Which command prints the folder you're in now?", "pwd | get-location | gl", "The idea, part 2: print working directory."),
        ("q6", "Which command lists what's inside the current folder?", "ls | dir | get-childitem | gci", "The idea, part 2."),
    ]),
    f"{C1}/1c_paths": ("1c", [
        ("q1", "What is the absolute path of mom.txt?", "c:\\users\\milo\\documents\\letters\\mom.txt", "The idea, part 1: start at C:\\ and list every folder."),
        ("q2", "You're in C:\\Users\\milo\\Documents. What's the relative path to mom.txt?", "letters\\mom.txt | .\\letters\\mom.txt",
         "The idea, part 2: start inside the current folder."),
        ("q3", "You're in C:\\Users\\milo\\Documents\\letters. What's the relative path to budget.xlsx?", "..\\budget.xlsx",
         "budget.xlsx is one level up: see the table in part 3."),
        ("q4", "You're in C:\\Users\\milo\\Documents. What's the relative path to setup.exe?", "..\\downloads\\setup.exe",
         "Go up to milo, then down into Downloads."),
        ("q5", "What does a single dot   .   mean in a path?\n  a) this folder   b) the folder above   c) the C: drive   d) your home folder", "a", "The idea, part 3."),
        ("q6", "What does   ~   mean in PowerShell, Git Bash and Linux?\n  a) your home folder   b) the current folder   c) the Recycle Bin   d) the C: drive", "a", "The idea, part 4."),
        ("q7", "Is   letters\\mom.txt   an absolute or a relative path?", "relative", "Does it start with a drive like C:\\ ?"),
    ]),
    f"{C1}/1d_build": ("1d", [
        ("q1", "Which command makes a new folder?", "mkdir | md | new-item", "The table in The idea."),
        ("q2", "What's the difference between cp and mv?\n  a) there's no difference\n  b) cp makes a copy and leaves the original; mv moves it, so the original is gone\n  c) mv copies and cp deletes\n  d) cp only works on folders",
         "b", "The table in The idea."),
        ("built", "When your my_project folder is finished (see \"Your turn\"), write yes.", "yes", "Finish the folders and files, then write yes."),
    ]),
    f"{C1}/1e_run_programs": ("1e", [
        ("q1", "Run   py secret.py   inside the 1e_run_programs folder. What is the secret word?", "marmalade", "Your turn, step 1."),
        ("q2", "Run it with the argument --shout. What does it print after \"The secret word is:\"?", "marmalade! | marmalade", "Your turn, step 2."),
        ("q3", "Step 3 (running it from the main course folder): which kind of problem was that? (setup / folder / typo / permission)",
         "folder", "The idea, part 3."),
        ("q4", "Why did step 3 fail?\n  a) Python is broken\n  b) the program looks for clue.txt in the current folder, and you were in a different folder\n  c) the file was deleted\n  d) you need administrator rights",
         "b", "The idea, part 3."),
        ("q5", "What do you type to run a Python file called hello.py that's in the current folder?",
         "py hello.py | python hello.py | python3 hello.py | py .\\hello.py | python .\\hello.py | python3 ./hello.py", "The idea, part 1."),
    ]),
    f"{C1}/1f_path": ("1f", [
        ("q1", "Inside the 1f_path folder, run   .\\hello.cmd   What's the code word?", "compass", "Your turn, step 2."),
        ("q2", "Typing just   hello.cmd   (without .\\) says \"not recognized\". Why?\n  a) the file is broken\n  b) PowerShell only looks for commands in the PATH folders, not the current folder, unless you write .\\\n  c) you need administrator rights\n  d) .cmd files can't run",
         "b", "The idea, part 3."),
        ("q3", "What is PATH?\n  a) the folder you're in\n  b) a list of folders the shell searches for programs\n  c) a file's address\n  d) the internet", "b", "New words, at the top."),
        ("q4", "Which character separates the folders in PATH on Windows?", "; | semicolon | a semicolon", "Look at the command in The idea, part 1."),
        ("q5", "You just installed a program, but typing its name says \"not recognized\". What should you try first?\n  a) reinstall Windows\n  b) close the terminal and open a new one\n  c) buy a new PC\n  d) rename the program",
         "b", "The idea, part 2, cause 2."),
        ("q6", "Which PowerShell command tells you where a program (like py) lives?",
         "get-command | gcm | get-command py | gcm py | where.exe | where.exe py | where | where py", "The idea, part 1."),
    ]),
    f"{C1}/1g_shells": ("1g", [
        ("q1", "Which shell shows this prompt?   PS C:\\Users\\milo>", "powershell | windows powershell", "First table in The idea."),
        ("q2", "Which shell shows this prompt?   C:\\Users\\milo>", "cmd | command prompt | cmd.exe", "No PS at the start."),
        ("q3", "Which shell shows this prompt?   milo@laptop MINGW64 ~/Documents $", "git bash | gitbash | bash", "MINGW64 is the clue."),
        ("q4", "Which shell shows this prompt?   milo@laptop:~$", "linux | wsl | bash | ubuntu | linux bash | wsl bash", "No MINGW64, no C:\\."),
        ("q5", "In Git Bash, how do you write the folder C:\\Users\\milo ?", "/c/users/milo", "Second table, the C:\\Users\\milo row."),
        ("q6", "In WSL, how do you write the folder C:\\Users\\milo ?", "/mnt/c/users/milo", "Second table, the C:\\Users\\milo row."),
        ("q7", "Which command shows a file's contents in PowerShell, Git Bash AND Linux?", "cat", "Second table, \"show a file\"."),
        ("q8", "What's the Command Prompt (cmd) command that does the same job as ls?", "dir", "Second table, \"list files\"."),
    ]),
}

PRACTICE = "Practice file for lesson 0b. It is plain text and does nothing.\n"
TASKLIST = """\
Image Name                     PID Session Name        Session#    Mem Usage
========================= ======== ================ =========== ============
System Idle Process              0 Services                   0          8 K
System                           4 Services                   0      1,204 K
svchost.exe                    912 Services                   0     24,512 K
svchost.exe                   1068 Services                   0     18,904 K
explorer.exe                  4120 Console                    1     98,304 K
chrome.exe                    6012 Console                    1    412,880 K
chrome.exe                    6044 Console                    1    156,224 K
chrome.exe                    6100 Console                    1     88,112 K
notepad.exe                   7344 Console                    1     14,020 K
notepad.exe                   7512 Console                    1     13,876 K
Teams.exe                     8020 Console                    1    301,560 K
svch0st.exe                   9136 Console                    1     45,300 K
tasklist.exe                  9904 Console                    1      9,800 K
"""
ERRORS = r"""Six error messages from a practice PC. Lesson 0f's answers.txt asks about them.

=== Error 1 ===
Traceback (most recent call last):
  File "C:\Users\milo\MiloCyberCourse\add.py", line 7, in <module>
    total = first + second
TypeError: can only concatenate str (not "int") to str

=== Error 2 ===
py : The term 'py' is not recognized as the name of a cmdlet, function, script file, or operable program.
Check the spelling of the name, or if a path was included, verify that the path is correct and try again.

=== Error 3 ===
C:\Users\milo\AppData\Local\Programs\Python\Python312\python.exe: can't open file 'C:\\Users\\milo\\greet.py': [Errno 2] No such file or directory

=== Error 4 ===
  File "C:\Users\milo\MiloCyberCourse\slots.py", line 12
    if bet > 10
               ^
SyntaxError: expected ':'

=== Error 5 ===
Traceback (most recent call last):
  File "C:\Users\milo\MiloCyberCourse\edit_hosts.py", line 3, in <module>
    open("C:\\Windows\\System32\\drivers\\etc\\hosts", "w")
PermissionError: [Errno 13] Permission denied: 'C:\\Windows\\System32\\drivers\\etc\\hosts'

=== Error 6 ===
Traceback (most recent call last):
  File "C:\Users\milo\MiloCyberCourse\charts.py", line 1, in <module>
    import matplotlib
ModuleNotFoundError: No module named 'matplotlib'
"""
SECRET_PY = '''\
"""1e: a small program for practising running programs from the terminal. You don't need to understand the code yet.

It reads clue.txt from the CURRENT folder (the terminal's folder), so it only works when you run it from the folder that has clue.txt.
"""
import sys
from pathlib import Path

clue = Path("clue.txt")
if not clue.exists():
    sys.exit("I can't find clue.txt in the current folder. Which folder is the terminal in? (Try: pwd)")
word = clue.read_text(encoding="utf-8").strip()
if "--shout" in sys.argv[1:]:
    word = word.upper() + "!"
print(f"The secret word is: {word}")
'''
BUILD_HERE = """\
# Build here

You build things in this folder yourself (lesson 1d). The grader checks what you build, not what was here at the start.
"""

SHARED: dict[str, str] = {
    **{f"{C0}/0b_files_and_extensions/sample_downloads/{name}": PRACTICE for name in
       ("holiday-photo.jpg", "meeting-notes.txt", "budget.csv", "invoice.pdf.exe", "README", "song.mp3")},
    f"{C0}/0d_processes/tasklist.txt": TASKLIST,
    f"{C0}/0f_reading_errors/errors.txt": ERRORS,
    f"{C1}/1b_look_around/maze/start-here.txt": "Use ls to look around and cd to move. Find treasure.txt. Read notes with cat.\n",
    f"{C1}/1b_look_around/maze/forest/note.txt": "Nothing here but trees. Go back (cd ..) and try the cave.\n",
    f"{C1}/1b_look_around/maze/river/note.txt": "Too wet. Go back (cd ..) and try somewhere else.\n",
    f"{C1}/1b_look_around/maze/cave/note.txt": "It's dark. There are two tunnels: left and right.\n",
    f"{C1}/1b_look_around/maze/cave/left/note.txt": "Dead end. Go back with cd .. and try the other tunnel.\n",
    f"{C1}/1b_look_around/maze/cave/right/note.txt": "You hear something below. Go deeper.\n",
    f"{C1}/1b_look_around/maze/cave/right/deeper/treasure.txt": "You found it! The code word is: LANTERN\n",
    f"{C1}/1d_build/BUILD-HERE.md": BUILD_HERE,
    f"{C1}/1e_run_programs/secret.py": SECRET_PY,
    f"{C1}/1e_run_programs/clue.txt": "marmalade\n",
    f"{C1}/1f_path/hello.cmd": "@echo off\r\necho The code word is: COMPASS\r\n",
    f"{C1}/1f_path/hello.sh": "#!/bin/sh\necho \"The code word is: COMPASS\"\n",
}
REPORT = "Quarterly report: all systems normal. (Practice file for lesson 1d.)\n"
PHOTO = "Pretend this is a photo. (Practice file for lesson 1d.)\n"
TODO = "1. Learn mkdir. 2. Learn cp. 3. Learn mv. (Practice file for lesson 1d.)\n"
COURSE_ONLY = {  # 1d's starting state
    f"{C1}/1d_build/inbox/report.txt": REPORT,
    f"{C1}/1d_build/inbox/photo.jpg": PHOTO,
    f"{C1}/1d_build/inbox/todo.txt": TODO,
}
SOLUTIONS_ONLY = {  # 1d's finished state
    f"{C1}/1d_build/inbox/todo.txt": TODO,
    f"{C1}/1d_build/my_project/notes.txt": "hello\n",
    f"{C1}/1d_build/my_project/docs/report.txt": REPORT,
    f"{C1}/1d_build/my_project/docs/todo.txt": TODO,
    f"{C1}/1d_build/my_project/images/photo.jpg": PHOTO,
}


def answers_file(item: str, questions: list[Q], reference: bool) -> str:
    out = [f"# {item}: write your answer after each colon, in place of the placeholder, then save (Ctrl+S).",
           f"# Check your answers from the main course folder:  py -m pytest -k test_{item}",
           "# Multiple choice: write just the letter, like  q1: b",
           ""]
    for key, question, accepted, hint in questions:
        lines = question.splitlines()
        out.append(f"# {key}. {lines[0]}")
        out += [f"#  {line}" for line in lines[1:]]
        if reference:
            out.append(f"#hint {key}: {hint}")
        out.append(f"{key}: {accepted if reference else 'FILLMEIN'}")
        out.append("")
    return "\n".join(out)


def write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))  # exact bytes: no newline translation on Windows


def main() -> None:
    for folder, (item, questions) in LESSONS.items():
        write(COURSE, f"{folder}/answers.txt", answers_file(item, questions, reference=False))
        write(SOL, f"{folder}/answers.txt", answers_file(item, questions, reference=True))
    for rel, text in SHARED.items():
        write(COURSE, rel, text)
        write(SOL, rel, text)
    for rel, text in COURSE_ONLY.items():
        write(COURSE, rel, text)
    for rel, text in SOLUTIONS_ONLY.items():
        write(SOL, rel, text)
    print(f"wrote {len(LESSONS)} answer files and {len(SHARED)} practice files into {COURSE} and {SOL}")


if __name__ == "__main__":
    main()
