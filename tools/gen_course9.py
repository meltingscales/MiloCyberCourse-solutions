"""Generate course9's question files, and the made-up data of 9m, 9n and 9o.

    python tools/gen_course9.py ../MiloCyberCourse        # writes the learner copies there, and the references here

The data of 9a-9l comes from gen_course9_data.py and stays as it is. The .py references are written by hand.
In an accepted answer, | separates alternatives. The answers of 9m's case.txt come from 9m's reference program.
Everything is made up: documentation addresses (192.0.2.x, 198.51.100.x, 203.0.113.x) and example names.
"""
import csv
import importlib.util
import io
import random
import sys
from datetime import datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
COURSE = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(HERE / "tools")]
from gen_course01 import answers_file, write  # noqa: E402

C9 = "courses/course9-dataAutomation"

QUIZ = {
    "9a_apples": [
        ("q1", "rows = list(csv.DictReader(f))   and the file has a column \"port\" with 443 in the first row. What is   rows[0][\"port\"] ?\n  a) the number 443   b) the text \"443\"   c) the word port", "b", "The idea, part 1: what type is everything that comes out of a CSV?"),
        ("q2", "Five people wait 2, 3, 3, 4 and 38 minutes. What's the median?", "3 | 3 minutes | three", "The idea, part 2: sort them, and look at the middle one."),
        ("q3", "The same five people: what's the mean?", "10 | 10 minutes | ten", "The idea, part 2: add all of them up, then divide."),
        ("q4", "Which of the two describes a normal wait better here? (mean or median)", "median | the median", "The idea, part 2: which one follows the single strange value?"),
        ("q5", "What does this give?   [n * 2 for n in [1, 5, 3] if n > 2]", "[10, 6] | 10, 6 | [10,6] | 10,6", "The idea, part 3: first the loop, then the if, then what's in front."),
        ("q6", "Two columns have a correlation of 0.97. What do you know?\n  a) one is the reason for the other   b) they usually go up together   c) they are 97 percent equal", "b", "Your turn: read the text below the table."),
    ],
    "9b_grades": [
        ("q1", "You put rows into groups with a dictionary. What has to happen the first time a name comes up?\n  a) nothing   b) an empty list is made for it   c) the list is sorted", "b", "The idea, part 1: what is the if for?"),
        ("q2", "Somebody has three of the four grades: 80, 90 and 100. By how many do you divide for the average?", "3 | three", "The idea, part 1: the last sentence."),
        ("q3", "What does   sorted([\"pear\", \"fig\", \"apple\"], key=len)   give as the first word?", "fig | \"fig\"", "The idea, part 2: what does the key say about each word?"),
        ("q4", "pairs of a name and a number, sorted with   key=lambda p: (-p[1], p[0])   . Which one comes first?\n  a) (\"Ada\", 7)   b) (\"Zoe\", 9)   c) (\"Ben\", 9)", "c", "The idea, part 4: first the number, and then?"),
        ("q5", "Is   lambda n: n + 1   a function? (yes or no)", "yes", "The idea, part 3: what is missing compared with def?"),
    ],
    "9p_patterns_and_times": [
        ("q1", "What does this print?   datetime.strptime(\"07 Aug 2026 14:30\", \"%d %b %Y %H:%M\").strftime(\"%Y-%m\")", "2026-08 | \"2026-08\"", "The idea, part 2: strptime reads it in, strftime writes the year and the month back out."),
        ("q2", "Two taps come at 09:58 and 09:59. After   when.strftime(\"%H\")   what text do BOTH of them become?", "09 | 9 | \"09\"", "The idea, part 3: the hour, with the minutes left out."),
        ("q3", "DOOR_PATTERN.match(line) gave you something that isn't None. How do you read the member piece, as text?\n  a) m.member   b) m[\"member\"]   c) m(member)", "b", "The idea, part 1: it works like a key in a dictionary."),
        ("q4", "Which sign stands for the month as a WORD, like Mar?\n  a) %m   b) %b   c) %M", "b", "The idea, part 2: the table. b for a month written as a word."),
        ("q5", "You have a datetime, and you want the text   \"08:00\"   . Which one?\n  a) strptime   b) strftime", "b", "The idea, part 2: p like parse, f like format."),
        ("q6", "PATTERN.match(line) gave None. What does that mean?\n  a) the line is empty   b) the line doesn't look like the pattern   c) the pattern is broken", "b", "The idea, part 1: the if that you should never forget."),
    ],
    "9c_access_log": [
        ("q1", "A line doesn't fit the pattern. What does   PATTERN.match(line)   give you?", "None", "The idea, part 1: the if that you should never forget."),
        ("q2", "Which sign stands for the minutes in strptime and strftime?\n  a) %m   b) %M   c) %b", "b", "The idea, part 2: the table. A capital letter or a small one?"),
        ("q3", "You have a datetime, and want text like 22:05. Which one?\n  a) strptime   b) strftime", "b", "The idea, part 2: p like parse, f like format."),
        ("q4", "seen = Counter([\"up\", \"down\", \"up\"])   What is   seen[\"left\"] ?", "0 | zero", "The idea, part 3: what does it say about something it never saw?"),
        ("q5", "Your rule raises 200 alarms a day, and almost all of them are harmless. What do you change first?\n  a) the threshold goes up   b) the threshold goes down   c) nothing, more alarms are safer", "a", "The idea, part 4: the number that decides, and its two directions."),
        ("q6", "An attacker tries 3 passwords an hour, all day long. Does a rule \"20 in one minute\" find that? (yes or no)", "no", "The idea, part 4: the last paragraph."),
    ],
    "9d_auth_log": [
        ("q1", "The word you look for is in the middle of the line. Which one finds it?\n  a) pattern.match(line)   b) pattern.search(line)", "b", "The idea, part 1: where does each of them look?"),
        ("q2", "An address fails 2 times, then gets in, then fails 9 times. The rule is: at least 5 failures before the login. Alarm? (yes or no)", "no", "The idea, part 2: what was known at the moment of the login?"),
        ("q3", "And the same address fails 6 times, and then gets in. Alarm? (yes or no)", "yes", "The idea, part 2: count up to the login."),
        ("q4", "a and b are datetimes. What is   b - a ?\n  a) a datetime   b) a number of seconds   c) a length of time (timedelta)", "c", "The idea, part 3: the first sentence."),
        ("q5", "Why does the program build a set for the tried accounts?\n  a) every name should count once   b) it keeps the order   c) it hides the names", "a", "The idea, part 4: \"which accounts\", not \"how many times\"."),
    ],
    "9e_passwords": [
        ("q1", "What does this give?   any(c.isdigit() for c in \"bike\")", "False", "The idea, part 1: is it true for at least one character?"),
        ("q2", "A door code has 1 bit more than another one. How much more work is it to try all of them?\n  a) one try more   b) twice as much   c) ten times as much", "b", "The idea, part 2: what does one bit count?"),
        ("q3", "Which one falls first in a dictionary attack?\n  a) Monkey2025!   b) qz7Lw0vXeb   c) both at the same time", "a", "The idea, part 3: what do people do with a word?"),
        ("q4", "4 words, each in 2 ways to begin and with 5 endings. How many guesses?", "40 | forty", "The idea, part 3: multiply, like in the picture."),
        ("q5", "The formula for bits is right only for passwords that ...\n  a) a machine picked at random   b) have a symbol in them   c) are longer than 8 signs", "a", "The idea, part 3: the last paragraph."),
        ("q6", "found = 3, total = 8. What does   f\"{found / total:.1%}\"   print?", "37.5%", "The idea, part 4: times 100, one digit behind the point, and a sign."),
    ],
    "9f_benford": [
        ("q1", "Which first digit is the most common one in a long list of real bills?", "1 | one", "The idea, part 1: the highest bar."),
        ("q2", "Why do you compare shares, and not counts?\n  a) shares are easier to print   b) people have different numbers of bills   c) counts can be negative", "b", "The idea, part 2: the first two sentences."),
        ("q3", "Expected: 0.5 and 0.5. Counted: 0.8 and 0.2. What's the mean absolute deviation?", "0.3 | .3 | 0.30", "The idea, part 3: two distances, both without a sign, then their average."),
        ("q4", "Which list would you NOT check with Benford's law?\n  a) the sizes of all files on a server   b) the heights of 500 people in centimetres   c) the bills of a year", "b", "The idea, part 1: it needs amounts of very different sizes."),
        ("q5", "Your program flags somebody. What comes next?\n  a) tell everybody   b) block the account   c) compare some of the claims with the receipts", "c", "The idea, part 4: what does a flag mean?"),
    ],
    "9g_pandas": [
        ("q1", "What is a table called in pandas?", "DataFrame | a DataFrame | data frame | dataframe", "The idea, part 1: the first sentence."),
        ("q2", "df[\"total\"] = df[\"hours\"] * df[\"rate\"]   For how many rows is this calculated?\n  a) for the first one   b) for all of them   c) for none, you need a loop", "b", "The idea, part 1: a whole column at once."),
        ("q3", "What does   df[df[\"hours\"] > 8]   give you?\n  a) a list of True and False   b) the number 8   c) the rows with more than 8 hours", "c", "The idea, part 2: what do the brackets do with True and False?"),
        ("q4", "Which one counts how often each name is in a column?\n  a) .value_counts()   b) .head()   c) .mean()", "a", "The idea, part 3: one of the two shortcuts."),
        ("q5", "means = df.groupby(\"team\")[\"hours\"].mean()   What does   means.idxmax()   give you?\n  a) the highest mean   b) the name of the team with the highest mean   c) the number of teams", "b", "The idea, part 3: the other shortcut."),
        ("q6", "After a groupby, the names of the groups aren't a normal column. Which method changes that? (reset_...)", "reset_index | reset_index() | .reset_index() | index", "The idea, part 4: the labels at the left edge have a name."),
    ],
    "9h_charts": [
        ("q1", "Failed logins for each of six servers. Lines or bars?", "bars | bar | bar chart | a bar chart", "The idea, part 1: is there anything between server 1 and server 2?"),
        ("q2", "The free space on one disk, every day for a month. Lines or bars?", "lines | line | line chart | a line chart", "The idea, part 1: does it change over time?"),
        ("q3", "fig, ax = plt.subplots()   Which one do you save?", "fig", "The idea, part 2: the whole picture, or the area in it?"),
        ("q4", "The bars show 90, 95 and 100, and the axis starts at 89. What's wrong?\n  a) nothing   b) the differences look much bigger than they are   c) the bars are too thin", "b", "The idea, part 4: the first point."),
        ("q5", "What is   matplotlib.use(\"Agg\")   for?\n  a) nicer colors   b) drawing into a file, without a window   c) installing matplotlib", "b", "The idea, part 3: think of a server at night."),
        ("q6", "hours = [0] * 24   How many zeros are in the list?", "24", "The idea: the last paragraph, a place for each hour."),
    ],
    "9i_excel": [
        ("q1", "Your program stops with   PermissionError   when it saves report.xlsx on Windows. What's the usual reason?\n  a) the file is still open in Excel   b) the file is too big   c) you aren't an administrator", "a", "Common mistakes: the first row, and the end of the Demo."),
        ("q2", "Python wrote   =B2*C2   into a cell. Who calculates it?\n  a) Python, when it saves   b) openpyxl, when it reads   c) Excel, when somebody opens the file", "c", "The idea, part 3: what is a formula for Python?"),
        ("q3", "The headings are in row 1. In which row is the third person?", "4 | row 4 | four", "The idea, part 1: count from the row below the headings."),
        ("q4", "You read a sheet with   ws.iter_rows(min_row=2, values_only=True)   . What is each row?\n  a) a tuple with the values   b) a text with commas   c) a dictionary", "a", "The idea, part 2: the paragraph under the code."),
        ("q5", "A cell has the number format 0.0, and its value is 3.14159. What is stored in the file?\n  a) 3.1   b) 3.14159   c) the text \"3.1\"", "b", "The idea, part 4: do formats change the value?"),
    ],
    "9j_cleanup": [
        ("q1", "\" \".join(\"  main    office \".split())   What comes out?", "main office | \"main office\"", "The idea, part 3: the first two rows of the table."),
        ("q2", "A temperature in the server room is written as \"warm\". What does a good cleaning function give back?\n  a) 0   b) 30   c) None", "c", "The idea, part 2: do you know it?"),
        ("q3", "Which way to write a date sorts correctly, even as text?\n  a) 2026-12-03   b) 03.12.2026   c) Dec 3, 2026", "a", "The idea, part 4: what is the most important part, and where does it stand?"),
        ("q4", "strptime gets a text that doesn't fit the format. Which error does it raise?", "ValueError", "The idea, part 4: what does the except catch?"),
        ("q5", "When do you look for rows that are there twice?\n  a) before the cleaning   b) after the cleaning   c) it makes no difference", "b", "The idea, part 5: two ways of writing the same address."),
        ("q6", "210 rows go in, and 190 come out. Should the report say that? (yes or no)", "yes", "The idea, part 5: what do you do with the number that you left out?"),
    ],
    "9k_my_data": [
        ("q1", "In a JSON file you see   \"battery\": null   . What is it in Python after json.load?", "None", "The idea, part 1: the word for nothing."),
        ("q2", "The JSON file starts with   {   . What do you get from json.load?\n  a) a list   b) a dictionary   c) a text", "b", "The idea, part 1: the picture."),
        ("q3", "You type   py count.py march   . What is   sys.argv[1] ?", "march | \"march\"", "The idea, part 3: what is at place 0?"),
        ("q4", "parts = [1, 2]   and then   parts.extend([3, 4])   . How many entries are in parts?", "4 | four", "The idea, part 2: extend or append?"),
        ("q5", "Where does your real export NOT belong?\n  a) in a folder that .gitignore knows   b) in a commit   c) on your own disk", "b", "The idea, part 4: the first rule."),
    ],
    "9l_phishing": [
        ("q1", "Your rule is   \"bank.example\" in host   . Which host fools it?\n  a) www.bank.example   b) bank.example.gift.test   c) shop.example", "b", "The idea, part 1: contains, or ends with?"),
        ("q2", "And the rule   host.endswith(\"bank.example\")   , without the dot. Which host fools it?\n  a) mybank.example   b) bank.example.gift.test   c) login.bank.example", "a", "The idea, part 1: why does the dot matter?"),
        ("q3", "20 alarms, and 15 of them were real attacks. What's the precision, as a number like 0.4?", "0.75 | .75 | 75% | 75 %", "The idea, part 3: of everything that was flagged, how much was right?"),
        ("q4", "There were 50 real attacks, and 15 were caught. What's the recall?", "0.3 | .3 | 0.30 | 30% | 30 %", "The idea, part 3: of all real ones, how many were caught?"),
        ("q5", "What is a real attack called that raised no alarm?\n  a) a false positive   b) a false negative   c) a true negative", "b", "The idea, part 3: the picture, the box \"missed\"."),
        ("q6", "You raise the threshold. What usually happens?\n  a) fewer false alarms, more missed   b) more false alarms, fewer missed   c) both get better", "a", "The idea, part 3: the last paragraph."),
    ],
    "9m_timeline": [
        ("q1", "A log says   2026-07-01T09:30:00+0200   . What time is that in UTC?", "07:30 | 7:30 | 07:30:00 | 7:30:00", "The idea, part 1: +0200 means two hours ahead."),
        ("q2", "A camera's clock is 10 minutes slow, and shows 14:05 (UTC). What time was it really?", "14:15", "The idea, part 2: slow means that the real time is later."),
        ("q3", "What does the letter Z at the end of a time mean?", "UTC | utc time", "The idea, part 1: the time of the whole world."),
        ("q4", "One datetime has a time zone, and the other one doesn't. What happens with   a < b ?\n  a) Python stops with a TypeError   b) Python takes your local time   c) it's always False", "a", "The idea, part 1: may you compare them?"),
        ("q5", "Why does every loader give back events with the same keys?\n  a) it saves memory   b) so that one function can sort and print all of them   c) Python demands it", "b", "The idea, part 3: many shapes in, one shape out."),
        ("q6", "The log says: account sam, READ, prices.xlsx. Which sentence belongs in the timeline?\n  a) Sam stole the prices   b) somebody with bad intentions was there   c) the account sam read prices.xlsx", "c", "The idea, part 4: what does the source know?"),
    ],
    "9n_monthly_report": [
        ("q1", "Every rule for an alarm needs three things: what you count, for how long you count, and ...\n  a) a color   b) a threshold   c) a password", "b", "The idea, part 1: from which number on?"),
        ("q2", "An alarm rings, somebody checks it, and it was a program with an old password. What do you call that alarm? (two words)", "false alarm | a false alarm | false positive | a false positive", "The idea, part 2: it rang, and nothing was wrong."),
        ("q3", "At a limit of 5 there are 40 alarms, and 38 are false. At 50 there is 1 alarm, and an attack is missed. What do you do?\n  a) always take the lowest limit   b) always take the highest limit   c) try limits in between, and say what each one costs", "c", "The idea, part 3: the table with one row per limit."),
        ("q4", "An account name in a log starts with   =   . What do you do before it goes into a CSV that people open in Excel?\n  a) put a ' in front of it   b) nothing   c) delete the whole log", "a", "The idea, part 4: what does Excel do with a text like that?"),
        ("q5", "What comes first in a report for the director?\n  a) the list of all alarms   b) what happened, and what they should decide   c) how the program works", "b", "The idea, part 5: who reads only the first five lines?"),
        ("q6", "Should the report say what it can't know? (yes or no)", "yes", "The idea, part 5: the last heading of the report."),
    ],
}

ASSESSMENT = {
    "a": [
        ("q1", "A CSV has a column size, and the first row has 512 in it. What does   rows[0][\"size\"] + rows[0][\"size\"]   give with csv.DictReader?\n  a) 1024   b) 512512   c) an error", "b", "9a: which type comes out of a CSV?"),
        ("q2", "Six servers were down for 1, 2, 2, 4, 5 and 400 minutes. What's the median?", "3 | 3.0 | 3 minutes", "9a: with an even number of values, it's between the two in the middle."),
        ("q3", "pairs = [(\"web\", 4), (\"mail\", 9), (\"dns\", 9)]   Which name is first in   sorted(pairs, key=lambda p: (-p[1], p[0])) ?", "dns | \"dns\"", "9b: first the number, then the name."),
        ("q4", "Which format fits   07/Mar/2026 ?\n  a) %d/%m/%Y   b) %d/%b/%Y   c) %m/%d/%Y", "b", "9c: the month is a word."),
        ("q5", "hits = Counter([\"a\", \"b\", \"a\", \"c\", \"a\"])   What is   hits[\"a\"] ?", "3 | three", "9c: a dictionary that counts."),
        ("q6", "An account fails 4 times, gets in, and fails 30 more times later. The rule: at least 10 failures before the login. Alarm? (yes or no)", "no", "9d: what was known at that moment?"),
        ("q7", "Which password is the best one against a dictionary attack?\n  a) Football99!   b) P4ssw0rd2026   c) vu3-Kqe9-xtm7", "c", "9e: which of them did a person make up?"),
        ("q8", "Expected shares 0.6 and 0.4, counted 0.5 and 0.5. What's the mean absolute deviation?", "0.1 | .1 | 0.10", "9f: two distances without a sign, then the average."),
        ("q9", "Which line gives the mean size per country?\n  a) df.groupby(\"country\")[\"size\"].mean()   b) df[\"country\"].mean(\"size\")   c) df.sort_values(\"size\").mean()", "a", "9g: split, calculate, put together."),
        ("q10", "The number of alarms per week, over a year. Lines or bars fit best?", "lines | line | line chart | a line chart", "9h: something that changes over time."),
        ("q11", "Another program reads your .xlsx with openpyxl, and finds   =SUM(D2:D9)   and no number. Why?\n  a) the file is broken   b) nobody has opened and saved it in Excel yet   c) SUM is spelled wrong", "b", "9i: who calculates a formula?"),
        ("q12", "An age is written as \"thirty\", and your function can't read it. What does it give back?", "None", "9j: we don't know."),
        ("q13", "An alarm rang 40 times, and 10 of them were real attacks. What's the precision?", "0.25 | .25 | 25% | 25 %", "9l: of everything that was flagged, how much was right?"),
        ("q14", "A log says   2026-12-24T00:20:00+0100   . Which time is that in UTC (like 14:05)?", "23:20 | 23:20:00", "9m: one hour ahead, so UTC is earlier, on the day before."),
        ("q15", "An alarm rule finds every attack, and also 300 harmless things a day. What's the danger?\n  a) nobody looks at the alarms any more   b) the log gets too long   c) there is none", "a", "9n: what do people do after the tenth false alarm?"),
        ("q16", "A server answers with the status code 404. What does that mean?\n  a) you aren't allowed   b) the page doesn't exist   c) the server is broken", "b", "2f: the numbers of a web server."),
        ("q17", "Which one belongs to the first steps when an account was taken over?\n  a) lock the account   b) delete all logs   c) write to the attacker", "a", "3k: stop it from getting worse, and keep the traces."),
        ("q18", "How do you say in cron: every day at 6:30?\n  a) 6 30 * * *   b) 30 6 * * *   c) * * * 6 30", "b", "8j: which one comes first, minute or hour?"),
    ],
    "b": [
        ("q1", "ports = [row[\"port\"] for row in rows if row[\"open\"] == \"yes\"]   What is in ports?\n  a) all rows   b) the ports of the rows with open = yes, as text   c) True and False", "b", "9a: read it from the middle: the loop, the if, the front."),
        ("q2", "Four backups took 10, 12, 14 and 200 minutes. What's the median?", "13 | 13.0 | 13 minutes", "9a: with an even number of values, it's between the two in the middle."),
        ("q3", "words = [\"router\", \"pc\", \"laptop\"]   What is first in   sorted(words, key=lambda w: -len(w)) ?\n  a) router   b) pc   c) laptop", "a", "9b: equal keys keep the order that they had."),
        ("q4", "when is a datetime at 18:07 o'clock. What does   when.strftime(\"%H\")   give?", "18 | \"18\"", "9c: the table with the signs."),
        ("q5", "PATTERN.match(line)   gave you None. What does that mean?\n  a) the line is empty   b) the line doesn't look like the pattern   c) the pattern is wrong", "b", "9c: broken lines are normal."),
        ("q6", "An address fails 12 times, and then gets in. The rule: at least 10 failures before the login. Alarm? (yes or no)", "yes", "9d: count up to the login."),
        ("q7", "3 words, 2 ways to begin, 6 endings. How many guesses does a dictionary attack make?", "36", "9e: multiply all three."),
        ("q8", "A list of 2,000 bills has a 5 in front as often as a 1. What does that prove?\n  a) fraud   b) nothing yet, but somebody should look at it   c) that the program is wrong", "b", "9f: a flag isn't a proof."),
        ("q9", "What does   df[df[\"port\"] == 22]   give you?\n  a) the column port   b) the row number 22   c) all rows with port 22", "c", "9g: picking rows with True and False."),
        ("q10", "Open tickets for each of five departments, today. Lines or bars fit best?", "bars | bar | bar chart | a bar chart", "9h: separate things next to each other."),
        ("q11", "Your program can't save the .xlsx, and shows a PermissionError. What do you do first?\n  a) close the file in Excel   b) start the PC again   c) run it as administrator", "a", "9i: who has the file at this moment?"),
        ("q12", "Which one sorts correctly as text?\n  a) 7.3.2026   b) 2026-03-07   c) March 7, 2026", "b", "9j: ISO 8601, the biggest part first."),
        ("q13", "There were 20 real attacks. The rule caught 16 of them, and gave 4 false alarms. What's the recall?", "0.8 | .8 | 0.80 | 80% | 80 %", "9l: of all real attacks, how many were caught?"),
        ("q14", "A door writes local time (UTC + 2 hours), and its clock is right. It says 09:15. Which time is that in UTC?", "07:15 | 7:15 | 07:15:00", "9m: the zone is ahead, so UTC is earlier."),
        ("q15", "You raise the limit of a rule from 10 to 100. What gets worse?\n  a) more false alarms   b) slow attackers aren't found any more   c) the report gets longer", "b", "9n: what stays below the limit?"),
        ("q16", "Who owns   bikes.example.win-now.test ?\n  a) whoever has bikes.example   b) whoever has win-now.test   c) nobody knows", "b", "7a: read it from the right."),
        ("q17", "Where does a password for a program NOT belong?\n  a) in an environment variable   b) in a password manager   c) in the code that you push", "c", "6j: once it's out, it's out."),
        ("q18", "What does   grep -c Failed auth.log   give you?\n  a) how many lines have the word   b) the first line with the word   c) it deletes the lines", "a", "8c: -c like count."),
    ],
}

# ---------- 9m: three logs, three clocks ----------
OFFICE = [("omar", "Omar", "192.0.2.12"), ("sam", "Sam", "192.0.2.14"), ("tom", "Tom", "192.0.2.15"), ("pia", "Pia", "192.0.2.16"), ("mia", "Mia", "192.0.2.17")]
FAST = 6  # the file server's clock is this many minutes fast


def data_9m() -> dict:
    rng = random.Random(903)
    day = datetime(2026, 12, 3)  # all times here are UTC
    at = lambda text: day + timedelta(hours=int(text[:2]), minutes=int(text[3:5]), seconds=int(text[6:8]))
    # who was where: Pia and Tom work from home, the others come to the office
    vpn = [(at("05:09:12"), "FAIL", "omar", "203.0.113.77"), (at("05:09:20"), "FAIL", "omar", "203.0.113.77"), (at("05:10:03"), "FAIL", "mia", "203.0.113.77"),
           (at("05:12:44"), "ok", "mia", "203.0.113.77"), (at("06:31:09"), "ok", "pia", "198.51.100.8"), (at("06:58:47"), "FAIL", "tom", "198.51.100.21"),
           (at("06:59:02"), "ok", "tom", "198.51.100.21"), (at("11:40:30"), "ok", "pia", "198.51.100.8")]
    ends = [(at("05:41:10"), "mia", "203.0.113.77"), (at("11:02:51"), "pia", "198.51.100.8"), (at("15:20:18"), "pia", "198.51.100.8"), (at("15:47:33"), "tom", "198.51.100.21")]
    lines = [(t, f"{t:%Y-%m-%dT%H:%M:%SZ} LOGIN {result} account={who} from={ip}") for t, result, who, ip in vpn]
    lines += [(t, f"{t:%Y-%m-%dT%H:%M:%SZ} LOGOUT ok account={who} from={ip}") for t, who, ip in ends]
    lines = [text for _, text in sorted(lines)]
    lines.insert(6, "2026-12-03T06:44:")  # cut off
    vpn_log = "\n".join(lines) + "\n"

    normal = ["bike_photos.zip", "orders_december.xlsx", "shifts.xlsx", "price_list.pdf", "letter_template.docx", "repairs.xlsx", "newsletter.docx"]
    files = [(at("05:14:31"), "mia", "READ", "price_list.pdf"), (at("05:16:02"), "mia", "READ", "customers.xlsx"), (at("05:17:40"), "mia", "READ", "suppliers.xlsx"),
             (at("05:19:05"), "mia", "READ", "bank_details.xlsx"), (at("05:31:26"), "mia", "WRITE", "bank_details.xlsx"), (at("05:33:48"), "mia", "DELETE", "bank_details_old.xlsx")]
    start = {"pia": 6.6, "tom": 7.05, "sam": 7.3, "omar": 6.8, "mia": 7.2}
    for who, hour in start.items():
        for _ in range(rng.randint(9, 15)):
            t = day + timedelta(seconds=int((hour + rng.random() * 8) * 3600))
            files.append((t, who, rng.choice(["READ", "READ", "READ", "WRITE"]), rng.choice(normal)))
    files.append((at("08:24:15"), "mia", "READ", "bank_details.xlsx"))
    files.sort()
    out = []
    for t, who, what, name in files:
        written = t + timedelta(hours=1, minutes=FAST)
        out.append(f"[{written:%d/%b/%Y:%H:%M:%S} +0100] {who} {what} {name}")
    out.insert(20, "[03/Dec/2026:09")
    out.insert(41, "*** log rotated ***")
    files_log = "\n".join(out) + "\n"

    door = [(at("06:42:10"), "Omar", "side door", "in"), (at("06:58:30"), "Mia", "front door", "in"), (at("07:12:05"), "Sam", "front door", "in"), (at("11:03:44"), "Sam", "front door", "out"),
            (at("11:35:20"), "Sam", "front door", "in"), (at("11:10:12"), "Mia", "side door", "out"), (at("11:48:09"), "Mia", "side door", "in"),
            (at("15:32:00"), "Mia", "front door", "out"), (at("15:36:41"), "Sam", "front door", "out"), (at("16:20:55"), "Omar", "side door", "out")]
    door.sort()
    door_csv = "time,person,door,direction\n" + "".join(f"{t + timedelta(hours=1):%d.%m.%Y %H:%M:%S},{who},{where},{way}\n" for t, who, where, way in door)
    door_csv += "03.12.2026,,front door,\n"
    return {"vpn.log": vpn_log, "fileserver.log": files_log, "door.csv": door_csv}


CASE_9M = [
    ("intruder_ip", "Which address did the stranger come from?", lambda f: f["ip"], "Which VPN logins came long before Mia's badge? Look at the text behind \"from\"."),
    ("first_try", "At what time (UTC) was the very first try from this address? Write it like 14:05:09", lambda f: f["first_try"], "The first try was with another account. Print the events of everybody, not only mia."),
    ("got_in", "At what time (UTC) did the stranger get in? Write it like 14:05:09", lambda f: f["got_in"], "The first line of mia's timeline with LOGIN ok."),
    ("badge", "At what time (UTC) did Mia open the door of the office? Write it like 14:05:09", lambda f: f["badge"], "The first line of mia's timeline from the door. Is it in UTC already?"),
    ("files_before", "How many lines of the file server show the account mia BEFORE her badge at the door?", lambda f: f["files_before"], "Count the lines with fileserver above the first door line."),
    ("changed", "Which file did the account change (WRITE) in that time?", lambda f: f["changed"], "One of the lines says WRITE, and not READ."),
    ("wrong_order", "You forget that the file server's clock is 6 minutes fast. At what time (UTC) would the first file have been read? Write it like 14:05:09", lambda f: f["uncorrected"], "Take the time from the timeline, and add the 6 minutes again."),
    ("fact", "Which sentence is a fact from these logs?\n  a) Mia changed the bank details early in the morning   b) the account mia was used from another address before Mia came to the office   c) the stranger works for a competitor", lambda f: "b", "What does a log know: a person, a reason, or an account?"),
    ("next_step", "What does Omar do first?\n  a) check the new bank details by phone, and lock the account mia   b) write to the address 203.0.113.77   c) delete the three logs", lambda f: "a", "3k: stop the damage first, and keep the traces. 7k: money goes where the bank details say."),
]


def load_module(path: Path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def facts_9m() -> dict:
    """The answers of the case, from the reference program and the data that was just written."""
    folder = HERE / C9 / "9m_timeline"
    m = load_module(folder / "timeline.py")
    events = m.merge([m.load_vpn(folder / "vpn.log"), m.load_files(folder / "fileserver.log"), m.load_door(folder / "door.csv")])
    clock = lambda e: f"{e['time']:%H:%M:%S}"
    mia = [e for e in events if e["who"] == "mia"]
    got_in = next(e for e in mia if e["what"].startswith("LOGIN ok"))
    ip = got_in["what"].split()[-1]
    badge = next(e for e in mia if e["source"] == "door")
    before = [e for e in mia if e["source"] == "files" and e["time"] < badge["time"]]
    [changed] = [e["what"].split()[-1] for e in before if e["what"].startswith("WRITE")]
    first = before[0]["time"] + timedelta(minutes=FAST)
    return {"ip": ip, "first_try": clock(next(e for e in events if ip in e["what"])), "got_in": clock(got_in), "badge": clock(badge),
            "files_before": str(len(before)), "changed": changed, "uncorrected": f"{first:%H:%M:%S}"}


# ---------- 9n: a month of Harbor Bikes ----------
def table(header: list, rows: list) -> str:
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(header)
    writer.writerows(rows)
    return out.getvalue()


def data_9n() -> dict:
    rng = random.Random(911)
    first = datetime(2026, 11, 1)
    staff = {"omar": "192.0.2.12", "ruth": "192.0.2.13", "sam": "192.0.2.14", "tom": "192.0.2.15", "pia": "192.0.2.16", "mia": "192.0.2.17", "lea": "192.0.2.18", "ben": "192.0.2.19"}
    rows = []

    def add(when, account, address, result):
        rows.append((when, account, address, result))

    for d in range(30):
        day = first + timedelta(days=d)
        if day.weekday() < 5:
            for who, address in staff.items():
                if rng.random() < 0.92:
                    t = day + timedelta(hours=7, minutes=rng.randint(0, 90), seconds=rng.randint(0, 59))
                    for _ in range(rng.choice([0, 0, 0, 0, 1, 1, 2])):
                        add(t, who, address, "fail"); t += timedelta(seconds=rng.randint(4, 30))
                    add(t, who, address, "ok")
                    if rng.random() < 0.5:
                        add(day + timedelta(hours=12, minutes=rng.randint(20, 80), seconds=rng.randint(0, 59)), who, address, "ok")

    def burst(day, hour, account, address, count, step, ok=False):
        t = first + timedelta(days=day - 1, hours=hour)
        accounts = account if isinstance(account, list) else [account]
        for i in range(count):
            add(t, accounts[i % len(accounts)], address, "fail"); t += timedelta(seconds=rng.randint(step, step + 5))
        if ok:
            add(t, accounts[0], address, "ok")

    # harmless ones
    for day in (10, 11, 12):
        burst(day, 0.1, "backup", "192.0.2.200", 47, 1795)            # the password of the backup had been changed
    burst(2, 10, "test", "192.0.2.201", 30, 3)                        # the test of the alarm
    burst(18, 7.6, "ben", "192.0.2.19", 8, 9, ok=True)                # caps lock
    burst(25, 7.4, "lea", "192.0.2.18", 11, 12, ok=True)              # back from holiday
    burst(5, 13, "ruth", "198.51.100.40", 7, 15, ok=True)             # in a hotel
    # attacks
    names = ["admin", "root", "test", "info", "sam", "tom", "office", "scan", "=cmd()", "guest", "pia", "ruth"]
    burst(8, 2.2, names, "203.0.113.50", 60, 4)                       # many accounts, a few tries each
    burst(17, 3.4, "pia", "198.51.100.23", 66, 6, ok=True)            # one account, until it worked
    for day in (20, 21, 22):
        burst(day, 1, ["admin", "omar"], "203.0.113.140", 14, 1500)   # slow
    burst(28, 4, ["admin", "info", "root"], "198.51.100.90", 24, 5)
    rows.sort()
    logins = table(["time", "account", "address", "result"], [(f"{t:%Y-%m-%d %H:%M:%S}", *rest) for t, *rest in rows])

    checked = table(["day", "address", "result", "reason"], [
        ("2026-11-02", "192.0.2.201", "harmless", "the monthly test of this alarm"),
        ("2026-11-05", "198.51.100.40", "harmless", "Ruth was in a hotel, and called Omar"),
        ("2026-11-08", "203.0.113.50", "attack", "nobody here knows this address"),
        ("2026-11-10", "192.0.2.200", "harmless", "the backup still had its old password"),
        ("2026-11-11", "192.0.2.200", "harmless", "the backup still had its old password"),
        ("2026-11-12", "192.0.2.200", "harmless", "the backup still had its old password"),
        ("2026-11-17", "198.51.100.23", "attack", "Pia was asleep at that time"),
        ("2026-11-18", "192.0.2.19", "harmless", "Ben had caps lock on"),
        ("2026-11-25", "192.0.2.18", "harmless", "Lea came back from her holiday"),
    ])
    computers = table(["computer", "owner", "last_update"], [
        ("PC-07", "Sam", "2026-11-24"), ("PC-08", "Tom", "2026-11-25"), ("PC-09", "Pia", "2026-10-31"), ("PC-10", "Mia", "2026-11-24"), ("LAPTOP-02", "Lea", "2026-08-19"),
        ("LAPTOP-03", "Ruth", "2026-11-11"), ("FS01", "Omar", "2026-11-22"), ("WEB01", "Omar", "2026-11-29"), ("TILL-1", "the shop", "2026-06-02"), ("TILL-2", "the shop", "2026-10-30")])
    mails = [("phishing", "yes"), ("phishing", "no"), ("harmless", "no"), ("phishing", "no"), ("harmless", "yes"), ("advertising", "no"), ("phishing", "no"), ("advertising", "no"),
             ("harmless", "no"), ("phishing", "yes"), ("phishing", "no"), ("advertising", "yes"), ("harmless", "no"), ("phishing", "no")]
    people = ["Sam", "Tom", "Pia", "Mia", "Lea", "Ben"]
    mail_rows = [(f"2026-11-{2 + 2 * i:02d}", people[(i * 5) % 6], result, clicked) for i, (result, clicked) in enumerate(mails)]
    return {"logins.csv": logins, "checked.csv": checked, "computers.csv": computers, "mails.csv": table(["day", "reported_by", "result", "clicked"], mail_rows)}


# ---------- 9o ----------
def data_9o() -> dict:
    rng = random.Random(915)
    day = datetime(2026, 12, 7)
    ports = [21, 22, 23, 25, 80, 110, 139, 143, 443, 445, 1433, 3306, 3389, 5900, 8080, 8443]
    rows = []
    for source, count, choice in (("203.0.113.61", 44, ports), ("198.51.100.7", 61, [3389]), ("203.0.113.8", 23, [22, 23]), ("198.51.100.130", 23, [80, 443, 8080]),
                                  ("192.0.2.44", 9, [25]), ("203.0.113.200", 14, ports[:12]), ("198.51.100.9", 2, [445])):
        for i in range(count):
            rows.append((day + timedelta(seconds=rng.randint(0, 86399)), source, choice[i % len(choice)], "blocked"))
    for source in ("192.0.2.12", "192.0.2.14", "192.0.2.15", "203.0.113.8"):
        for _ in range(rng.randint(25, 40)):
            rows.append((day + timedelta(seconds=rng.randint(25000, 61000)), source, rng.choice([80, 443, 443]), "allowed"))
    rows.sort()
    a1 = table(["time", "source", "port", "action"], [(f"{t:%Y-%m-%d %H:%M:%S}", s, p, a) for t, s, p, a in rows])

    printers = ["P1", "P2", "P3", "P4", "P5", "P6"]
    rows = []
    for person, jobs, choice in (("Tom", 12, ["P1"]), ("Mia", 9, ["P2", "P3"]), ("Sam", 14, printers), ("Pia", 6, ["P2"]), ("Ben", 5, printers[:5]), ("Lea", 3, ["P4"])):
        for i in range(jobs):
            rows.append((day + timedelta(seconds=rng.randint(25000, 61000)), person, choice[i % len(choice)], rng.randint(1, 30), "done"))
    rows += [(day + timedelta(hours=9, minutes=5), "Pia", "P2", 40, "failed"), (day + timedelta(hours=9, minutes=9), "Lea", "P4", 200, "failed")]
    rows.sort()
    total = {}
    for _, person, _, pages, state in rows:
        if state == "done":
            total[person] = total.get(person, 0) + pages
    rows.append((day + timedelta(hours=17, minutes=30), "Lea", "P4", total["Pia"] - total["Lea"], "done"))  # a tie: Lea and Pia
    assert total["Pia"] > total["Lea"]
    b1 = table(["time", "person", "printer", "pages", "state"], [(f"{t:%Y-%m-%d %H:%M:%S}", *rest) for t, *rest in rows])

    def story(events: list, line) -> str:
        out = [line(day + timedelta(hours=float(h), seconds=i * 7), who, extra, result) for i, (h, who, extra, result) in enumerate(events)]
        out.insert(4, out[4][:19])
        out.insert(12, "--- restart ---")
        return "\n".join(out) + "\n"

    A, B, X, Y = "192.0.2.14", "192.0.2.17", "203.0.113.9", "198.51.100.77"
    a_events = [(0.2, "mia", X, "FAIL")] * 3 + [(0.3, "sam", X, "FAIL")] * 6 + [(0.5, "sam", X, "ok")] + [(7, "mia", B, "FAIL")] * 2 + [(7.1, "mia", B, "ok")] + [(7.4, "tom", A, "ok")]
    a_events += [(8, "pia", A, "FAIL")] * 4 + [(8.1, "pia", A, "ok")] + [(8.2, "pia", A, "FAIL")] * 2 + [(9, "pia", A, "ok")] + [(13, "admin", Y, "FAIL")] * 15 + [(20, "tom", Y, "FAIL")] * 5 + [(20.5, "tom", Y, "ok")]
    a2 = story(a_events, lambda t, who, ip, result: f"[{t + timedelta(hours=1):%d/%b/%Y %H:%M:%S} +0100] login user={who} ip={ip} result={result}")
    b_events = [(0.6, "0412", "lab", "denied")] * 2 + [(1, "0077", "lab", "denied")] * 7 + [(1.4, "0077", "lab", "open")] + [(6, "0301", "front", "open")] + [(6.5, "0412", "front", "open")] + [(9, "0301", "lab", "denied")] * 3
    b_events += [(9.1, "0301", "front", "open")] + [(9.2, "0301", "lab", "denied")] * 4 + [(9.5, "0301", "front", "open")] + [(12, "0555", "server room", "denied")] * 12 + [(21, "0412", "server room", "denied")] * 5 + [(21.2, "0412", "server room", "open")]
    b2 = story(b_events, lambda t, badge, door, result: f"{t + timedelta(hours=1):%Y-%m-%dT%H:%M:%S}+0100 | badge {badge} | {door} | {result}")
    return {"a1_firewall.csv": a1, "b1_printer.csv": b1, "a2_logins.log": a2, "b2_door.log": b2}


def main() -> None:
    for folder, data in (("9m_timeline", data_9m()), ("9n_monthly_report", data_9n()), ("9o_assessment", data_9o())):
        for name, text in data.items():
            for root in (COURSE, HERE):
                write(root, f"{C9}/{folder}/{name}", text)
    facts = facts_9m()
    case = [(key, question, answer(facts), hint) for key, question, answer, hint in CASE_9M]
    for root, reference in ((COURSE, False), (HERE, True)):
        for folder, questions in QUIZ.items():
            write(root, f"{C9}/{folder}/quiz.txt", answers_file(folder[:2], questions, reference))
        write(root, f"{C9}/9m_timeline/case.txt", answers_file("9m", case, reference))
        for version, questions in ASSESSMENT.items():
            assert all(hint[2] == ":" for *_, hint in questions), "every hint starts with a lesson id"
            write(root, f"{C9}/9o_assessment/quiz_{version}.txt", answers_file("9o", questions, reference))
    print(f"wrote {len(QUIZ)} quizzes, the case of 9m and {len(ASSESSMENT)} versions of the assessment into {COURSE} and {HERE}")


if __name__ == "__main__":
    main()
