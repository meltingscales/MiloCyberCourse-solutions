"""Generate course0 and course1's answer files and practice data into BOTH repos (deterministic).

    python tools/gen_course01.py ../MiloCyberCourse

For every lesson it writes:
  * answers.txt: the learner's copy (questions as comments, `FILLMEIN` answers) into the course repo, and the reference copy
    (answers, `a | b` alternatives, `#hint` lines) here. The grader's check_answers() compares the two.
  * practice files (sample folders, logs, small programs) into both repos.
  * 0g and 1h, the assessments: quiz_a/b.txt and case_a/b.txt, with the practice PC and the folders that the cases are about.
  * 1d_build: the starting inbox into the course repo only, the finished tree here only. Its BUILD-HERE.md (both repos) tells
    the grader's whole-tree check not to expect the finished tree in a fresh skeleton.
Re-running it overwrites these files, so run it only on upstream, never on a learner's fork.
"""
import codecs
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
# Assessments: version A and version B of each part. Every hint starts with the lesson to reread ("Worth rereading: 0b").
KIND = "(setup / folder / typo / permission)"
A0, A1 = f"{C0}/0g_assessment", f"{C1}/1h_assessment"
ASSESSMENTS: dict[str, tuple[str, list[Q]]] = {
    f"{A0}/quiz_a.txt": ("0g", [
        ("q1", "Which one is NOT an operating system?\n  a) Linux   b) Android   c) Excel   d) macOS", "c", "0a: the operating system runs the whole computer; the others run on top of it."),
        ("q2", "You double-click holiday.png. What actually runs?\n  a) the picture itself   b) the program that Windows uses for .png files   c) nothing   d) the internet", "b", "0a: files don't run by themselves; a program opens them."),
        ("q3", "A drawing app wants to save a file. Who decides whether that's allowed?\n  a) the operating system   b) the drawing app   c) the file   d) the screen", "a", "0a: programs have to ask."),
        ("q4", "What is the real extension of cv.docx.exe?", ".exe | exe", "0b: only what comes after the LAST dot counts."),
        ("q5", "File Explorer hides extensions, and shows a file as   photo.jpg   Which of these can its real name be?\n  a) photo.jpg.exe   b) photo.exe   c) photo.exe.jpg   d) photo", "a", "0b: hiding removes only the last extension. Put one back behind the name you see."),
        ("q6", "Your notes are in a file on your own desktop. Local or remote? (local / remote)", "local", "0c: whose disk is the file on?"),
        ("q7", "You downloaded a game's installer, but never opened it. Is the game installed? (yes or no)", "no", "0c: downloading and installing are two different things."),
        ("q8", "You need a free PDF reader. Where do you get it?\n  a) from the first ad in the search results   b) from a pop-up that offers it   c) from the maker's own website   d) from a stranger's USB stick", "c", "0c: the safest source is the maker."),
        ("q9", "Calculator is opened three times. How many PROGRAMS and how many PROCESSES is that?\n  a) 3 programs, 1 process   b) 1 program, 3 processes   c) 3 programs, 3 processes   d) 1 program, 1 process", "b", "0d: a program is the file; each running copy is a process."),
        ("q10", "Two processes have the same name. What tells them apart?", "pid | the pid | process id | their pid", "0d: every process gets its own number."),
        ("q11", "Which name looks most like a fake Windows process?\n  a) explorer.exe   b) svchost.exe   c) scvhost.exe   d) notepad.exe", "c", "0d: compare letter by letter."),
        ("q12", "A photo that you received wants to \"make changes to your device\". What do you click? (yes or no)", "no", "0e: did you start something that changes the whole PC?"),
        ("q13", "Who can do more damage when malware runs: a standard account or an administrator? (standard / administrator)", "administrator", "0e: malware gets the rights of the person who's logged in."),
        ("q14", "The intern only needs the calendar, so the intern only gets the calendar. What's that idea called?", "least privilege | principle of least privilege | the principle of least privilege", "0e: only the access that's needed, and no more."),
        ("q15", "Which line of a long Python error do you read first?\n  a) the first   b) the middle one   c) the last   d) none, you restart", "c", "0f: the last line says what went wrong."),
        ("q16", f"\"No such file or directory: 'list.txt'\": which kind of problem? {KIND}", "folder", "0f: the file isn't where the program looks."),
        ("q17", f"\"'git' is not recognized as the name of a cmdlet\": which kind of problem? {KIND}", "setup", "0f: a tool that isn't there."),
    ]),
    f"{A0}/quiz_b.txt": ("0g", [
        ("q1", "Which one IS an operating system?\n  a) PowerPoint   b) iOS   c) Google   d) a USB stick", "b", "0a: the operating system runs the whole computer; the others run on top of it."),
        ("q2", "You double-click song.mp3 and music starts. What made the sound?\n  a) the file, by itself   b) the folder   c) the music program that opened the file   d) the website it came from", "c", "0a: files don't run by themselves; a program opens them."),
        ("q3", "Why can't a game just read everything on your disk?\n  a) disks are too slow   b) it can: nothing stops it   c) games can't read   d) it has to ask the operating system, which can say no", "d", "0a: programs have to ask."),
        ("q4", "What is the real extension of holiday.jpg.zip?", ".zip | zip", "0b: only what comes after the LAST dot counts."),
        ("q5", "The real name is   salary.xlsx.exe   What does File Explorer show when extensions are hidden?\n  a) salary   b) salary.exe   c) salary.xlsx.exe   d) salary.xlsx", "d", "0b: hiding removes only the last extension."),
        ("q6", "You read your mail on a website. Where are the mails? (local / remote)", "remote", "0c: whose disk are they on?"),
        ("q7", "What is the riskier moment?\n  a) a strange file lands in Downloads   b) you open that file   c) you delete that file", "b", "0c: a file does nothing until something opens or runs it."),
        ("q8", "What's the best sign that a download is safe?\n  a) the button is big and green   b) it's free   c) you went to the maker's website yourself   d) the mail said it's urgent", "c", "0c: the safest source is the maker."),
        ("q9", "You close one of two Notepad windows. What happens?\n  a) one process ends, the other one keeps running   b) Notepad is uninstalled   c) both windows close   d) the file notepad.exe is deleted", "a", "0d: each window here is a process of its own."),
        ("q10", "In which Windows program do you see everything that's running?", "task manager | taskmanager | the task manager", "0d: Ctrl+Shift+Esc opens it."),
        ("q11", "Which name looks most like a fake Windows process?\n  a) explorer.exe   b) expIorer.exe with a capital i   c) svchost.exe   d) chrome.exe", "b", "0d: compare letter by letter."),
        ("q12", "You start an installer from the maker's website, and Windows asks if it may make changes. Is that prompt expected? (yes or no)", "yes", "0e: did you start something that changes the whole PC?"),
        ("q13", "Which account do you use for everyday work? (standard / administrator)", "standard", "0e: malware gets the rights of the person who's logged in."),
        ("q14", "What's the all-powerful account on Linux called?", "root", "0e: see \"New words\"."),
        ("q15", "Where does a Python error say WHERE the problem is?\n  a) only in the first word   b) just above the last line   c) nowhere   d) in another file", "b", "0f: the file and the line number stand just above the last line."),
        ("q16", f"\"Access is denied\": which kind of problem? {KIND}", "permission", "0f: you're not allowed to touch it."),
        ("q17", f"\"SyntaxError: '(' was never closed\": which kind of problem? {KIND}", "typo", "0f: the computer can't understand what's written."),
    ]),
    f"{A0}/case_a.txt": ("0g", [
        ("c1", "In Kim's Downloads folder, one file is a program that pretends to be a document. Write its full name.", "tracking-label.pdf.exe", "0b: look at what comes after the last dot."),
        ("c2", "Kim's PC hides extensions. Which name did Kim see?", "tracking-label.pdf", "0b: hiding removes only the last extension."),
        ("c3", "Before Kim clicked Download, was that file local or remote? (local / remote)", "remote", "0c: whose disk was it on?"),
        ("c4", "One process has a fake name. Which one?", "expl0rer.exe | expl0rer", "0d: compare letter by letter with the real ones in the list."),
        ("c5", "What is the PID of that fake process?", "8816", "0d: the PID is the second column."),
        ("c6", "Which process uses the most memory? Write its PID.", "5120", "0d: compare whole numbers in the last column."),
        ("c7", "Kim only wanted to look at a PDF. What's the right answer to the question on the screen? (yes or no)", "no", "0e: opening a document never needs administrator rights."),
        ("c8", "Kim did click No. Kim has a standard account. What can the fake process still do?\n  a) nothing at all   b) change Kim's own files   c) install programs for everybody   d) read every user's files", "b", "0e: a program gets the rights of the account it runs in."),
        ("c9", f"Which kind of problem is the message at the end? {KIND}", "permission", "0f: look at the last line."),
    ]),
    f"{A0}/case_b.txt": ("0g", [
        ("c1", "In Sam's Downloads folder, one file is a program that pretends to be a picture. Write its full name.", "team-photo.jpg.exe", "0b: look at what comes after the last dot."),
        ("c2", "Sam's PC hides extensions. Which name did Sam see?", "team-photo.jpg", "0b: hiding removes only the last extension."),
        ("c3", "The file is in Sam's Downloads folder now. Is that copy local or remote? (local / remote)", "local", "0c: whose disk is it on?"),
        ("c4", "One process has a fake name. Which one?", "svchots.exe | svchots", "0d: compare letter by letter with the real ones in the list."),
        ("c5", "What is the PID of that fake process?", "7304", "0d: the PID is the second column."),
        ("c6", "Which process uses the most memory? Write its PID.", "6688", "0d: compare whole numbers in the last column."),
        ("c7", "Sam only wanted to look at a picture. What's the right answer to the question on the screen? (yes or no)", "no", "0e: opening a picture never needs administrator rights."),
        ("c8", "Sam uses an administrator account, and clicked Yes. What can the fake process do now?\n  a) only read the picture   b) only change Sam's files   c) nothing, because pictures are safe   d) change the whole computer", "d", "0e: a program gets the rights that you give it."),
        ("c9", f"Which kind of problem is the message at the end? {KIND}", "folder", "0f: look at the last line."),
    ]),
    f"{A1}/quiz_a.txt": ("1h", [
        ("q1", "In   py backup.py photos --fast   which word is the command?", "py", "1a: the first word."),
        ("q2", "How many arguments does that command have?", "3 | three", "1a: everything after the command, split at the spaces."),
        ("q3", "You ran a command and there's no new prompt. What does that mean?\n  a) the PC is broken   b) the program is still running   c) you have to log in   d) the command worked", "b", "1a: the shell shows the prompt when the program is finished."),
        ("q4", "You're lost. Which command shows the folder you're in?", "pwd | get-location | gl", "1b: print working directory."),
        ("q5", "You're in   C:\\work\\photos\\2026   and type   cd ..   Where are you now? (the full path)", "c:\\work\\photos | c:\\work\\photos\\", "1b: one level up."),
        ("q6", "Is   ..\\music\\list.txt   an absolute or a relative path? (absolute / relative)", "relative", "1c: does it start at the drive?"),
        ("q7", "You're in   C:\\work\\photos   Which file is   ..\\bills\\may.pdf ? (the full path)", "c:\\work\\bills\\may.pdf", "1c: first one up, then down into bills."),
        ("q8", "You're in   C:\\work\\photos\\2026   What's the relative path to   C:\\work\\todo.txt ?", "..\\..\\todo.txt", "1c: count how many levels you have to go up."),
        ("q9", "After   mv plan.txt old   (old is a folder), where is plan.txt?\n  a) in both places   b) only in old   c) only where it was   d) deleted", "b", "1d: mv takes it away from where it was."),
        ("q10", "Which command renames   a.txt   to   b.txt ?\n  a) cp a.txt b.txt   b) mkdir b.txt   c) mv a.txt b.txt   d) rename-it a.txt", "c", "1d: a new name is a kind of move."),
        ("q11", "A program opens   data.csv   by its plain name. In which folder does it look?\n  a) the folder of the program   b) the Downloads folder   c) every folder   d) the current folder of the terminal", "d", "1e: the current folder matters."),
        ("q12", "You type   pyy   and get \"is not recognized\". What's the most likely cause?\n  a) a typo   b) no internet   c) the file is missing   d) you need administrator rights", "a", "1f: the most common cause comes first."),
        ("q13", "Type exactly what runs the program   start.cmd   from the current folder in PowerShell.", ".\\start.cmd", "1f: PowerShell doesn't look in the current folder unless you say so."),
        ("q14", "Which shell shows   milo@laptop MINGW64 ~ $ ?", "git bash | gitbash", "1g: MINGW64 is the clue."),
        ("q15", "In Git Bash, how do you write   C:\\work ?", "/c/work | /c/work/", "1g: see the second table."),
        ("q16", "Which file is a program?\n  a) list.txt.pdf   b) list.exe.txt   c) list.txt   d) list.txt.exe", "d", "0b: the last extension counts."),
        ("q17", f"\"Permission denied: 'C:\\Windows\\test.txt'\": which kind of problem? {KIND}", "permission", "0f: you're not allowed to touch it."),
    ]),
    f"{A1}/quiz_b.txt": ("1h", [
        ("q1", "In   code notes.txt   which word is the argument?", "notes.txt", "1a: the command comes first."),
        ("q2", "Which key brings back your last command, so you can fix a typo in it?", "up | up arrow | arrow up | the up arrow | uparrow | ↑", "1a: the four keys."),
        ("q3", "Your terminal shows   >>   and waits. What do you do?\n  a) wait longer   b) press Ctrl+C and type it again   c) restart the PC   d) press Tab", "b", "1a: you opened a quote and didn't close it."),
        ("q4", "Which command shows the text inside   notes.txt ?", "cat notes.txt | type notes.txt | get-content notes.txt | cat | cat .\\notes.txt | gc notes.txt", "1b: the table of commands."),
        ("q5", "You're in   C:\\work   and type   cd photos   Where are you now? (the full path)", "c:\\work\\photos | c:\\work\\photos\\", "1b: one level down."),
        ("q6", "Is   C:\\work\\music\\list.txt   an absolute or a relative path? (absolute / relative)", "absolute", "1c: does it start at the drive?"),
        ("q7", "You're in   C:\\work\\bills   Which file is   ..\\photos\\cat.jpg ? (the full path)", "c:\\work\\photos\\cat.jpg", "1c: first one up, then down into photos."),
        ("q8", "You're in   C:\\work\\bills\\2026\\may   What's the relative path to   C:\\work\\bills\\total.txt ?", "..\\..\\total.txt", "1c: count how many levels you have to go up."),
        ("q9", "After   cp plan.txt old   (old is a folder), where is plan.txt?\n  a) only in old   b) only where it was   c) deleted   d) in both places", "d", "1d: cp leaves the original."),
        ("q10", "You deleted a file with   rm   by mistake. Is it in the Recycle Bin? (yes or no)", "no", "1d: be careful with rm."),
        ("q11", "A program works in one folder, and says \"No such file\" in another. What's the first thing to check?\n  a) the virus scanner   b) the current folder   c) the internet   d) the screen", "b", "1e: the current folder matters."),
        ("q12", "You just installed a tool, but its command is \"not recognized\". What do you try first?\n  a) open a new terminal   b) reinstall Windows   c) copy it to the desktop   d) wait a day", "a", "1f: a terminal reads PATH when it starts."),
        ("q13", "What do you call the list of folders where the shell looks for programs?", "path | the path | $env:path", "1f: see \"New words\"."),
        ("q14", "Which shell shows   C:\\work>   without PS in front?", "cmd | command prompt | cmd.exe | the command prompt", "1g: PowerShell always starts with PS."),
        ("q15", "In WSL, how do you write   C:\\work ?", "/mnt/c/work | /mnt/c/work/", "1g: see the second table."),
        ("q16", "Notepad is open in three windows. How many processes can that be?\n  a) none   b) three   c) it depends on the file   d) always one", "b", "0d: each running copy is a process."),
        ("q17", f"\"No module named 'pandas'\": which kind of problem? {KIND}", "setup", "0f: something isn't installed."),
    ]),
    f"{A1}/case_a.txt": ("1h", [
        ("c1", "How many FOLDERS are directly inside office-a?", "4 | four", "1b: cd into office-a and run ls."),
        ("c2", "One note names the color for the safe. What's the relative path to that note, starting from office-a?", "archive\\2025\\note.txt | .\\archive\\2025\\note.txt", "1c: list the folders you went through after office-a, and end with the file."),
        ("c3", "Which color does it name?", "blue", "1b: cat shows what's in a file."),
        ("c4", "You're in the folder vault. What's the relative path to open_safe.py?", "..\\tools\\open_safe.py", "1c: start in vault. How do you get out of it, and where to then?"),
        ("c5", f"Run the program while you're in the folder tools. It fails. Which kind of problem is that? {KIND}", "folder", "1e: which folder does it look in?"),
        ("c6", "Now run it from the folder vault, with the right color. What's the code word?", "harvest", "1e: the program's path comes after py, and then the arguments."),
        ("c7", "You're in office-a. Type the command that COPIES the menu from kitchen into vault. (Only write it down; you don't have to run it.)",
         "cp kitchen\\menu.txt vault | cp kitchen\\menu.txt vault\\ | cp kitchen\\menu.txt vault\\menu.txt | cp .\\kitchen\\menu.txt .\\vault | cp .\\kitchen\\menu.txt .\\vault\\ | copy kitchen\\menu.txt vault | copy kitchen\\menu.txt vault\\ | copy-item kitchen\\menu.txt vault",
         "1d: cp, then from where, then to where."),
    ]),
    f"{A1}/case_b.txt": ("1h", [
        ("c1", "How many FOLDERS are directly inside office-b?", "5 | five", "1b: cd into office-b and run ls."),
        ("c2", "One note names the color for the box. What's the relative path to that note, starting from office-b?", "post\\sent\\note.txt | .\\post\\sent\\note.txt", "1c: list the folders you went through after office-b, and end with the file."),
        ("c3", "Which color does it name?", "silver", "1b: cat shows what's in a file."),
        ("c4", "You're in the folder cellar. What's the relative path to open_box.py?", "..\\scripts\\open_box.py", "1c: start in cellar. How do you get out of it, and where to then?"),
        ("c5", f"Run the program while you're in the folder scripts. It fails. Which kind of problem is that? {KIND}", "folder", "1e: which folder does it look in?"),
        ("c6", "Now run it from the folder cellar, with the right color. What's the code word?", "pebble", "1e: the program's path comes after py, and then the arguments."),
        ("c7", "You're in office-b. Type the command that MOVES the list from garden into cellar. (Only write it down; you don't have to run it.)",
         "mv garden\\list.txt cellar | mv garden\\list.txt cellar\\ | mv garden\\list.txt cellar\\list.txt | mv .\\garden\\list.txt .\\cellar | mv .\\garden\\list.txt .\\cellar\\ | move garden\\list.txt cellar | move garden\\list.txt cellar\\ | move-item garden\\list.txt cellar",
         "1d: mv, then from where, then to where."),
    ]),
}
PC = """\
A practice PC. {name}, a colleague, calls you: "{quote}"
Nothing here is real, and nothing in this folder can run.

=== 1. {name}'s Downloads folder, with extensions turned on ===
{files}

=== 2. The process list ===
Image Name                     PID Session Name        Session#    Mem Usage
========================= ======== ================ =========== ============
{processes}

=== 3. On the screen ===
Do you want to allow this app to make changes to your device?
    {shown}
    Publisher: Unknown
              [ Yes ]      [ No ]

=== 4. A message that {name} saw later ===
{error}
"""


def process(name: str, pid: int, memory: int, desk: bool = True) -> str:
    where, session = ("Console", 1) if desk else ("Services", 0)
    return f"{name:<25} {pid:>8} {where:<16} {session:>11} {memory:>10,} K"


PC_A = PC.format(
    name="Kim", quote="I downloaded a label for my parcel, and now my PC is slow.", shown="tracking-label.pdf",
    files="  train-times.pdf            88 KB\n  recipe.docx                31 KB\n  tracking-label.pdf.exe    412 KB\n  beach.jpg               2,104 KB\n  budget.2026.xlsx           54 KB",
    processes="\n".join([process("System", 4, 1310, False), process("svchost.exe", 884, 21480, False), process("svchost.exe", 1204, 17092, False), process("explorer.exe", 3988, 96740),
                         process("chrome.exe", 5120, 388204), process("chrome.exe", 5344, 97660), process("WINWORD.EXE", 6072, 143908), process("expl0rer.exe", 8816, 98120)]),
    error='Traceback (most recent call last):\n  File "C:\\Tools\\cleanup.py", line 9, in <module>\n    log = open("C:\\\\Windows\\\\cleanup.log", "w")\nPermissionError: [Errno 13] Permission denied: \'C:\\\\Windows\\\\cleanup.log\'')
PC_B = PC.format(
    name="Sam", quote="Somebody sent me a photo of our team, but it doesn't open.", shown="team-photo.jpg",
    files="  menu.pdf                  120 KB\n  team-photo.jpg.exe        655 KB\n  notes.v2.txt                3 KB\n  invoice-0412.pdf           77 KB\n  garden.jpg              1,890 KB",
    processes="\n".join([process("System", 4, 1288, False), process("svchost.exe", 936, 25016, False), process("svchost.exe", 1188, 9204, False), process("explorer.exe", 4204, 102388),
                         process("Teams.exe", 6688, 402116), process("msedge.exe", 6912, 96004), process("svchots.exe", 7304, 98840), process("notepad.exe", 7720, 13644)]),
    error="Traceback (most recent call last):\n  File \"C:\\Tools\\sort_photos.py\", line 4, in <module>\n    names = open(\"photos.txt\").read()\nFileNotFoundError: [Errno 2] No such file or directory: 'photos.txt'")
OPEN_PY = '''\
"""1h: opens the {thing}, if you run it from the right folder and give it the right color. You don't need to understand the code yet."""
import codecs
import sys
from pathlib import Path

box = Path("{thing}.txt")
if not box.exists():
    sys.exit("I can't find {thing}.txt in the current folder. Which folder is the terminal in? (Try: pwd)")
if len(sys.argv) != 3 or sys.argv[1] != "--color":
    sys.exit("I need two arguments: --color and the color.")
words = dict(line.split(": ") for line in box.read_text(encoding="utf-8").splitlines())
color = sys.argv[2].lower()
if color not in words:
    sys.exit(f"{{color}} isn't a color that I know.")
print("The code word is:", codecs.decode(words[color], "rot13"))
'''


def locked(words: dict[str, str]) -> str:
    return "".join(f"{color}: {codecs.encode(word, 'rot13')}\n" for color, word in words.items())


SHARED |= {
    f"{A0}/pc-a.txt": PC_A,
    f"{A0}/pc-b.txt": PC_B,
    f"{A1}/office-a/read-me-first.txt": "The code word is in the safe. A program opens the safe, but it wants a color.\nSomebody wrote the color down in the archive.\n",
    f"{A1}/office-a/archive/2024/note.txt": "An old year. The color was green then, but it was changed in 2025.\n",
    f"{A1}/office-a/archive/2025/note.txt": "The color is blue now. The program is in the folder tools, and the safe is in the folder vault.\nRun it like this:  py <path to open_safe.py> --color <color>\n",
    f"{A1}/office-a/kitchen/menu.txt": "Monday: soup. Tuesday: soup. Wednesday: guess.\n",
    f"{A1}/office-a/tools/open_safe.py": OPEN_PY.format(thing="safe"),
    f"{A1}/office-a/vault/safe.txt": locked({"red": "basket", "green": "window", "blue": "harvest"}),
    f"{A1}/office-b/read-me-first.txt": "The code word is in the box. A program opens the box, but it wants a color.\nSomebody wrote the color in a note, somewhere in the post.\n",
    f"{A1}/office-b/post/received/note.txt": "Please don't use gold any more. I'll send you the new color.\n",
    f"{A1}/office-b/post/sent/note.txt": "The new color is silver. The program is in the folder scripts, and the box is in the folder cellar.\nRun it like this:  py <path to open_box.py> --color <color>\n",
    f"{A1}/office-b/garden/list.txt": "Tomatoes, beans, one very old bicycle.\n",
    f"{A1}/office-b/attic/dust.txt": "Only dust here.\n",
    f"{A1}/office-b/scripts/open_box.py": OPEN_PY.format(thing="box"),
    f"{A1}/office-b/cellar/box.txt": locked({"gold": "ladder", "silver": "pebble", "copper": "candle"}),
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
           f"# Check your answers from the main course folder:  py check.py {item}",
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


# 1d's own answers.txt is mostly about its folders, so its ideas get a quiz of their own.
QUIZ_1D = [
    ("q1", "You're in   C:\\work   and type   cp plan.txt backup\\   (backup is a folder). What's the full path of the copy?", "c:\\work\\backup\\plan.txt", "The idea: when the \"to\" is a folder, the file keeps its name."),
    ("q2", "Type the command that renames   draft.txt   to   final.txt   (both in the current folder).",
     "mv draft.txt final.txt | mv .\\draft.txt .\\final.txt | mv .\\draft.txt final.txt | move draft.txt final.txt | move-item draft.txt final.txt | ren draft.txt final.txt | rename-item draft.txt final.txt",
     "The idea: one of the commands in the table does more than its name says."),
    ("q3", "You type   echo blue > color.txt   and then   echo red > color.txt   . What's in color.txt now?\n  a) blue   b) red   c) both", "b", "The idea: > writes a NEW file. The last row of \"Common mistakes\" says the same."),
    ("q4", "You typed   rm letter.txt   by mistake, on your own PC. Where do you get the file back from?\n  a) from the Recycle Bin   b) with the command mv   c) only from a copy, if you have one", "c", "Look at the warning below the Demo."),
]


def main() -> None:
    write(COURSE, f"{C1}/1d_build/quiz.txt", answers_file("1d", QUIZ_1D, reference=False))
    write(SOL, f"{C1}/1d_build/quiz.txt", answers_file("1d", QUIZ_1D, reference=True))
    for folder, (item, questions) in LESSONS.items():
        write(COURSE, f"{folder}/answers.txt", answers_file(item, questions, reference=False))
        write(SOL, f"{folder}/answers.txt", answers_file(item, questions, reference=True))
    for rel, (item, questions) in ASSESSMENTS.items():
        assert all(hint[2] == ":" for *_, hint in questions), f"{rel}: every hint starts with a lesson id"
        write(COURSE, rel, answers_file(item, questions, reference=False))
        write(SOL, rel, answers_file(item, questions, reference=True))
    for rel, text in SHARED.items():
        write(COURSE, rel, text)
        write(SOL, rel, text)
    for rel, text in COURSE_ONLY.items():
        write(COURSE, rel, text)
    for rel, text in SOLUTIONS_ONLY.items():
        write(SOL, rel, text)
    print(f"wrote {len(LESSONS) + len(ASSESSMENTS)} answer files and {len(SHARED)} practice files into {COURSE} and {SOL}")


if __name__ == "__main__":
    main()
