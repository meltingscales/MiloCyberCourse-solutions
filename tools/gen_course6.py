"""Generate course6-git's question files into BOTH repos (deterministic).

    python tools/gen_course6.py ../MiloCyberCourse

Same format as gen_course01.py. The practice repositories aren't stored anywhere: the course's own git_lab.py builds them, with fixed names and
dates, so their commit ids are the same on every computer. This program builds them in a temporary folder and reads ids and counts from there.
The codes that the labs give come from git_lab.py too. whoami.txt and my_key.pub (6i, 6k) are written by hand: they hold the owner's own name and key.
Re-running it overwrites the question files, so run it only on upstream, never on a learner's fork.
"""
import contextlib
import importlib.util
import io
import sys
import tempfile
from pathlib import Path

from gen_course01 import SOL, answers_file, write

COURSE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else SOL.parent / "MiloCyberCourse"
C = "courses/course6-git"
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("git_lab", COURSE / C / "git_lab.py")
lab = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lab)


def ids(name: str, inside: str) -> dict[str, str]:
    """{commit message: short id} of a practice repository, oldest first."""
    log = lab.git(lab.PRACTICE / name / inside, "log", "--all", "--reverse", "--date-order", "--abbrev=7", "--format=%h %s")
    return {line[8:]: line[:7] for line in log.splitlines()}


with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as temp:
    lab.PRACTICE = Path(temp)
    with contextlib.redirect_stdout(io.StringIO()):
        for name in ("6a", "6d", "6l", "6m-a", "6m-b"):
            lab.start(name)
    A, D, L, MA, MB = ids("6a", "handbook"), ids("6d", "settings"), ids("6l", "webshop"), ids("6m-a", "stock"), ids("6m-b", "events")


def done(name: str) -> tuple:
    return ("code", "The code that you get when the practice folder is right.", lab.code(name), "Run the check in the practice folder. The first line without an x says what's missing.")


def commit_id(key: str, question: str, short: str, hint: str) -> tuple:
    return (key, question + " (the first 7 characters)", short, hint)


FILES = {
    "6a_history/answers.txt": ("6a", [
        ("q1", "How many commits does the handbook have?", str(len(A)), "Count the lines in the History tab."),
        ("q2", "Who made the very first commit?", "ruth", "The oldest one is at the bottom."),
        ("q3", "What did a lock cost before Mia raised the price? (only the number)", "25", "Click that commit. The red line with - is how it was."),
        ("q4", "Who changed the opening hours, and closes earlier now?", "lena", "Look for a message about Saturday, or click until you see hours.txt."),
        ("q5", "On which day in August did Mia add the lights? (only the number of the day)", "24", "The date is next to the name."),
        commit_id("q6", "What's the id of the commit \"Check for stolen bikes first\"?", A["Check for stolen bikes first"], "GitHub Desktop shows the id of the commit that you clicked, next to the name of the person."),
        ("q7", "Which question can a folder with   plan.docx, plan_v2.docx, plan_v2_final.docx   NOT answer?\n  a) which files there are   b) who changed which line, and why   c) how big each file is", "b", "The idea, part 1: what do you miss?"),
        ("q8", "What is a commit?\n  a) a backup of the whole PC   b) a copy of the last file you opened   c) a saved step in the history, with who, when and why   d) a comment in a program", "c", "The idea, part 2: what does one step hold?"),
        ("q9", "Where is the whole history of a repository kept?\n  a) only on GitHub   b) in the hidden folder .git, inside the project's folder   c) in Windows   d) in the Recycle Bin", "b", "The idea, part 3: a folder that you normally don't see."),
    ]),
    "6b_commits/answers.txt": ("6b", [
        done("6b"),
        ("q1", "You changed five files, and three of them belong together. How many of the files go in the next commit?\n  a) one   b) three   c) five, always", "b", "The idea, part 3: one commit is one change that you can explain."),
        ("q2", "Which message helps you most, a year from now?\n  a) changes   b) Update prices.txt   c) asdf   d) Raise the lock price, the supplier did too", "d", "The idea, part 3: the message says why."),
        ("q3", "You saved a file in your editor, but you didn't commit it. Can Git bring this version back tomorrow, after you changed it again? (yes or no)", "no", "The idea, part 1: saving and committing are two different things."),
        ("q4", "What does the checkbox next to a file in GitHub Desktop decide?\n  a) whether the file is deleted   b) whether it goes in the next commit   c) whether it's saved on the disk   d) who can read it", "b", "The idea, part 2: the middle place."),
        ("q5", "You committed, but you didn't push. Who can see that commit?\n  a) everybody   b) everybody with a GitHub account   c) only somebody on this PC", "c", "The idea, part 4: a commit stays where you made it."),
        ("q6", "What's the danger of Discard changes?\n  a) it deletes the whole history   b) your work since the last commit is gone   c) it publishes the file", "b", "The idea, part 4: what does Git know about work that was never committed?"),
    ]),
    "6c_command_line/answers.txt": ("6c", [
        done("6c"),
        ("q1", "Which command shows what changed, what's staged, and which branch you're on?", "git status", "The idea, part 1: the one that you can always type."),
        ("q2", "Which command puts   plan.txt   in the staging area?", "git add plan.txt | git stage plan.txt | git add ./plan.txt", "The idea, part 1: the second command."),
        ("q3", "And which command makes a commit with the message   Add the plan ?", "git commit -m \"Add the plan\" | git commit -m 'Add the plan'", "The idea, part 1: -m stands for message, and the message goes between quotes."),
        ("q4", "Which command shows the history with one line per commit?", "git log --oneline", "The idea, part 2: the short form of the log."),
        ("q5", "git status says   Untracked files: budget.txt   What does that mean?\n  a) the file is damaged   b) Git sees it, but it has never been in a commit   c) the file is hidden   d) somebody deleted it", "b", "The idea, part 2: Git doesn't follow it yet."),
        ("q6", "The history fills the window, and the prompt doesn't come back. Which key gets you out?", "q | the q key | q key", "The idea, part 2: q for quit."),
        ("q7", "Git says   fatal: not a git repository   Which kind of problem is that? (setup / folder / typo / permission)", "folder", "Common mistakes: where is your terminal?"),
        ("q8", "Your commits on GitHub are public. Which email address is best for them?\n  a) your private one   b) your work one   c) the noreply address that GitHub gives you   d) somebody else's", "c", "The idea, part 3: what ends up in every commit?"),
    ]),
    "6d_diff/answers.txt": ("6d", [
        ("q1", "Before you commit: which setting did Omar stage? (its name, as in the file)", "discount", "git diff --staged"),
        ("q2", "And which setting is changed, but not staged?", "pay_to", "git diff, without anything after it."),
        ("q3", "What should the number of the bank account be? Write the old one.", "nl-0417", "The line with - is how it was."),
        done("6d"),
        ("q4", "In a diff, what does a line with + at the front mean?\n  a) an important line   b) the line is new in this version   c) the line is right   d) two lines were added up", "b", "The idea, part 1: minus was, plus is."),
        ("q5", "You changed one word in a line. What does the diff show?\n  a) only the word   b) one line with +   c) the old line with -, and the new line with +   d) nothing", "c", "The idea, part 1: a diff works with whole lines."),
        ("q6", "You ran   git add   on everything. What does   git diff   show now?\n  a) all your changes   b) nothing   c) the last commit   d) an error", "b", "The idea, part 2: which two places does it compare?"),
        ("q7", f"Run   git show {D['Open the webshop']}   Which setting did that commit change?", "open_online", "The lines with - and + are what changed in that commit."),
        ("q8", "Why do you read git diff --staged before every commit?\n  a) Git asks for it   b) it's the last look before a mistake or a secret is in the history   c) it makes the commit smaller", "b", "The idea, part 3: the last look."),
    ]),
    "6e_undo/answers.txt": ("6e", [
        done("6e"),
        ("q1", "You typed nonsense in   plan.txt   and didn't stage it. Which command brings the last committed version back?", "git restore plan.txt | git checkout -- plan.txt | git checkout plan.txt | git restore ./plan.txt", "The idea, part 1: the first row of the table."),
        ("q2", "You staged   secret.txt   by accident. Which command takes it out of the staging area, and leaves the file alone?", "git restore --staged secret.txt | git reset secret.txt | git reset head secret.txt | git rm --cached secret.txt | git restore --staged ./secret.txt", "The idea, part 1: the second row of the table."),
        ("q3", "What does   git revert   do?\n  a) it deletes a commit from the history   b) it makes a new commit that does the opposite of an old one   c) it deletes the repository   d) it goes back one day", "b", "The idea, part 2: the history gets longer, not shorter."),
        ("q4", "Which of these can you NOT get back with Git?\n  a) a file from a commit of last month   b) a commit that was reverted   c) changes that you never committed, after git restore", "c", "The idea, part 3: what did Git never see?"),
        ("q5", "The commit that you want to undo is already on GitHub, and others have it. What do you use?\n  a) git revert   b) git reset --hard   c) delete the folder .git", "a", "The idea, part 2: don't change a history that others already have."),
        ("q6", "Why is it good for security that a revert leaves the old commit visible?\n  a) it's faster   b) you can still see what happened, who did it, and when   c) it hides the mistake", "b", "Think of 3k: what do you need after an incident?"),
    ]),
    "6f_branches/answers.txt": ("6f", [
        done("6f"),
        ("q1", "Which command makes a branch called   test   and switches to it at once?", "git switch -c test | git checkout -b test | git switch --create test", "The idea, part 2: -c stands for create."),
        ("q2", "You're on the branch   test   and commit a change to home.txt. What's in home.txt after   git switch main ?\n  a) the change   b) the version of main, without the change   c) nothing   d) both versions", "b", "The idea, part 2: your folder shows one branch at a time."),
        ("q3", "What is HEAD?\n  a) the first commit   b) where you are now: the commit that your folder shows   c) the server   d) the newest branch", "b", "The idea, part 1: \"you are here\" on a map."),
        ("q4", "You want the work of the branch   test   on main. On which branch are you when you type   git merge test ?", "main | on main", "The idea, part 3: you bring the other branch to where you are."),
        ("q5", "What's special about a merge commit?\n  a) it has two parents   b) it's always wrong   c) it has no message   d) it can't be undone", "a", "The idea, part 3: two lines come together in it."),
        ("q6", "Why do teams work on branches, and not all on main?\n  a) main is slower   b) a branch is a secret   c) half-finished work can't break what everybody uses", "c", "The idea, part 1: a place to try things."),
    ]),
    "6g_conflicts/answers.txt": ("6g", [
        ("q1", "During the merge: between which two lines of signs is YOUR side (main)?\n  a) <<<<<<< and =======   b) ======= and >>>>>>>", "a", "The idea, part 2: HEAD is where you are."),
        ("q2", "Which of the two sides is completely right here?\n  a) main   b) winter   c) neither: each of them has one right line and one old line", "c", "Compare each side with what Ruth wrote."),
        done("6g"),
        ("q3", "When does Git report a conflict?\n  a) when two branches exist   b) when two branches change the same place in a file in different ways   c) when a file is too big   d) when two people work on the same day", "b", "The idea, part 1: when can't Git choose by itself?"),
        ("q4", "You're in the middle of a merge and lost. Which command puts everything back as it was before?", "git merge --abort", "The idea, part 3: the emergency exit."),
        ("q5", "You fixed the file and saved it. What comes next?\n  a) git merge again   b) git add the file, and git commit   c) delete the other branch   d) nothing", "b", "The idea, part 3: tell Git that it's solved."),
        ("q6", "A colleague always clicks \"Accept Current Change\", without reading. What goes wrong?\n  a) nothing   b) Git stops working   c) the work of the other person silently disappears", "c", "The idea, part 2: what happens to the other half?"),
    ]),
    "6h_remotes/answers.txt": ("6h", [
        done("6h"),
        ("q1", "Which command downloads a repository, with its whole history, for the first time?", "git clone", "The idea, part 1: a copy to work in."),
        ("q2", "What's the usual name of the place that you cloned from?", "origin", "The idea, part 1: git remote -v shows it."),
        ("q3", "Which command only looks what's new on the server, and changes nothing in your files?\n  a) git pull   b) git push   c) git fetch   d) git merge", "c", "The idea, part 2: pull does two things. Which one is only the first?"),
        ("q4", "Your push was rejected: \"fetch first\". Why?\n  a) your password is wrong   b) the server has commits that you don't have yet   c) the server is full   d) your commit is empty", "b", "The idea, part 3: Git doesn't throw away somebody else's work."),
        ("q5", "What do you do about it?\n  a) git push --force   b) git pull, and then git push   c) delete your clone   d) wait until tomorrow", "b", "The idea, part 3: first bring the other work in."),
        ("q6", "The server burns down. Three people have a clone. What's lost?\n  a) everything   b) all but the last commit   c) at most what somebody pushed and nobody fetched yet", "c", "The idea, part 1: what's in every clone?"),
    ]),
    "6i_github/answers.txt": ("6i", [
        done("6i"),
        ("q1", "What is a fork?\n  a) your own copy of somebody else's repository, on GitHub   b) a branch with a mistake   c) a copy on a USB stick   d) a paid account", "a", "The idea, part 1: whose copy, and where?"),
        ("q2", "In your copy of this course, which name does the ORIGINAL course usually get as a remote? (origin / upstream)", "upstream", "The idea, part 1: the river flows down to you."),
        ("q3", "Which command shows what's new in the original, after git fetch upstream, and before you merge?", "git log --oneline main..upstream/main | git log main..upstream/main | git log --oneline main..upstream/main --", "The idea, part 2: a log of what's between two points."),
        ("q4", "What is a pull request?\n  a) a command that downloads files   b) a question to the owner: \"here is my change, will you take it?\"   c) a complaint   d) a backup", "b", "The idea, part 3: you ask, and somebody else decides."),
        ("q5", "Why does a company let a second person read every pull request?\n  a) to make work slower   b) a second pair of eyes finds mistakes, and one stolen account can't change the program alone   c) GitHub demands it", "b", "The idea, part 3. This is 3d again: layers."),
        ("q6", "What runs the grader when you push?\n  a) your own PC   b) your mentor   c) GitHub Actions, on a computer of GitHub", "c", "The idea, part 4: who watches your push?"),
    ]),
    "6j_secrets/answers.txt": ("6j", [
        ("q1", "Sam removed the login in the last commit. What is the password in it?", "tandem-bell-58", "The file is gone, and the history isn't: git log -p -- login.txt"),
        done("6j"),
        ("q2", "A real password was pushed to a public repository a minute ago. What do you do FIRST?\n  a) delete the file and commit   b) change the password   c) make the repository private   d) hope that nobody saw it", "b", "The idea, part 2: what makes the leaked one worthless?"),
        ("q3", "Why isn't a commit that deletes the file enough?\n  a) deleting isn't possible in Git   b) the file comes back by itself   c) every older commit still has it, and so does every clone", "c", "The idea, part 1: what did you just do yourself?"),
        ("q4", "A file is already in the repository. Then you put its name in .gitignore. What happens?\n  a) Git deletes it   b) nothing: Git still follows it   c) it's removed from the history", "b", "The idea, part 3: which files does the list work for?"),
        ("q5", "Which of these belongs in a repository?\n  a) a password   b) a private key   c) a program that asks for the password when it starts   d) a list of customers", "c", "The idea, part 4: the program can be public, and the secret can't."),
        ("q6", "Which line in .gitignore ignores every file that ends in .tmp ?", "*.tmp | **/*.tmp", "The idea, part 3: the star stands for any name."),
    ]),
    "6k_ssh_keys/answers.txt": ("6k", [
        ("q1", "Which command makes a new key pair of the type ed25519?", "ssh-keygen -t ed25519", "The idea, part 2: -t stands for type."),
        ("q2", "What's the name of the file that you must NEVER share?", "id_ed25519 | ~/.ssh/id_ed25519 | .ssh/id_ed25519", "The idea, part 1: the one without anything behind it."),
        ("q3", "And the name of the file that GitHub gets?", "id_ed25519.pub | ~/.ssh/id_ed25519.pub | .ssh/id_ed25519.pub", "The idea, part 1: pub stands for public."),
        ("q4", "Somebody gets a copy of your public key. What do you do?\n  a) nothing: it's public   b) take the key off GitHub at once, and make a new pair   c) change your GitHub password", "a", "The idea, part 1: what can you do with a lock, without the key?"),
        ("q5", "Somebody gets a copy of your PRIVATE key. What do you do?\n  a) nothing: it's public   b) take the key off GitHub at once, and make a new pair   c) change your GitHub password", "b", "The idea, part 1: now they can open everything that has your lock."),
        ("q6", "What is the passphrase for?\n  a) it's your GitHub password   b) it makes the key longer   c) a stolen key file is useless without it", "c", "The idea, part 2: the key file is locked itself."),
        ("q7", "The first time, SSH shows a fingerprint and asks if you want to continue. What do you do?\n  a) type yes without reading   b) compare it with the one on GitHub's own page   c) type no, and stop", "b", "The idea, part 3: who's at the other end?"),
        ("q8", "Which command tests whether GitHub knows your key?", "ssh -T git@github.com | ssh git@github.com", "Try it, step 5."),
        ("q9", "What's the SSH address of the repository   https://github.com/meltingscales/MiloCyberCourse ?", "git@github.com:meltingscales/MiloCyberCourse.git | git@github.com:meltingscales/MiloCyberCourse | ssh://git@github.com/meltingscales/MiloCyberCourse.git", "The idea, part 4: git@github.com, a colon, the owner, a slash, the name."),
    ]),
    "6l_project/answers.txt": ("6l", [
        commit_id("q1", "Which commit changed the bank account?", L["Fix a typo in the size page"], "git log --oneline -- pay.txt gives the commits of one file. Then git show each of them."),
        ("q2", "What was the right account?", "nl-0417", "The line with - in that commit."),
        ("q3", "How many files did that commit touch?", "3 | three", "git show --stat and the id."),
        ("q4", "At what time was it made? (like 14:30)", "02:47", "git show and the id: the line Date."),
        ("q5", "What is wrong with the message of that commit?\n  a) it has a spelling mistake   b) it tells only the harmless part   c) it's too long", "b", "Compare the message with the list of files."),
        ("q6", "The author is \"Sam\". Which detail doesn't fit Sam's other commits?\n  a) the email address   b) the name   c) the language", "a", "git log --author=Sam: compare the lines Author, letter by letter."),
        ("q7", "Does this prove that Sam did it?\n  a) yes, the name is there   b) no: everybody can type any name and address in Git's settings   c) no, because Sam was on holiday", "b", "6c: who decides which name is in a commit?"),
        ("q8", "Which file from that commit tries to steal something from customers?", "help.txt", "What does it ask them to send?"),
        ("q9", "Later, Omar edited the payment page too, and didn't notice the false account. On which date? (day and month, like 9 November)", "18 november | november 18 | 18 nov | 18-11 | 18/11", "The last commit in the log of pay.txt."),
        done("6l"),
        ("q10", "What would have stopped this commit before it was on the website?\n  a) a longer commit message   b) a pull request that a colleague has to read   c) a faster server", "b", "6i, part 3."),
        ("q11", "The page is repaired. What's still open?\n  a) nothing   b) customers who paid to the false account, and how somebody could push at all   c) only the spelling on the size page", "b", "3k: contain and recover. Who was harmed, and how did they get in?"),
    ]),
    "6m_assessment/quiz_a.txt": ("6m", [
        ("q1", "What does a commit hold?\n  a) only the names of files   b) the state of the files, with who, when and why   c) the whole PC   d) only the last line that changed", "b", "6a: one step in the history."),
        ("q2", "Which command downloads a full copy of a repository from a server? (just the command, no address)", "git clone", "6h: for the first time."),
        ("q3", "You want ALL your changes in the current folder in the next commit. Which command stages them?", "git add . | git add -A | git add --all | git add *", "6c: a dot stands for \"this folder\" (1c)."),
        ("q4", "Which command makes a commit with the message   hi ?", "git commit -m \"hi\" | git commit -m 'hi' | git commit -m hi", "6c: -m stands for message."),
        ("q5", "Which command shows changes that you have NOT staged yet? (no arguments)", "git diff", "6d: it compares your folder with the staging area."),
        ("q6", "Which command shows what will be in the next commit, line by line?", "git diff --staged | git diff --cached", "6d: the last look before you commit."),
        ("q7", "Commit   a1b2c3d   was a mistake, and everybody already has it. Which command undoes it?", "git revert a1b2c3d | git revert --no-edit a1b2c3d", "6e: a new commit that does the opposite."),
        ("q8", "Which command makes a branch   feature   and switches to it?", "git switch -c feature | git checkout -b feature | git switch --create feature", "6f: make and switch in one."),
        ("q9", "You're on main and type   git merge sale   Which branch changes?", "main", "6f: you bring the other branch to where you are."),
        ("q10", "In a conflict, what's between   =======   and   >>>>>>> ?\n  a) your side   b) the side of the branch that you're merging   c) the right answer   d) an old backup", "b", "6g: HEAD is above the line."),
        ("q11", "Which command uploads your commits? (no arguments)", "git push", "6h: up to the server."),
        ("q12", "Your push is rejected because a colleague was first. What do you do?\n  a) push with --force   b) pull, and push again   c) delete the commit of your colleague", "b", "6h: first bring the other work in."),
        ("q13", "You want your change in a project of somebody else. What do you open on GitHub?\n  a) an issue with your password   b) a pull request   c) a second account", "b", "6i: ask the owner to take your change."),
        ("q14", "A private key was in a commit, and that commit was pushed. Is it enough to remove the file with a new commit? (yes or no)", "no", "6j: the history still has it."),
        ("q15", "Which file may everybody see: id_ed25519 or id_ed25519.pub ?", "id_ed25519.pub", "6k: pub stands for public."),
        ("q16", "A commit says \"Author: Ruth\". What does that prove?\n  a) that Ruth made it   b) that Ruth was logged in to Windows   c) nothing by itself: anybody can set that name", "c", "6l: who decides which name is in a commit?"),
        ("q17", "A commit id is a hash. What happens to it if somebody changes one letter in an old commit?\n  a) it stays the same   b) it becomes a different id   c) it gets longer", "b", "3f: change a little, and the hash is completely different."),
        ("q18", "You're in   C:\\work\\shop\\docs   Which command brings you one folder up?", "cd ..", "1b: two dots."),
    ]),
    "6m_assessment/quiz_b.txt": ("6m", [
        ("q1", "Where does Git keep the history of a project?\n  a) in the hidden folder .git   b) in the Downloads folder   c) only on GitHub   d) in the names of the files", "a", "6a: inside the project's own folder."),
        ("q2", "Which command turns an ordinary folder into a repository?", "git init | git init -b main | git init .", "6c: the very first command."),
        ("q3", "Which command stages only   prices.txt ?", "git add prices.txt | git stage prices.txt", "6c: name the file."),
        ("q4", "Which command shows the history, one line per commit?", "git log --oneline", "6c: the short form of the log."),
        ("q5", "A diff shows   -lock 25   and   +lock 29   What costs a lock now? (only the number)", "29", "6d: minus was, plus is."),
        ("q6", "Which command shows one commit with its changes? Its id is   a1b2c3d", "git show a1b2c3d", "6d: show me this one."),
        ("q7", "You didn't commit your changes in   notes.txt   and want the last committed version back. Which command?", "git restore notes.txt | git checkout -- notes.txt | git checkout notes.txt", "6e: be sure, because this can't be undone."),
        ("q8", "Which command brings you to the existing branch   main ?", "git switch main | git checkout main", "6f: switch, without -c."),
        ("q9", "The branch   sale   is merged. Which command deletes the branch?", "git branch -d sale | git branch --delete sale", "6f: -d stands for delete."),
        ("q10", "You're stuck in a conflict and want to go back to before the merge. Which command?", "git merge --abort", "6g: the emergency exit."),
        ("q11", "Which command gets new commits from the server AND merges them into your branch? (no arguments)", "git pull", "6h: fetch and merge in one."),
        ("q12", "What does   git push --force   do that's dangerous?\n  a) it's slow   b) it can throw away commits of others on the server   c) it deletes your own folder", "b", "6h: Git refuses for a reason."),
        ("q13", "What's the difference between origin and upstream in a fork?\n  a) origin is your copy on GitHub, upstream is the original   b) they're the same   c) origin is on your PC, upstream is a backup", "a", "6i: who owns which?"),
        ("q14", "What do you do first when a password was pushed to GitHub?\n  a) write a .gitignore   b) delete the repository   c) change the password", "c", "6j: make the leaked one worthless."),
        ("q15", "What does   ssh -T git@github.com   do?\n  a) it deletes a key   b) it tests whether GitHub knows your key   c) it uploads your commits", "b", "6k: T for test (nearly)."),
        ("q16", "Which command lists only the commits that touched   pay.txt ?", "git log -- pay.txt | git log pay.txt | git log --oneline -- pay.txt | git log --oneline pay.txt | git log -p -- pay.txt | git log -p pay.txt", "6l: the log of one file."),
        ("q17", "A commit at three in the night, with a harmless message, changes the payment page. What do you do?\n  a) call the author a thief   b) delete the history   c) look at what changed, and ask the author in another way", "c", "3h: check a strange message through another channel."),
        ("q18", "Git says   'git' is not recognized   Which kind of problem? (setup / folder / typo / permission)", "setup", "0f: the tool isn't found."),
    ]),
}
for v, M in (("a", MA), ("b", MB)):
    c = lab.CASES[f"6m-{v}"]
    FILES[f"6m_assessment/case_{v}.txt"] = ("6m", [
        ("c1", "Before you change anything: how many commits does main have?", str(len(M) - 1), "6c: git log --oneline, and count the lines."),
        ("c2", f"Who made the commit on the branch {c['branch']}?", c["people"][1].lower(), f"6f: git log {c['branch']} shows the history of that branch."),
        ("c3", "Which commit removed a rule from rules.txt? (the first 7 characters)", M[c["bad"][1]], "6l: the log of one file."),
        ("c4", "Which file in the folder doesn't Git follow yet?", c["secret"][0], "6c: git status."),
        ("code", "The code that you get when the practice folder is right.", lab.code(f"6m-{v}"), "6g: run the check in the practice folder. The first line without an x says what's missing (6e for the rule, 6g for the merge, 6j for the ignored file)."),
    ])

for rel, (item, questions) in FILES.items():
    if "assessment" in rel:
        assert all(hint[2] == ":" for *_, hint in questions), rel
    write(COURSE, f"{C}/{rel}", answers_file(item, questions, reference=False))
    write(SOL, f"{C}/{rel}", answers_file(item, questions, reference=True))
print(f"wrote {len(FILES)} question files into {COURSE} and {SOL}")
