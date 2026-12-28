"""Generate course8-linux's question files into BOTH repos (deterministic).

    python tools/gen_course8.py ../MiloCyberCourse

Same format as gen_course01.py. The practice files aren't stored anywhere: the course's own linux_lab.py makes them, with a fixed seed, and this
program counts the answers in them. The codes come from linux_lab.py too.
Re-running it overwrites the question files, so run it only on upstream, never on a learner's fork.
"""
import importlib.util
import re
import sys
from collections import Counter
from pathlib import Path

from gen_course01 import SOL, answers_file, write

COURSE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else SOL.parent / "MiloCyberCourse"
C = "courses/course8-linux"
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("linux_lab", COURSE / C / "linux_lab.py")
lab = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lab)

visits = [line.split() for line in lab.visits_log().splitlines()]
per_visitor = Counter(v[1] for v in visits).most_common()
stolen = [v[3] for v in visits if v[1] == "203.0.113.77" and v[4] == "200"]
assert len(stolen) == 1 and per_visitor[0][1] > per_visitor[1][1] > per_visitor[2][1] > per_visitor[3][1]


def failed(log: dict) -> Counter:
    return Counter(re.search(r"from (\S+)", line)[1] for line in lab.auth_log(**log).splitlines() if "Failed password" in line)


def local(breach: str) -> str:
    return f"{int(breach[:2]) + 1:02}:{breach[3:]} | {int(breach[:2]) + 1}:{breach[3:]}"


def time(breach: str) -> str:
    return f"{breach} | {breach.lstrip('0')}"


K, N = lab.LOG_8K, lab.LOG_8N
assert failed(K).most_common(1)[0][0] == K["louder"][0]


def done(name: str) -> tuple:
    return ("code", "The code that you get when everything has an x.", lab.code(name), "Run the check. The first line without an x says what's missing.")


FILES = {
    "8a_first_steps/answers.txt": ("8a", [
        done("8a"),
        ("q1", "What is Ubuntu?\n  a) a program for Windows   b) a distribution: Linux, with programs and settings chosen for you   c) another name for the terminal   d) a virus scanner", "b", "The idea, part 1: Linux itself is only the kernel."),
        ("q2", "Which command shows the name of the account that you're using?", "whoami | id -un", "Try it: the first command."),
        ("q3", "The prompt is   kim@laptop:~$   Which folder is Kim in?\n  a) the main folder of the disk   b) Kim's home folder   c) a folder called laptop", "b", "The idea, part 3: what does the ~ stand for?"),
        ("q4", "You type your password after sudo, and nothing appears on the screen. What's wrong?\n  a) the keyboard   b) nothing: Linux doesn't show it   c) the password is too short", "b", "The idea, part 3: the last line."),
        ("q5", "What is C:\\Users\\Kim called when you're in WSL?", "/mnt/c/Users/Kim | /mnt/c/Users/Kim/", "The idea, part 2: your Windows disk is under /mnt/c."),
        ("q6", "You break your Ubuntu in WSL completely. What happens to your files in Windows, under C:\\ ?\n  a) they're gone too   b) nothing, unless you changed them under /mnt/c   c) they become Linux files", "b", "The idea, part 2: two systems, and one bridge."),
    ]),
    "8b_file_system/answers.txt": ("8b", [
        ("q1", "What's the name of this server? (It's in a file in etc.)", "harbor-web", "cat etc/hostname"),
        ("q2", "There's a hidden file in home/omar. What's its name?", ".reminder", "ls -a shows names that start with a dot."),
        ("q3", "Lena has two files with nearly the same name. On which day is the meeting, according to notes.txt (small n)?", "friday", "Linux sees the difference between N and n."),
        ("q4", "Find the file price-list.txt. In which folder is it? (the path from the folder server, like etc/ssh)", "var/backups/2026-11 | ./var/backups/2026-11 | var/backups/2026-11/ | ./var/backups/2026-11/", "find . -name price-list.txt"),
        ("q5", "Which order failed on 7 December? (the number)", "5103", "Logs are in var/log."),
        ("q6", "Where do you look first for the settings of a program? (the path of the folder)", "/etc | /etc/", "The idea, part 2: the table."),
        ("q7", "And for logs?", "/var/log | /var/log/", "The idea, part 2: the table."),
        ("q8", "What is / on Linux?\n  a) the folder in which everything else is   b) the home folder of root   c) the same as C:\\Windows", "a", "The idea, part 1: one tree."),
        ("q9", "You're reading a long text in   less   . Which key brings you back?", "q | the q key", "The idea, part 3. It's the same key as in git log."),
    ]),
    "8c_pipes/answers.txt": ("8c", [
        ("q1", "How many lines does visits.log have?", str(len(visits)), "wc -l visits.log"),
        ("q2", "How many of them have the status 404?", str(sum(v[4] == "404" for v in visits)), "grep \" 404\" visits.log | wc -l   (with the space, so a time or an address doesn't count)"),
        ("q3", "How many different addresses visited the website?", str(len(per_visitor)), "cut out the second field, sort, uniq, and count the lines"),
        ("q4", "One address tried pages that a visitor never asks for, like /admin.php. Which address?", "203.0.113.77", "Look at the lines with 404, or grep admin."),
        ("q5", "Did it find something? Write the page that it got with status 200, or no.", stolen[0], "grep the address, and then grep \" 200\" in what's left"),
        done("8c"),
        ("q6", "What does the sign | do?\n  a) it writes to a file   b) it gives the output of one command to the next one   c) it stops a command   d) it means \"or\"", "b", "The idea, part 1: a pipe."),
        ("q7", "Why does   sort   come before   uniq ?\n  a) it looks nicer   b) uniq only sees equal lines that stand next to each other   c) uniq can't read files", "b", "The idea, part 2: what does uniq compare?"),
        ("q8", "What's the danger of   > list.txt   when list.txt exists already?\n  a) none   b) the old text is gone   c) the new text is added at the end", "b", "The idea, part 3: one > or two."),
    ]),
    "8d_permissions/answers.txt": ("8d", [
        done("8d"),
        ("q1", "-rw-r-----   What may the group do?\n  a) read and change   b) only read   c) nothing", "b", "The idea, part 1: the second group of three."),
        ("q2", "-rw-r-----   Which number is that?", "640", "The idea, part 2: r is 4, w is 2, x is 1. Add them up, three times."),
        ("q3", "What does 755 look like in letters? (nine signs, like rw-r--r--)", "rwxr-xr-x | -rwxr-xr-x", "The idea, part 2: 7 = 4+2+1, 5 = 4+1."),
        ("q4", "A script says   Permission denied   when you type ./report.sh   and you're the owner. What's missing?\n  a) the r   b) the w   c) the x", "c", "The idea, part 1: the third letter."),
        ("q5", "Somebody on the internet writes: \"just type chmod 777\". Why is that a bad idea?\n  a) it's too slow   b) then everybody can change the file, also an attacker with any small account   c) 777 doesn't exist", "b", "The idea, part 3."),
        ("q6", "On a folder, what does x allow?\n  a) running the folder   b) going into it   c) deleting it", "b", "The idea, part 3: folders are a little different."),
    ]),
    "8e_users_and_sudo/answers.txt": ("8e", [
        done("8e"),
        ("q1", "In passwd-copy.txt: which user number (UID) does root have?", "0", "The idea, part 1: the third field."),
        ("q2", "Which account in passwd-copy.txt was made for a job, and has a number below 1000 and the word backup in its name?", "backup-job", "grep backup passwd-copy.txt"),
        ("q3", "Nobody can log in with that account. Which program is its shell? (the whole path)", "/usr/sbin/nologin", "The idea, part 1: the last field."),
        ("q4", "In group-copy.txt: who may use sudo?", "omar", "The line of the group sudo."),
        ("q5", "And who is in the group workshop?", "lena", "The line of the group workshop."),
        ("q6", "What does sudo do?\n  a) it logs you in as another person for good   b) it runs one command as root, and writes it in a log   c) it switches off the permissions", "b", "The idea, part 2."),
        ("q7", "A website program runs under its own account, www-data, and not as root. Why?\n  a) it's faster   b) if somebody breaks into the program, they only get what www-data may do   c) root can't run programs", "b", "The idea, part 3. This is 0e again: least privilege."),
    ]),
    "8f_packages/answers.txt": ("8f", [
        done("8f"),
        ("q1", "Which command gets the newest LIST of packages, and installs nothing?", "sudo apt update | apt update | sudo apt-get update | apt-get update", "The idea, part 2: update or upgrade?"),
        ("q2", "And which one installs the newer versions?", "sudo apt upgrade | apt upgrade | sudo apt-get upgrade | apt-get upgrade | sudo apt full-upgrade", "The idea, part 2: update or upgrade?"),
        ("q3", "In upgradable.txt: how many of the packages are security updates?", "2 | two", "grep -c security upgradable.txt"),
        ("q4", "One of those is a program to log in from outside. Which package?", "openssh-server", "6k: what's the name of that protocol?"),
        ("q5", "How does apt know that nobody changed a package on the way?\n  a) it asks you   b) the list of packages is signed, and has the hash of every package   c) packages can't be changed", "b", "The idea, part 1: a signature and a hash (3f)."),
        ("q6", "A website says:   curl http://example.com/install.sh | sudo bash   What does that do?\n  a) it only downloads a file   b) it runs whatever that website sends, as root, without you having seen it   c) it installs a signed package", "b", "The idea, part 3: read it from the left to the right."),
    ]),
    "8g_processes/answers.txt": ("8g", [
        done("8g"),
        ("q1", "The false program has a name that looks like a part of Linux. In which folder is it? (just the name of the folder, inside 8g)", ".cache | .cache/", "ps aux | grep kworkerd shows the whole path."),
        ("q2", "Which part of that path is a reason to be suspicious?\n  a) it's long   b) a program that starts from a hidden folder in somebody's home   c) it ends without .exe", "b", "The idea, part 2: where do real parts of Linux live?"),
        ("q3", "What is a PID?\n  a) the number of a running process   b) the number of a user   c) a password   d) the size of a program", "a", "The idea, part 1. You know it from 0d."),
        ("q4", "What's the difference between   kill 812   and   kill -9 812 ?\n  a) none   b) the first one asks the program to stop, the second one ends it at once   c) the second one ends 9 programs", "b", "The idea, part 3."),
        ("q5", "Why do you try the friendly one first?\n  a) the program can still save its work and clean up   b) it's shorter   c) -9 needs the internet", "a", "The idea, part 3: what can a program do when it's asked?"),
        ("q6", "You killed a strange program, and a minute later it's back. What do you think of first?\n  a) the PC is broken   b) something starts it again: a service, a scheduled task or another process   c) kill doesn't work", "b", "The idea, part 1: every process has a parent."),
    ]),
    "8h_variables_and_scripts/answers.txt": ("8h", [
        done("8h"),
        ("q1", "Which command shows the folders in which Linux looks for programs?", "echo $PATH | echo \"$PATH\" | printenv PATH", "The idea, part 1. The same variable as in 1f."),
        ("q2", "You typed   color=green   How do you show the value?", "echo $color | echo \"$color\"", "The idea, part 1: the dollar sign."),
        ("q3", "What does   export   add?\n  a) the variable is kept forever   b) programs that you start from here can see it too   c) it's sent to another PC", "b", "The idea, part 2: who can see it?"),
        ("q4", "You close the terminal and open a new one. Is the variable from export still there? (yes or no)", "no", "The idea, part 2: for how long?"),
        ("q5", "What is the first line   #!/bin/bash   for?\n  a) it's a comment for people   b) it says which program reads the script   c) it makes the script run as root", "b", "The idea, part 3."),
        ("q6", "folder=\"my notes\"   Why does   rm -r $folder   without quotes do something dangerous?\n  a) it doesn't   b) Linux sees two names, my and notes, and deletes those   c) rm can't delete folders", "b", "The idea, part 3: what does a space do on the command line (1c)?"),
        ("q7", "A program needs a password. Where is the best place?\n  a) in the script, so it's never lost   b) in an environment variable or in a file that only this account can read   c) in a comment", "b", "The idea, part 2, and 6j: secrets don't belong in the program."),
    ]),
    "8i_services/answers.txt": ("8i", [
        ("q1", "The service doesn't start. Which code does   systemctl status   show, next to status= ? (like 203/EXEC)", "217/USER", "Look for the words code=exited, status="),
        ("q2", "Which setting in bikeshop.service has the mistake? (the word before the =)", "user", "Compare the comment above it with the line."),
        done("8i"),
        ("q3", "Which command shows if the service   ssh   is running?", "systemctl status ssh | sudo systemctl status ssh | systemctl status ssh.service | systemctl is-active ssh", "The idea, part 1: the first command in the table."),
        ("q4", "What's the difference between start and enable?\n  a) none   b) start is now, enable is at every start of the computer   c) enable is for root only", "b", "The idea, part 1: now, or after a restart?"),
        ("q5", "ss -tln shows   127.0.0.1:8090   Who can reach this service?\n  a) everybody on the internet   b) everybody in the same network   c) only programs on this computer", "c", "The idea, part 3, and 2b: which address is that?"),
        ("q6", "And with   0.0.0.0:8090 ?\n  a) nobody   b) everybody who can reach this computer, if no firewall stops them   c) only root", "b", "The idea, part 3: every address of this computer."),
        ("q7", "Where are the messages of the service bikeshop? Write the command that shows them.", "journalctl -u bikeshop | sudo journalctl -u bikeshop | journalctl -u bikeshop.service | sudo journalctl -u bikeshop.service", "The idea, part 2: -u stands for unit."),
    ]),
    "8j_scheduled_tasks/answers.txt": ("8j", [
        done("8j"),
        ("q1", "In server-crontab.txt: at what time does the backup run? (like 14:05)", "02:30 | 2:30", "The first field is the minute, the second one the hour."),
        ("q2", "On which day of the week does the weekly report run?", "monday | mon | mondays", "The fifth field: 1."),
        ("q3", "How often does shop-report run?\n  a) every day   b) every week   c) every month   d) every year", "c", "The third field is the day of the month."),
        ("q4", "One line doesn't belong there. From which address does it get something?", "198.51.100.66", "Which line downloads and runs a script (8f)?"),
        ("q5", "How many minutes are there between two runs of that line?", "5 | five", "*/5 in the first field."),
        ("q6", "Why do attackers like scheduled tasks?\n  a) they're fast   b) the program comes back by itself, also after you stopped it or restarted the computer   c) nobody can read them", "b", "The idea, part 3."),
        ("q7", "What does   0 12 * * 0   mean?\n  a) every day at 12:00   b) Sunday at 12:00   c) every 12 minutes   d) the 12th of every month", "b", "The idea, part 1: the fifth field, 0 is Sunday."),
    ]),
    "8k_logs/answers.txt": ("8k", [
        ("q1", "How many lines in auth.log say   Failed password ?", str(sum(failed(K).values())), "grep -c \"Failed password\" auth.log"),
        ("q2", "Which address has the most of them?", K["louder"][0], "The same line of commands as in 8c. In \"Try it\" is a way to cut out the address."),
        ("q3", "Did that address ever get in? (yes or no)", "no", "grep Accepted auth.log"),
        ("q4", "One password was accepted. For which account?", K["victim"], "grep \"Accepted password\" auth.log"),
        ("q5", "From which address?", K["attacker"], "The same line."),
        ("q6", "At what time, as written in the log? (hh:mm)", time(K["breach"]), "The time is between the T and the seconds."),
        ("q7", "The shop's clock is one hour ahead of UTC in winter. What time was it in the shop? (hh:mm)", local(K["breach"]), "+00:00 in the log means UTC. This is 7j again."),
        ("q8", "Which file did the attacker read with sudo? (the whole path)", "/etc/shadow", "grep sudo auth.log, and look for COMMAND="),
        ("q9", "The other logins of this account say   Accepted publickey   . Why is   Accepted password   at night a reason to call?\n  a) passwords are always wrong   b) it's different from what's normal for this person   c) a key is slower", "b", "The idea, part 3: know what's normal (3j)."),
        ("q10", "Which command shows only the messages of the service ssh, on a computer with systemd?", "journalctl -u ssh | sudo journalctl -u ssh | journalctl -u ssh.service | sudo journalctl -u ssh.service", "The idea, part 1: -u, as in 8i."),
    ]),
    "8l_ssh_server/answers.txt": ("8l", [
        done("8l"),
        ("q1", "Which file on the SERVER has the list of public keys that may log in? (the path, starting with ~)", "~/.ssh/authorized_keys", "The idea, part 1."),
        ("q2", "Which command copies your public key to the account   omar   on the server   harbor-web ?", "ssh-copy-id omar@harbor-web", "The idea, part 1: the person, an @, the server."),
        ("q3", "You change the settings of the SSH server on a computer far away. What do you do before you close your window?\n  a) nothing   b) log in from a second window, to see that it still works   c) restart the computer", "b", "The idea, part 3: don't lock yourself out."),
        ("q4", "Why switch off passwords, if everybody has a good one?\n  a) keys are shorter   b) then there's nothing to guess, and nothing to steal with a false login page   c) passwords cost money", "b", "The idea, part 2, and 6k."),
        ("q5", "Why may root not log in directly?\n  a) root has no home folder   b) everybody knows that name, and you couldn't see WHICH person it was   c) root is too slow", "b", "The idea, part 2: what do you lose in the log?"),
        ("q6", "Which command copies   report.txt   to Omar's home folder on harbor-web?\n  a) cp report.txt omar   b) scp report.txt omar@harbor-web:   c) ssh report.txt", "b", "The idea, part 1: cp, with an s for secure."),
    ]),
    "8m_hardening/answers.txt": ("8m", [
        ("q1", "listening.txt: which port is for a very old way to log in, that sends everything readable?", "23", "The program's name starts with telnet."),
        ("q2", "Which program should somebody have switched off long ago? (its name)", "old-test-shop", "Who needs it?"),
        ("q3", "The database listens on 127.0.0.1. Is that all right? (yes or no)", "yes", "8i, part 3: who can reach that address?"),
        done("8m"),
        ("q4", "Everybody could change opt/backup.sh. Why is that worse than a file that everybody can read?\n  a) it isn't   b) root runs it every night, so anybody could make root run anything   c) scripts are bigger", "b", "Who runs it? See etc/cron.d/backup."),
        ("q5", "In which order?\n  a) change everything at once, then test   b) make a backup, change one thing, test, go on   c) change it on Friday evening, and go home", "b", "The idea, part 3."),
        ("q6", "What does hardening NOT do?\n  a) close doors that nobody needs   b) make a break-in impossible   c) make a stolen account less useful", "b", "The idea, part 1. This is 3d again."),
    ]),
    "8n_project/answers.txt": ("8n", [
        ("q1", "From which address did the attacker get in?", N["attacker"], "grep Accepted var/log/auth.log. Which one isn't a key?"),
        ("q2", "With which account?", N["victim"], "The same line."),
        ("q3", "How many times did that address fail before?", str(failed(N)[N["attacker"]]), "grep the address, and count the lines with Failed."),
        ("q4", "What time was it in the shop? (The log is in UTC, and the shop is one hour ahead. hh:mm)", local(N["breach"]), "8k, and 7j."),
        ("q5", "Which account did the attacker make?", "support", "Look what happened in the minutes after the login."),
        ("q6", "What makes that account so dangerous?\n  a) its name   b) it has the user number 0, so for Linux it IS root   c) it has a home folder", "b", "8e, part 1: the third field."),
        ("q7", "What's the name of the file with the attacker's scheduled task?", "logcheck", "ls etc/cron.d, and cat what you don't know."),
        ("q8", "From which address does that task get its commands?", "198.51.100.66", "cat the file."),
        ("q9", "Every SSH key ends with a comment. What's the comment of the key that doesn't belong to the shop?", "m4x@vps-4471", "home/omar/.ssh/authorized_keys"),
        done("8n"),
        ("q10", "Somebody only changes Mia's password. How many ways back in did the attacker still have? (count the ones that you removed)", "3 | three", "An account, a key and a task."),
        ("q11", "What's the safest thing to do with the real server?\n  a) nothing, it's clean now   b) install it again, from a backup of before the break-in, and change every password and key   c) give it a new name", "b", "The attacker was root. Can you be sure that you found everything (3k)?"),
    ]),
    "8o_assessment/quiz_a.txt": ("8o", [
        ("q1", "In which folder are the settings of the system?", "/etc | /etc/", "8b: one of the folders directly under /"),
        ("q2", "Which command shows ALL files in a folder, also the hidden ones? (without other details)", "ls -a | ls -A | ls --all", "8b: a stands for all."),
        ("q3", "Which command counts the lines of   shop.log ?", "wc -l shop.log | wc --lines shop.log | wc -l < shop.log", "8c: word count, but with l for lines."),
        ("q4", "Which command shows only the lines of   shop.log   with the word   failed ?", "grep failed shop.log | grep \"failed\" shop.log | grep 'failed' shop.log", "8c: search in a text."),
        ("q5", "Which number is   rw-r--r-- ?", "644", "8d: r is 4, w is 2, x is 1."),
        ("q6", "Which command makes   go.sh   runnable for its owner?", "chmod u+x go.sh | chmod 700 go.sh | chmod 755 go.sh | chmod +x go.sh | chmod 744 go.sh", "8d: u for the owner, x for run."),
        ("q7", "Which command puts the user   kim   in the group   sales ? (as root)", "sudo usermod -aG sales kim | usermod -aG sales kim | sudo adduser kim sales | adduser kim sales | sudo usermod -a -G sales kim | sudo gpasswd -a kim sales", "8e: a for add, G for groups."),
        ("q8", "What goes wrong with   usermod -G sales kim   , without the a ?\n  a) nothing   b) kim loses all the other groups   c) the group is deleted", "b", "8e: common mistakes."),
        ("q9", "Which command installs the package   nginx ?", "sudo apt install nginx | apt install nginx | sudo apt-get install nginx | sudo apt install -y nginx", "8f: apt, and what you want."),
        ("q10", "Process 812 doesn't react to a normal kill. Which command ends it at once?", "kill -9 812 | sudo kill -9 812 | kill -KILL 812 | kill -s KILL 812", "8g: the number that can't be refused."),
        ("q11", "What does   $HOME   stand for in a command?\n  a) the word HOME   b) the value of the variable HOME: your home folder   c) the price of a home", "b", "8h: the dollar sign."),
        ("q12", "A service has to run after every restart. Which word do you use with systemctl? (start / enable / status / reload)", "enable", "8i: now, or after a restart?"),
        ("q13", "At what time does   20 4 * * *   run? (hh:mm)", "04:20 | 4:20", "8j: minute first."),
        ("q14", "Which command shows the messages of the service   nginx ?", "journalctl -u nginx | sudo journalctl -u nginx | journalctl -u nginx.service | sudo journalctl -u nginx.service", "8k: -u for unit."),
        ("q15", "With which setting does an SSH server only accept keys?\n  a) PermitRootLogin yes   b) PasswordAuthentication no   c) Port 22", "b", "8l: what do you switch off?"),
        ("q16", "Which file is the biggest problem?\n  a) a public web page with r-- for others   b) a script with rwx for others, that root runs every night   c) a private note with nothing for others", "b", "8m: who can change it, and who runs it?"),
        ("q17", "After a break-in, you find a second account with the user number 0. What is it?\n  a) a normal user   b) root, under another name   c) an empty account", "b", "8n: what does Linux look at, the name or the number?"),
        ("q18", "Somebody wants to delete the log, \"to clean up\". What do you say?\n  a) good idea   b) no: it's the evidence   c) only the lines with errors", "b", "3k: first secure what you'll need later."),
    ]),
    "8o_assessment/quiz_b.txt": ("8o", [
        ("q1", "In which folder are the logs?", "/var/log | /var/log/", "8b: var, for things that vary."),
        ("q2", "Which command looks for a file called   prices.txt   in this folder and everything under it?", "find . -name prices.txt | find -name prices.txt | find . -name \"prices.txt\" | find . -name 'prices.txt'", "8b: find, where, and what."),
        ("q3", "Which command shows the last 10 lines of   shop.log ?", "tail shop.log | tail -10 shop.log | tail -n 10 shop.log | tail -n10 shop.log", "8c: the end of an animal."),
        ("q4", "sort names.txt | uniq -c   What does it show?\n  a) every name once, with how often it's there   b) only names that are there once   c) the names backwards", "a", "8c: c stands for count."),
        ("q5", "Which number is   rwx------ ?", "700", "8d: r is 4, w is 2, x is 1."),
        ("q6", "Which command makes   keys.txt   readable and writable for you, and nothing for the others?", "chmod 600 keys.txt | chmod u=rw,go= keys.txt | chmod 0600 keys.txt", "8d: three digits: you, the group, the others."),
        ("q7", "Which command makes a new user   kim   , with a home folder and a password?", "sudo adduser kim | adduser kim", "8e: the friendly one, not useradd."),
        ("q8", "What's a service account?\n  a) the account of the help desk   b) an account that a program runs under, and nobody logs in with   c) an account that you pay for", "b", "8e: www-data is one."),
        ("q9", "What do you type before   sudo apt install   to get the newest list of packages?", "sudo apt update | apt update | sudo apt-get update", "8f: update or upgrade?"),
        ("q10", "Which command shows all running processes, of all users?", "ps aux | ps -ef | ps -aux | ps -e | ps ax", "8g: three letters after ps."),
        ("q11", "Which line is the first one in a bash script?", "#!/bin/bash | #!/usr/bin/env bash", "8h: it names the program that reads the script."),
        ("q12", "ss -tln shows a database on 0.0.0.0:3306. Only the website on the same computer uses it. What should it be?\n  a) 127.0.0.1:3306   b) 0.0.0.0:80   c) it's fine", "a", "8i: who needs to reach it?"),
        ("q13", "On which day does   0 9 * * 5   run?", "friday | fri | fridays", "8j: the fifth field, counted from Sunday = 0."),
        ("q14", "grep -c \"Failed password\" auth.log   What do you get?\n  a) the lines   b) a number: how many lines have that text   c) the passwords", "b", "8k: c stands for count."),
        ("q15", "Your key doesn't work, and the server's log says that ~/.ssh is open for others. Which command repairs it?", "chmod 700 ~/.ssh | chmod go= ~/.ssh | chmod go-rwx ~/.ssh", "8l: a folder that's only yours."),
        ("q16", "Which is the best first question about an open port?\n  a) which color does it have   b) who needs this   c) how old is it", "b", "8m: fewer doors."),
        ("q17", "You removed the attacker's scheduled task. What do you look for next?\n  a) nothing   b) other ways back in: accounts, keys, services   c) a new wallpaper", "b", "8n: one way back is rarely the only one."),
        ("q18", "Git, GitHub and SSH: where does a PRIVATE key belong?\n  a) in the repository   b) on GitHub   c) only on your own computer", "c", "6k: the one without .pub"),
    ]),
}
for v in "ab":
    case = lab.CASES[f"8o-{v}"]
    log = case["log"]
    FILES[f"8o_assessment/case_{v}.txt"] = ("8o", [
        ("c1", "From which address did somebody get in with a password?", log["attacker"], "8k: grep \"Accepted password\""),
        ("c2", "With which account?", log["victim"], "8k: the same line."),
        ("c3", "How many times did that address fail?", str(failed(log)[log["attacker"]]), "8c: grep the address, and count only the lines with Failed."),
        ("c4", "Which file in the folder server can everybody change? (the path from server, like etc/hostname)", f"{case['secret']} | ./{case['secret']}", "8m: find . -type f -perm -o=w"),
        ("code", "The code that you get when the server is repaired.", lab.code(f"8o-{v}"), "8m: run the check in the practice folder. The first line without an x says what's missing (8j for the task, 8l for the setting, 8d for the file)."),
    ])

for rel, (item, questions) in FILES.items():
    if "assessment" in rel:
        assert all(hint[2] == ":" for *_, hint in questions), rel
    write(COURSE, f"{C}/{rel}", answers_file(item, questions, reference=False))
    write(SOL, f"{C}/{rel}", answers_file(item, questions, reference=True))
print(f"wrote {len(FILES)} question files into {COURSE} and {SOL}")
