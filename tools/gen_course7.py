"""Generate course7-practicalSecurity's question files, logs and other practice files into BOTH repos (deterministic).

    python tools/gen_course7.py ../MiloCyberCourse

Same format as gen_course01.py. Every company, person, log and message is made up: names end in .example, and the public addresses are from
the ranges reserved for documentation. Answers about a log are counted in that log here, never typed in.
Re-running it overwrites these files, so run it only on upstream, never on a learner's fork.
"""
import csv
import hashlib
import io
import random
import sys
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path

from gen_course01 import SOL, answers_file, write

COURSE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else SOL.parent / "MiloCyberCourse"
C = "courses/course7-practicalSecurity"
NOTE = "(Made up for this course: no real people, companies or messages.)\n\n"


def ask(key: str, question: str, right: str, *wrong: str, hint: str) -> tuple:
    """A multiple-choice question. The right choice comes first here; the learner sees them in another (fixed) order."""
    options = [right, *wrong]
    random.Random(question).shuffle(options)
    line = "   ".join(f"{chr(97 + n)}) {option}" for n, option in enumerate(options))
    return key, f"{question}\n  {line}", chr(97 + options.index(right)), hint


def table(header: str, rows: list[tuple]) -> str:
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(header.split(","))
    writer.writerows(rows)
    return out.getvalue()


STAFF = {"mia": "10.20.5.31", "tom": "10.20.5.32", "pia": "10.20.5.33", "ruth": "10.20.5.34",
         "sam": "10.20.5.35", "lena": "10.20.5.36", "omar": "10.20.5.37", "kim": "10.20.5.38"}


# ---------- 7a: links ----------
LOOKALIKE = "xn--" + "co\u0430stbank".encode("punycode").decode()  # with a Cyrillic letter that looks like an a
LINKS = [
    "https://www.coastbank.example/login",
    "https://coastbank.example.account-check.example/login",
    "https://coastbank.example@203.0.113.9/login",
    f"https://{LOOKALIKE}.example/login",
    "https://news.harborbikes.example/go?to=https%3A%2F%2Fcoastbank-login.example%2Fstart",
    "https://help.coastbank.example/account-check/login.html?from=coastbank-login.example",
]

# ---------- 7b: mails ----------
MAIL_1 = NOTE + """\
Return-Path: <orders@parts-pedals.example>
Authentication-Results: mail.harborbikes.example; spf=pass; dkim=pass; dmarc=pass
Date: Mon, 07 Dec 2026 09:12:44 +0000
From: Parts & Pedals <orders@parts-pedals.example>
Reply-To: orders@parts-pedals.example
To: tom@harborbikes.example
Subject: Your order 4471 is on its way
Attachment: packing-list-4471.pdf

Hello Tom,
Your order left our warehouse this morning. The packing list is attached.
"""
MAIL_2 = NOTE + """\
Return-Path: <bounce@bulk-sender.example>
Authentication-Results: mail.harborbikes.example; spf=fail; dkim=none; dmarc=fail
Date: Mon, 07 Dec 2026 16:48:10 +0000
From: Ruth Harbor <ruth@harborbikes.example>
Reply-To: ruth.harbor@quick-post.example
To: pia@harborbikes.example
Subject: Payment today, please

Pia, a supplier is waiting for 4,800. Can you pay it before five? Reply to me and I'll send you the account number.
I'm in meetings all afternoon, so please don't call.
Ruth
"""
MAIL_3 = NOTE + """\
Return-Path: <hr@harborbikes-staff.example>
Authentication-Results: mail.harborbikes.example; spf=pass; dkim=pass; dmarc=pass
Date: Tue, 08 Dec 2026 08:03:27 +0000
From: Harbor Bikes HR <hr@harborbikes-staff.example>
Reply-To: hr@harborbikes-staff.example
To: mia@harborbikes.example
Subject: New salary table 2027
Attachment: salary-table-2027.docm

Hi Mia,
The new salary table is attached. If it looks empty, click "Enable Content" at the top.
"""

# ---------- 7d: certificates ----------
CERTS = NOTE + """\
Today is 8 December 2026. In each case, somebody went to the address in the first line, and this is the certificate that the browser got.

=== Certificate 1 ===
Address:      https://shop.harborbikes.example
Issued to:    shop.harborbikes.example
Also valid for: www.harborbikes.example, harborbikes.example
Issued by:    Northwind Trust CA 2
Valid from:   3 October 2026
Valid until:  1 January 2027

=== Certificate 2 ===
Address:      https://mail.harborbikes.example
Issued to:    mail.harborbikes.example
Issued by:    Northwind Trust CA 2
Valid from:   5 September 2026
Valid until:  4 December 2026

=== Certificate 3 ===
Address:      https://coastbank.example
Issued to:    *.freewebspace.example
Issued by:    Northwind Trust CA 2
Valid from:   20 November 2026
Valid until:  18 February 2027

=== Certificate 4 ===
Address:      https://10.20.5.1  (the office router)
Issued to:    router
Issued by:    router
Valid from:   1 January 2024
Valid until:  1 January 2034

=== Certificate 5 ===
Address:      https://coastbank-login.example
Issued to:    coastbank-login.example
Issued by:    Northwind Trust CA 2
Valid from:   7 December 2026
Valid until:  7 March 2027
"""

# ---------- 7e: did it change? ----------
SITE = {
    "index.html": "<h1>Harbor Bikes</h1>\n<p>Open from Tuesday to Saturday, 9:00 to 17:30.</p>\n<a href=\"pay.html\">Pay an invoice</a>\n",
    "about.html": "<h1>About us</h1>\n<p>We have repaired bikes at the harbor since 1987.</p>\n",
    "prices.html": "<h1>Prices</h1>\n<p>Small service: 45. Big service: 95. New tire: 20 plus the tire.</p>\n",
    "pay.html": "<h1>Pay an invoice</h1>\n<p>Our account at Coastbank: 4410 2277 9035</p>\n<p>Please write the invoice number with your payment.</p>\n",
    "style.css": "h1 { color: navy; }\np { font-family: sans-serif; }\n",
    "contact.html": "<h1>Contact</h1>\n<p>Harbor Street 12, or call 555-0112.</p>\n",
    "robots.txt": "User-agent: *\nAllow: /\n",
}
NOW = dict(SITE)
NOW["pay.html"] = SITE["pay.html"].replace("4410 2277 9035", "4410 2277 9085")
del NOW["robots.txt"]
NOW["help.php"] = "This file only stands in for a program that lets somebody in from outside. It does nothing.\n"


def baseline(files: dict[str, str]) -> str:
    return "".join(f"{hashlib.sha256(text.encode()).hexdigest()}  {name}\n" for name, text in sorted(files.items()))


# ---------- 7f: permissions ----------
PERMISSIONS = NOTE + """\
The shared folders of Harbor Bikes. HARBOR is the name of the company's network.
F = full control, M = modify (read, change, delete), RX = read and open, R = read. (DENY) beats everything else.

S:\\Finance          HARBOR\\Finance:(M)
                    HARBOR\\Directors:(RX)
                    HARBOR\\Admins:(F)

S:\\Templates        HARBOR\\Everyone:(M)
                    HARBOR\\Admins:(F)

S:\\Workshop         HARBOR\\Workshop:(M)
                    HARBOR\\Everyone:(RX)
                    HARBOR\\Trainees:(DENY)(W)
                    HARBOR\\Admins:(F)

S:\\Salaries         HARBOR\\Directors:(M)
                    HARBOR\\lena:(M)
                    HARBOR\\Admins:(F)

Who is in which group

Finance     pia
Directors   ruth
Workshop    tom, sam, kim
Trainees    kim
Admins      omar
Everyone    all accounts

Notes: lena did the salaries until June. Since then she works in the shop.
"""
DENIED = NOTE + """\
From the logs of the file server and the web shop, 9 December 2026.

n1   09:02:11  tom    login failed: wrong password
n2   09:14:30  sam    open S:\\Salaries\\2026.xlsx: access denied
n3   10:20:05  -      GET /orders            401 Unauthorized
n4   10:21:40  mia    GET /admin/users       403 Forbidden
n5   11:05:52  kim    login failed: the code from the phone was not right
"""


# ---------- 7g: a week of logins ----------
def week_of_logins() -> list[tuple]:
    rng, rows = random.Random(7), []
    monday = datetime(2026, 12, 7)

    def add(when, account, result, reason, address):
        rows.append((when.strftime("%Y-%m-%d %H:%M:%S"), account, result, reason, address))

    for day in range(5):
        for account, address in STAFF.items():
            for hour in (8, 13):
                when = monday + timedelta(days=day, hours=hour, minutes=rng.randrange(0, 40), seconds=rng.randrange(60))
                if rng.random() < 0.16:
                    add(when, account, "failed", "wrong password", address)
                    when += timedelta(seconds=rng.randrange(6, 25))
                add(when, account, "ok", "", address)
        for hour in range(24):  # a program with an old password: noisy, and not an attack
            if (day, hour) >= (1, 15):
                add(monday + timedelta(days=day, hours=hour, seconds=5), "backup", "failed", "password expired", "10.20.5.9")
            elif hour == 2:
                add(monday + timedelta(days=day, hours=hour, seconds=5), "backup", "ok", "", "10.20.5.9")
    when = monday + timedelta(days=1, hours=2, minutes=14)
    for _ in range(64):
        when += timedelta(seconds=rng.randrange(1, 4))
        add(when, "admin", "failed", "wrong password", "203.0.113.50")
    when = monday + timedelta(days=2, hours=21, minutes=5)
    for account in STAFF:
        when += timedelta(minutes=rng.randrange(9, 14), seconds=rng.randrange(60))
        hit = account == "lena"
        add(when, account, "ok" if hit else "failed", "" if hit else "wrong password", "198.51.100.23")
    return sorted(rows)


WEEK = week_of_logins()
FAILED = [row for row in WEEK if row[2] == "failed"]
BY_ACCOUNT = Counter(row[1] for row in FAILED)
OUTSIDE = [row for row in WEEK if not row[4].startswith("10.20.5.")]
GUESSER = Counter(row[4] for row in OUTSIDE if row[2] == "failed").most_common(1)[0]
SPRAY = [row for row in OUTSIDE if row[4] != GUESSER[0]]
HIT = next(row for row in SPRAY if row[2] == "ok")


# ---------- 7h: names that were asked for ----------
def name_log() -> list[tuple]:
    rng, rows = random.Random(8), []
    start = datetime(2026, 12, 9, 10, 0, 0)
    normal = ["www.harborbikes.example", "mail.harborbikes.example", "www.coastbank.example", "parts-pedals.example", "news.example",
              "cdn.news.example", "weather.example", "maps.example", "time.example", "updates.example"]
    for _ in range(70):
        account = rng.choice(list(STAFF))
        rows.append((start + timedelta(seconds=rng.randrange(1800)), STAFF[account], rng.choice(normal)))
    for n in range(20):
        code = "".join(rng.choice("abcdefghjkmnpqrstuvwxyz23456789") for _ in range(12))
        rows.append((start + timedelta(seconds=20 + 90 * n), STAFF["sam"], f"{code}.sync-metrics.example"))
    return [(when.strftime("%H:%M:%S"), address, name) for when, address, name in sorted(rows)]


NAMES = name_log()
BEACON = [row for row in NAMES if row[2].endswith("sync-metrics.example")]
PAGE = NOTE + """\
The Network tab of the browser, after opening https://news.example/today (shortened).

status  method  host                       file              size
200     GET     news.example               today             18 KB
200     GET     cdn.news.example           style.css          6 KB
200     GET     cdn.news.example           bridge.jpg       240 KB
301     GET     news.example               logo.png           0 KB   (moved to cdn.news.example)
200     GET     cdn.news.example           logo.png           9 KB
404     GET     news.example               old-banner.gif     1 KB
200     GET     tracker.ad-market.example  pixel.gif?page=today&visitor=81f3    1 KB
200     POST    stats.count-it.example     visit              1 KB
"""

# ---------- 7i: updates ----------
INVENTORY = [("PC-MIA", "PageReader", "11.4", "no"), ("PC-TOM", "PageReader", "11.10", "no"), ("PC-PIA", "PageReader", "11.9", "no"),
             ("WEB01", "ShopEngine", "4.2.1", "yes"), ("FS01", "FileShare Server", "8.0", "no"), ("VPN01", "GateKeeper VPN", "3.1.7", "yes"),
             ("PC-RUTH", "TinyPaint", "2.0", "no"), ("PC-SAM", "PageReader", "11.8", "no")]
ADVISORIES = NOTE + """\
Real warnings have a number like CVE-2026-12345. These are made up, so they start with EX.

EX-2026-01   PageReader, all versions before 11.9
             Opening a prepared PDF lets an attacker run a program.
             Score 7.8 (high). No attacks known yet. Fixed in 11.9.

EX-2026-02   GateKeeper VPN, all versions before 3.1.9
             Anybody who can reach the login page can get in, without a password.
             Score 9.8 (critical). ATTACKERS ARE USING THIS NOW. Fixed in 3.1.9.

EX-2026-03   ShopEngine, versions 5.0 to 5.3
             A visitor can read other people's orders.
             Score 8.6 (high). Attackers are using this now. Fixed in 5.4.

EX-2026-04   TinyPaint, all versions before 2.1
             The program closes when it opens a broken picture.
             Score 3.3 (low). No attacks known. Fixed in 2.1.

EX-2026-05   FileShare Server, all versions before 8.2
             Somebody with an account can read files of other people.
             Score 6.5 (medium). No attacks known. Fixed in 8.2.
"""


def version(text: str) -> tuple[int, ...]:
    return tuple(int(part) for part in text.split("."))


OLD_READERS = [name for name, program, v, _ in INVENTORY if program == "PageReader" and version(v) < (11, 9)]

# ---------- 7j: one timeline ----------
SOURCES = NOTE + """\
What happened on 10 December 2026? Three sources, three clocks.

THE MAIL SERVER (writes UTC)
2026-12-10 08:12:30Z  delivered   to=sam@harborbikes.example  subject="Your parcel could not be delivered"
2026-12-10 08:31:05Z  delivered   to=omar@harborbikes.example  from=sam  subject="Strange program on my PC"

THE FILE SERVER FS01 (writes local time, which is UTC + 1 hour in December)
2026-12-10 09:19:40   login ok      user=sam   from=10.20.5.35
2026-12-10 09:24:15   file read     user=sam   file=S:\\Workshop\\suppliers.xlsx
2026-12-10 09:35:50   account off   user=sam   by=omar

THE FIREWALL (writes UTC, but its clock is exactly 4 minutes fast)
2026-12-10 08:20:10Z  allowed   10.20.5.35 -> 198.51.100.80 port 443   (first time that anybody goes to this address)
2026-12-10 08:30:25Z  allowed   10.20.5.35 -> 198.51.100.80 port 443   sent 2 MB
2026-12-10 08:41:30Z  blocked   10.20.5.35 -> 198.51.100.80 port 443   (new rule, made by omar)
"""


def to_utc(text: str, hours: int = 0, minutes: int = 0) -> str:
    return (datetime.strptime(text, "%H:%M:%S") - timedelta(hours=hours, minutes=minutes)).strftime("%H:%M:%S")


def clock(text: str) -> str:
    return f"{text} | {text.lstrip('0')} | {text}Z"


# ---------- 7k: the project ----------
CASE_MAIL = NOTE + """\
Return-Path: <no-reply@harborbikes-mail.example>
Authentication-Results: mail.harborbikes.example; spf=pass; dkim=pass; dmarc=pass
Date: Mon, 14 Dec 2026 09:41:12 +0000
From: IT Helpdesk <no-reply@harborbikes-mail.example>
To: pia@harborbikes.example
Subject: Your mailbox is 98% full

Dear user,
Your mailbox is almost full. Log in within 24 hours to keep receiving mail:
https://mail.harborbikes.example.harborbikes-mail.example/login
"""
CASE_CERT = NOTE + """\
The certificate of the page behind the link, as the browser showed it on 14 December 2026.

Issued to:    mail.harborbikes.example.harborbikes-mail.example
Issued by:    Northwind Trust CA 2
Valid from:   13 December 2026
Valid until:  13 March 2027
"""
CASE_LOG = NOTE + """\
All times are UTC. Office computers have addresses that start with 10.20.5.

THE WEB FILTER OF THE OFFICE
2026-12-14 09:52:07  pia     10.20.5.33  GET   mail.harborbikes.example.harborbikes-mail.example/login   200
2026-12-14 09:52:49  pia     10.20.5.33  POST  mail.harborbikes.example.harborbikes-mail.example/login   302

THE FILE SERVER FS01
2026-12-14 08:02:18  login ok       user=pia    from=10.20.5.33
2026-12-14 08:05:44  login ok       user=tom    from=10.20.5.32
2026-12-14 10:07:31  login ok       user=pia    from=203.0.113.88
2026-12-14 10:09:02  access denied  user=pia    file=S:\\Salaries\\2026.xlsx
2026-12-14 10:11:26  file read      user=pia    file=S:\\Finance\\customers-unpaid.xlsx
2026-12-14 10:16:50  file changed   user=pia    file=S:\\Templates\\invoice.docx
2026-12-14 10:18:03  logout         user=pia    from=203.0.113.88
2026-12-14 13:30:12  file read      user=tom    file=S:\\Templates\\invoice.docx
2026-12-14 13:34:55  mail sent      user=tom    to=info@bay-cycling.example  attachment=invoice-2291.pdf
2026-12-14 14:02:20  mail sent      user=tom    to=club@northshore.example   attachment=invoice-2292.pdf
2026-12-15 08:20:41  phone note     tom: "Bay Cycling asks why our bank account number is new"
"""
TEMPLATES = {"invoice.docx": "invoice template, account 4410 2277 9035", "letter.docx": "letter template", "offer.docx": "offer template",
             "label.docx": "label template"}
TEMPLATES_NOW = TEMPLATES | {"invoice.docx": "invoice template, account 9912 0040 1187"}
CASE_HASHES = NOTE + "The folder S:\\Templates\n\nOn 1 December (from the backup)\n" + baseline(TEMPLATES) + "\nOn 15 December\n" + baseline(TEMPLATES_NOW)


# ---------- 7l: the assessment's logs ----------
def small_log(seed: int, day: str, guess_from: str, guess_on: str, tries: int, spray_from: str, hit: str) -> list[tuple]:
    rng, rows = random.Random(seed), []
    start = datetime.strptime(day, "%Y-%m-%d")
    add = lambda when, *rest: rows.append((when.strftime("%Y-%m-%d %H:%M:%S"), *rest))  # noqa: E731
    for account, address in STAFF.items():
        when = start + timedelta(hours=8, minutes=rng.randrange(45), seconds=rng.randrange(60))
        if rng.random() < 0.3:
            add(when, account, "failed", "wrong password", address)
            when += timedelta(seconds=rng.randrange(5, 20))
        add(when, account, "ok", "", address)
    when = start + timedelta(hours=3, minutes=20)
    for _ in range(tries):
        when += timedelta(seconds=rng.randrange(1, 4))
        add(when, guess_on, "failed", "wrong password", guess_from)
    when = start + timedelta(hours=19)
    for account in STAFF:
        when += timedelta(minutes=rng.randrange(7, 15), seconds=rng.randrange(60))
        add(when, account, "ok" if account == hit else "failed", "" if account == hit else "wrong password", spray_from)
    return sorted(rows)


LOG_A = small_log(21, "2026-12-16", "203.0.113.140", "administrator", 37, "198.51.100.77", "kim")
LOG_B = small_log(22, "2026-12-17", "198.51.100.200", "root", 52, "203.0.113.31", "omar")
FILES_A = {"menu.html": "a", "order.html": "b", "pay.html": "c", "terms.html": "d", "logo.svg": "e"}
FILES_B = {"home.html": "f", "hours.html": "g", "login.html": "h", "news.html": "i", "map.svg": "j"}


def folder_story(before: dict, changed: str, gone: str, new: str) -> str:
    now = {k: v for k, v in before.items() if k != gone} | {changed: "other", new: "new"}
    return NOTE + "The hashes of a website's files.\n\nOn 1 December (known good)\n" + baseline(before) + "\nToday\n" + baseline(now)


def case(letter: str, log: list[tuple], guess_from: str, guess_on: str, spray_from: str, changed: str, new: str, link: str, owner: str, local: str) -> list[tuple]:
    failed = [r for r in log if r[2] == "failed"]
    hit = next(r for r in log if r[4] == spray_from and r[2] == "ok")
    return [
        ("c1", f"Read logins-{letter}.csv. How many logins failed in all?", str(len(failed)), "7g: filter on failed, and count."),
        ("c2", "Which account has the most failed logins?", guess_on, "7g: count per account."),
        ("c3", "From which address did those come?", guess_from, "7g: look at the last column."),
        ("c4", "Did that attacker get in? (yes or no)", "no", "7g: is there a line with ok from that address?"),
        ("c5", "Another address tried many accounts, once each. Which address?", spray_from, "7g: filter on addresses that don't start with 10.20.5."),
        ("c6", "Which account did it get into?", hit[1], "7g: the line with ok from that address."),
        ("c7", "At what time? (Like 19:05:30.)", clock(hit[0][11:]), "7g: the same line."),
        ("c8", f"Read hashes-{letter}.txt. Which file was changed?", changed, "7e: the same name, with another hash."),
        ("c9", "Which file is new?", new, "7e: it isn't in the first list."),
        ("c10", f"A link in a message: {link}\nWhich registered name does it really go to?", owner, "7a: find the host first, then read it from the right."),
        ("c11", f"The office is on UTC + 1 hour. Something happened at {local} office time. What time is that in UTC?", clock(to_utc(local, hours=1)), "7j: take the hour away."),
    ]


FILES = {
    "7a_links/answers.txt": [
        ("q1", "Read links.txt. Don't visit the links: take them apart. Which registered name owns link 1? (Two parts, like shop.example.)", "coastbank.example", "The host's last two parts."),
        ("q2", "Link 2?", "account-check.example", "The host ends at the first single slash. Read it from the right."),
        ("q3", "Link 3 has no registered name. To which address does it really go?", "203.0.113.9", "Everything before the @ is only a user name."),
        ("q4", "Link 4: which four characters show that this name has special letters in it?", "xn--", "Look at the start of the host."),
        ("q5", "Link 5 opens a page of Harbor Bikes first. To which registered name does that page send you on?", "coastbank-login.example", "Look after the ?. The tool turns %3A%2F%2F back into ://"),
        ("q6", "Link 6: which registered name owns it?", "coastbank.example", "Only the host counts, not the words in the path or after the ?."),
        ("q7", "Which two links are what they seem to be: pages of the real Coastbank? Write two numbers, like 2 and 3.", "1 and 6 | 1, 6 | 1,6 | 1 6 | 6 and 1", "Which ones belong to coastbank.example?"),
        ("q8", "Write link 2's host safely, so that nobody can click it by accident: put square brackets around every dot.", "coastbank[.]example[.]account-check[.]example | hxxps://coastbank[.]example[.]account-check[.]example | hxxps://coastbank[.]example[.]account-check[.]example/login", "Part 4 of the idea: name[.]example"),
        ask("q9", "A link starts with https and has a lock. What does that tell you?", "only that the connection is encrypted, to whoever owns that name", "that the site is honest", "that the bank checked it", hint="2g: what does the lock prove?"),
    ],
    "7b_email_headers/answers.txt": [
        ("q1", "Mail 1: which domain sent it? (From the From line.)", "parts-pedals.example", "The part after the @."),
        ask("q2", "Mail 1: what do you do with it?", "nothing special: the domain fits, the checks passed, and Tom had ordered something", "report it as phishing", "delete it: attachments are always dangerous", hint="Compare From, Reply-To and the results. Does it ask for anything strange?"),
        ("q3", "Mail 2 seems to come from Ruth. To which domain does your answer really go?", "quick-post.example", "Which line decides where an answer goes?"),
        ("q4", "Mail 2: what is the result of the dmarc check?", "fail", "Look at Authentication-Results."),
        ask("q5", "What does that result mean here?", "the message says harborbikes.example, but it wasn't sent by that domain's mail servers", "Ruth typed the wrong password", "the attachment has a virus", hint="The idea, part 2."),
        ("q6", "Mail 3 passed all three checks. Which domain did they check?", "harborbikes-staff.example", "The part after the @ in the From line. Is it the company's own domain?"),
        ask("q7", "So is mail 3 safe?", "no: the checks only prove that it really comes from harborbikes-staff.example, and anybody can register that name", "yes: three times pass", "yes: it's from HR", hint="The idea, part 2: what does pass NOT say?"),
        ("q8", "Mail 3: what is the extension of the attachment?", ".docm | docm", "The last part of the file name (0b)."),
        ask("q9", "What is special about that kind of file?", "it's a document that can contain a small program (a macro)", "it's an empty document", "it can only be opened by HR", hint="The idea, part 3: the m at the end."),
        ask("q10", "Pia gets mail 2. What does she do?", "she calls Ruth on the number she already has, and reports the mail", "she answers, and asks if it's really Ruth", "she pays: Ruth is the director", hint="3h: check it in a way that the sender doesn't control."),
    ],
    "7c_passwords/answers.txt": [
        ("q1", "How many different passwords of 8 small letters are there? Use the guess command (8 places, 26 possibilities).", f"{26**8} | {26**8:,}", "py desk.py guess 8 26"),
        ask("q2", "Which of these has more possibilities, if both are random?", "12 small letters", "8 characters of every kind (95 possibilities each)", hint="Compare: guess 12 26 and guess 8 95."),
        ("q3", "Five random words from a list of 7776 words: how many digits does the number of possibilities have?", str(len(str(7776**5))), "py desk.py guess 5 7776, then count the digits without the commas."),
        ask("q4", "\"Winter2026!\" has 11 characters, with a capital, digits and a sign. Is it strong?", "no: a season, a year and a sign are among the first things that attackers try", "yes: it has all four kinds of characters", "yes: it has more than 8 characters", hint="The idea, part 2: is it random?"),
        ("q5", "Read accounts.txt. Which person's password would be guessed first? Write the name.", "sam", "Which one is on every list of common passwords (3g)?"),
        ("q6", "Which person uses the same password for two accounts?", "tom", "Look for the same text twice."),
        ask("q7", "Why is that a problem, even with a strong password?", "if one website leaks it, the attacker tries it on the other one too", "the two websites will notice each other", "it isn't a problem", hint="The idea, part 3."),
        ("q8", "Whose password is the strongest? Write the name.", "mia", "Long, and chosen by chance."),
        ask("q9", "A company makes everybody choose a new password every month. What usually happens?", "people choose weaker ones, like Harbor01, Harbor02, Harbor03", "nobody can ever break in", "passwords get longer every month", hint="The idea, part 4."),
        ask("q10", "What helps most when a password has leaked anyway?", "a second factor (MFA)", "a capital letter", "a longer user name", hint="3g: something you have."),
    ],
    "7d_certificates/answers.txt": [
        ask("q1", "Read certificates.txt. What is wrong with certificate 1?", "nothing", "it has expired", "it's for another name", "it signed itself", hint="Name, dates, issuer: check all three."),
        ask("q2", "Certificate 2?", "it has expired", "nothing", "it's for another name", "it signed itself", hint="Compare the last date with today, 8 December 2026."),
        ask("q3", "Certificate 3?", "it's for another name", "nothing", "it has expired", "it signed itself", hint="Compare the address with \"Issued to\"."),
        ask("q4", "Certificate 4?", "it signed itself", "nothing", "it has expired", "it isn't valid yet", hint="Who issued it?"),
        ask("q5", "Certificate 5 has no mistakes at all. Is the site honest?", "you can't tell: the certificate only proves the name, and the name isn't the bank's", "yes: the certificate is fine", "no: a certificate that's one day old is always false", hint="The idea, part 3."),
        ask("q6", "What is remarkable about the date of certificate 5?", "it was made yesterday: false sites are often brand new", "it's valid for ten years", "it has expired", hint="Compare \"Valid from\" with today."),
        ask("q7", "Which two problems could both make your browser warn about EVERY website?", "your computer's clock is wrong, or something in between replaces the certificates", "your screen is too small, or the Wi-Fi is slow", "you have too many tabs, or an old mouse", hint="The idea, part 2: all sites at once means that the problem is on your side."),
        ask("q8", "A customer gets a warning on your own web shop: expired. What do you tell them?", "don't continue. We'll replace the certificate today", "just click on Continue", "use another browser", hint="If you teach people to click warnings away, what will they do on a false site?"),
        ("q9", "For how many days does certificate 1 still work? Count from today, 8 December, up to and including 31 December.", "24", "8 to 31 December, both included."),
    ],
    "7e_did_it_change/answers.txt": [
        ("q1", "How many files are in baseline.txt?", str(len(SITE)), "One line per file."),
        ("q2", "Compare the hashes of the folder website with baseline.txt. Which file was changed?", "pay.html", "The same name, with a different hash."),
        ("q3", "Which file is gone?", "robots.txt", "It's in baseline.txt, but not in the folder."),
        ("q4", "Which file is new?", "help.php", "It's in the folder, but not in baseline.txt."),
        ("q5", "Open the changed file, and compare it with pay-original.txt. Which digit is it now, where it used to be a 3?", "8", "Look at the last group of the account number."),
        ask("q6", "Why would an attacker change only that?", "customers would pay into the attacker's account, and nobody would notice at first", "to make the page load faster", "to annoy the owner", hint="What happens with the next payment?"),
        ask("q7", "The new file is a program that nobody at the shop knows. What do you do FIRST?", "keep a copy as evidence, and report it", "open it in the browser to see what it does", "rename it", hint="3k: contain, and don't destroy evidence."),
        ask("q8", "Where should baseline.txt be kept?", "on another computer, where somebody who gets into the website can't change it", "in the same folder as the website", "nowhere: you can always make a new one", hint="If the attacker can change the file, can they change the list as well?"),
        ask("q9", "Which part of CIA do you check with this?", "integrity", "confidentiality", "availability", hint="3a: is it still right, and not secretly changed?"),
    ],
    "7f_permissions/answers.txt": [
        ("q1", "Read permissions.txt. Which folder can everybody change? Write only its last name, like Finance.", "Templates", "Look for Everyone with a letter that allows changes."),
        ("q2", "Can tom open the files in S:\\Finance? (yes or no)", "no", "Which groups is tom in? Are they on the list of that folder?"),
        ("q3", "Can ruth change a file in S:\\Finance? (yes or no)", "no", "Directors have RX there. What does that allow?"),
        ("q4", "kim is in Workshop (M) and in Trainees (DENY W). Can kim change a file in S:\\Workshop? (yes or no)", "no", "What wins, when one rule allows and another one denies?"),
        ("q5", "Which person has a right that isn't needed any more?", "lena", "Read the notes at the end."),
        ask("q6", "What is the best way to fix q1?", "take the right to change away from Everyone, and give it to a small group that needs it", "delete the folder", "give everybody full control, so that it's fair", hint="3d: least privilege."),
        ask("q7", "Read denied.txt. Line n1: which question went wrong?", "who are you? (authentication)", "what may you do? (authorization)", hint="3e. Did the login work?"),
        ask("q8", "Line n2?", "what may you do? (authorization)", "who are you? (authentication)", hint="Sam is logged in already."),
        ask("q9", "Line n3: the answer is 401.", "who are you? (authentication)", "what may you do? (authorization)", hint="Is there a name in the line?"),
        ask("q10", "Line n4: the answer is 403.", "what may you do? (authorization)", "who are you? (authentication)", hint="The server knows that it's mia."),
        ask("q11", "Line n5?", "who are you? (authentication)", "what may you do? (authorization)", hint="Which step of logging in is that code?"),
    ],
    "7g_login_log/answers.txt": [
        ("q1", "How many lines of logins.csv say that a login failed?", str(len(FAILED)), "Count the lines with the word failed. Filter in the spreadsheet, or use Select-String."),
        ("q2", "Which account has the most failed logins?", BY_ACCOUNT.most_common(1)[0][0], "Count per account."),
        ask("q3", "Is that one an attack?", "no: it's a program in the office that still uses an old password, once every hour", "yes: so many failures are always an attack", "yes: it comes from another country", hint="Look at the reason, at the address, and at the time between two lines."),
        ("q4", "Which account was attacked by guessing many passwords, very fast?", "admin", "Look at the addresses that don't start with 10.20.5."),
        ("q5", "How many guesses were there on that account?", str(BY_ACCOUNT["admin"]), "Filter on that account."),
        ("q6", "From which address did they come?", GUESSER[0], "The last column."),
        ("q7", "On Wednesday evening, somebody tried one password on every account. From which address?", SPRAY[0][4], "9 December, after 21:00."),
        ("q8", "Which account did they get into?", HIT[1], "The one line with ok from that address."),
        ("q9", "At what time was that? (Like 21:05:10.)", clock(HIT[0][11:]), "The same line."),
        ask("q10", "Why did no alarm go off for that second attack?", "every account failed only once, and that looks like a typo", "the attacker was in the office", "it was too fast to see", hint="Compare it with somebody who makes a typo in the morning."),
        ask("q11", "What do you do first about the account in q8?", "block it, or reset its password and end its sessions", "wait and see what happens", "delete the log", hint="3k: contain."),
    ],
    "7h_dns_and_http/answers.txt": [
        ("q1", "Read page.txt. How many different hosts did the browser talk to, for one page?", "4", "Count the different names in the column host."),
        ("q2", "Which host sends back a picture of 1 KB that's only there to follow you?", "tracker.ad-market.example", "Look for the visitor number in the file name."),
        ("q3", "Which file doesn't exist any more?", "old-banner.gif", "2f: which status code means not found?"),
        ("q4", "Which method did the browser use to SEND something to stats.count-it.example?", "POST", "2f: GET asks for something."),
        ("q5", "Read names.csv: which names did the office computers ask for, between 10:00 and 10:30? One registered name looks strange, because the part before it is different every time. Which one? (Two parts, like news.example.)", "sync-metrics.example", "Sort on the column name, and look for random letters."),
        ("q6", "Which computer asks for it? Write the address.", BEACON[0][1], "The column computer."),
        ("q7", "How many seconds are there between two of those questions?", "90", "Look at the times of two lines after each other."),
        ask("q8", "What makes that suspicious?", "people don't click in an exact rhythm, but programs do", "the name is too short", "it happens during working hours", hint="The idea, part 3."),
        ask("q9", "Is it proof of malware?", "no: it could be a normal program too. It's a good reason to look at that computer", "yes: turn off the whole network", "yes: the user is guilty", hint="What do you know for sure, and what do you only think?"),
        ask("q10", "Pages come over HTTPS. What can somebody who sees only the DNS questions still find out?", "which websites you visit, but not what you read there", "your passwords", "nothing at all", hint="Does the question contain the page, or only the name?"),
    ],
    "7i_updates/answers.txt": [
        ("q1", "Read inventory.csv and advisories.txt. Which version is newer: 11.9 or 11.10?", "11.10", "Compare the parts between the dots as numbers: 9 and 10."),
        ("q2", "How many computers have a PageReader that EX-2026-01 is about?", str(len(OLD_READERS)), "All versions BEFORE 11.9."),
        ("q3", "Does EX-2026-03 matter for WEB01? (yes or no)", "no", "Which versions of ShopEngine does it mention, and which one does WEB01 have?"),
        ("q4", "Which computer do you update first? Write its name.", "VPN01", "Reachable from the internet, and already being used by attackers."),
        ("q5", "To which version, at least?", "3.1.9", "\"Fixed in ...\""),
        ("q6", "Which computer can wait the longest?", "PC-RUTH", "Which score is the lowest, and what's the worst that can happen?"),
        ask("q7", "EX-2026-03 has a score of 8.6 and is being used by attackers. Why isn't it on your list?", "because nobody here has one of those versions", "because 8.6 is a low score", "because web shops can't be updated", hint="A warning only counts if you have the thing."),
        ask("q8", "What does the score NOT tell you?", "how important that computer is for you, and whether attackers can reach it", "how bad the hole is by itself", "whether it's a low or a high one", hint="The idea, part 2."),
        ask("q9", "You can't update VPN01 before tonight. What do you do until then?", "make it unreachable: turn it off, or let only known addresses in", "nothing: tonight is soon enough", "change the background picture", hint="3c: which door can you close?"),
    ],
    "7j_timeline/answers.txt": [
        ("q1", "Read sources.txt. The file server writes 09:19:40. What time is that in UTC?", clock(to_utc("09:19:40", hours=1)), "Local time is UTC + 1 hour, so take one hour away."),
        ("q2", "The firewall writes 08:20:10Z. What was the real time in UTC?", clock(to_utc("08:20:10", minutes=4)), "Its clock is 4 minutes fast, so take 4 minutes away."),
        ("q3", "And its line of 08:30:25Z?", clock(to_utc("08:30:25", minutes=4)), "The same 4 minutes."),
        ("q4", "At what time (UTC) was sam's account turned off?", clock(to_utc("09:35:50", hours=1)), "It's in the file server's log."),
        ("q5", "Put these in the right order: a = the computer sends 2 MB, b = the mail arrives, c = the file is read, d = Sam tells Omar. Write four letters, like dcba.", "bcad", "Turn every time into UTC first, then sort."),
        ("q6", "How many minutes and seconds are there between the mail arriving and the first contact with 198.51.100.80? (Like 3:05.)", "3:40 | 03:40 | 3 minutes 40 seconds | 3 min 40 s", "Use the corrected time of the firewall."),
        ask("q7", "Without correcting the clocks, what would you have believed?", "that the file was read long after the data was sent, so it could not be in it", "that nothing happened", "that Omar did it", hint="Compare 09:24:15 with 08:30:25, as they are written."),
        ask("q8", "Which sentence belongs in a timeline?", "08:24:15 UTC: the account sam reads suppliers.xlsx (source: FS01)", "around half past eight, Sam steals the suppliers", "Sam was careless again", hint="The idea, part 3: only what you know, and how you know it."),
        ask("q9", "Is it certain that suppliers.xlsx was in the 2 MB?", "no: it fits, but no log says what was in it", "yes: it was read just before", hint="Which source shows the content?"),
    ],
    "7k_project/answers.txt": [
        ("q1", "Part 1, mail.txt and certificate.txt. Which registered name does the link really go to?", "harborbikes-mail.example", "7a: read the host from the right."),
        ask("q2", "The mail passed spf, dkim and dmarc. Why doesn't that help?", "the checks are about harborbikes-mail.example, and that domain belongs to the attacker", "the checks were turned off", "pass means that it failed", hint="7b: which domain was checked?"),
        ("q3", "How many days old was the certificate, when the mail came?", "1 | one | 1 day | one day", "7d: Valid from, compared with the date of the mail."),
        ("q4", "Part 2, log.txt. At what time (UTC) did Pia send her password? (Like 09:05:10.)", clock("09:52:49"), "7h: which method sends something?"),
        ("q5", "From which address did the attacker log in as pia?", "203.0.113.88", "7g: which address isn't from the office?"),
        ("q6", "How many minutes and seconds are there between q4 and that login? (Like 3:05.)", "14:42 | 14 minutes 42 seconds | 14 min 42 s", "From 09:52:49 to 10:07:31."),
        ("q7", "Which file could the attacker NOT open? Write only its name.", "2026.xlsx", "Look for access denied."),
        ask("q8", "Why not?", "pia's account has no right to that folder: least privilege worked", "the password was wrong", "the file didn't exist", hint="7f: is it authentication or authorization?"),
        ("q9", "Part 3, hashes.txt. Which file was changed?", "invoice.docx", "7e: the same name, another hash."),
        ask("q10", "Pia works in Finance. Why could her account change that file?", "in S:\\Templates, Everyone has the right to change files (7f)", "because Pia is an administrator", "because the attacker knew Tom's password too", hint="Look at permissions.txt of 7f again."),
        ("q11", "How many invoices went out with the wrong account number?", "2 | two", "Which mails were sent after the change?"),
        ask("q12", "Part 4. What do you do FIRST?", "block pia's account and end its sessions, and stop sending invoices", "write the report", "make a better template", hint="3k: contain. What's still going on?"),
        ask("q13", "Who has to hear about it today, outside the company?", "the two customers, before they pay, on a number that you already have", "nobody: it's embarrassing", "everybody, on social media", hint="Who can still lose money?"),
        ask("q14", "Which ONE measure would have stopped the attacker, even with Pia's password?", "MFA", "a longer invoice", "a newer certificate for the web shop", hint="7c, 3g."),
        ask("q15", "What did the attacker certainly read, so that you have to look at which personal data was in it?", "customers-unpaid.xlsx", "2026.xlsx", "letter.docx", hint="Look for file read."),
    ],
    "7l_assessment/case_a.txt": case("a", LOG_A, "203.0.113.140", "administrator", "198.51.100.77", "pay.html", "upload.php", "https://www.coastbank.example@coastbank.verify-now.example/start", "verify-now.example", "14:05:20"),
    "7l_assessment/case_b.txt": case("b", LOG_B, "198.51.100.200", "root", "203.0.113.31", "login.html", "cache.php", "https://parts-pedals.example.order-status.example/track?site=parts-pedals.example", "order-status.example", "09:47:05"),
    "7l_assessment/quiz_a.txt": [
        ask("q1", "Which part of a link decides who owns the page?", "the end of the host, just before the first single slash", "the first word after https://", "the words after the ?", hint="7a: read it from the right."),
        ask("q2", "What is everything before an @ in a link?", "only a user name: it says nothing about where you go", "the real address", "the mail address of the owner", hint="7a: part 2 of the idea."),
        ask("q3", "A mail has From: your-bank, and Reply-To: another domain. What does that mean?", "your answer goes to somebody else", "the bank moved", "the mail is encrypted", hint="7b: which line decides where an answer goes?"),
        ask("q4", "dmarc=pass. What do you know?", "the mail really comes from the domain in the From line", "the sender is honest", "the attachment is safe", hint="7b: what does pass say, and what doesn't it say?"),
        ask("q5", "What makes a password strong?", "that it's long and chosen by chance", "that it has a sign at the end", "that it's changed every month", hint="7c: length and chance."),
        ask("q6", "Your browser says that a certificate is for another name. What do you do?", "stop: you may not be talking to the site you wanted", "continue: names change all the time", "restart the computer", hint="7d: the three checks."),
        ask("q7", "Two files have the same name but different hashes. What do you know?", "their contents are different", "one of them has a virus", "nothing", hint="7e: what is a hash?"),
        ask("q8", "The list of good hashes was in the same folder that the attacker could change. What is it worth?", "nothing: they could change the list too", "just as much", "more, because it's close by", hint="7e: where do you keep it?"),
        ask("q9", "Somebody is logged in, and gets \"403 Forbidden\". What went wrong?", "authorization: they may not do this", "authentication: we don't know who they are", "the server is off", hint="7f: 401 or 403?"),
        ask("q10", "A group may change files in a folder, and one member has a DENY for it. Can that person change files?", "no: deny wins", "yes: the group wins", "only on Mondays", hint="7f: which rule wins?"),
        ask("q11", "One password is tried on two hundred accounts. What is that called?", "password spraying", "a brute-force attack on one account", "phishing", hint="7g: two kinds of guessing."),
        ask("q12", "An account fails to log in every hour, exactly, from a server in your own office. Most likely?", "a program with an old password", "a very patient attacker abroad", "a power cut", hint="7g: is it a person or a program?"),
        ask("q13", "A computer asks for a strange name exactly every five minutes, day and night. What do you do?", "take a closer look at that computer", "nothing: DNS is always safe", "fire its user", hint="7h: what does an exact rhythm mean?"),
        ask("q14", "Two warnings: 9.1 for a program you don't have, and 7.2 for your VPN, which attackers are using now. Which first?", "the VPN", "the 9.1", "both can wait a month", hint="7i: do you have it, can they reach it, are they using it?"),
        ask("q15", "Why do you write all times in UTC?", "so that the lines of different computers can be put in one order", "because it looks more official", "because local time is secret", hint="7j: three clocks."),
        ask("q16", "Which sentence belongs in a report?", "At 10:07 UTC, the account pia logged in from 203.0.113.88 (source: FS01)", "Pia let the hackers in", "Somebody probably did something around ten", hint="7j: facts, with a source."),
        ask("q17", "Which goes first in an incident?", "contain", "recover", "learn", hint="3k: the six steps."),
    ],
    "7l_assessment/quiz_b.txt": [
        ask("q1", "Why do people write hxxps://bad[.]example in a report?", "so that nobody opens it by accident", "because the site was moved", "to make it shorter", hint="7a: writing a link safely."),
        ask("q2", "A link of a real shop ends with ?next=https%3A%2F%2Fother.example. What can happen?", "the shop's page sends you on to other.example", "nothing: the shop owns the link", "the page is translated", hint="7a: look after the ?."),
        ask("q3", "Which attachment is the most suspicious in a mail that you didn't expect?", "invoice.docm", "photo.jpg", "notes.txt", hint="7b: which one can contain a program?"),
        ask("q4", "The From line of a mail shows your director's exact address, and dmarc=fail. What is likely?", "somebody wrote that address there without being the director", "the director is on holiday", "the mail is only late", hint="7b: what does the check compare?"),
        ask("q5", "Which one takes the longest to guess, if all are random?", "16 small letters", "8 characters of every kind", "10 digits", hint="7c: what counts more, length or kinds?"),
        ask("q6", "A shop's site was leaked, and you used the same password for your mail. What do you do first?", "change the password of the mail, and turn on MFA there", "delete your shop account and forget it", "wait for a message from the shop", hint="7c: where will they try it next?"),
        ask("q7", "A site with a perfect certificate asks for your bank password. What do you still have to check?", "whether the name is really the bank's", "whether the lock is green", "whether the certificate is old enough", hint="7d: what does a certificate prove?"),
        ask("q8", "Your browser warns about every single website since this morning. Where do you look first?", "at your own computer: is the date right?", "at the websites: they all broke", "at your keyboard", hint="7d: every site at once."),
        ask("q9", "How can you tell that a file is new in a folder?", "it isn't in the list that you made earlier", "its hash is longer", "it's the biggest one", hint="7e: compare with the baseline."),
        ask("q10", "\"Wrong password\" is a problem of ...", "authentication", "authorization", "availability", hint="7f: who are you?"),
        ask("q11", "Which right is too much on a folder with templates, for all accounts?", "modify (M)", "read (R)", "none at all", hint="7f: what does somebody need who only uses the template?"),
        ask("q12", "Sixty failed logins on one account, two seconds apart, from an address abroad. What is that?", "a brute-force attack", "password spraying", "somebody with a typo", hint="7g: two kinds of guessing."),
        ask("q13", "What is the most important line, after many failed logins?", "a login that works from the same address", "the first failure", "the last logout of the day", hint="7g: what happened next?"),
        ask("q14", "One news page makes your browser talk to five other hosts. Is that an attack?", "no: that's normal, for pictures, statistics and ads", "yes: always", "yes, if there are more than three", hint="7h: what's in one page?"),
        ask("q15", "Which version is newer?", "2.10", "2.9", "2.1", hint="7i: compare the parts as numbers."),
        ask("q16", "A log says 15:00 local time, and the office is on UTC + 1 hour. What is it in UTC?", "14:00", "16:00", "15:00", hint="7j: take the hour away."),
        ask("q17", "You find a strange program on a server. Why don't you delete it right away?", "it's evidence: it can show how they got in", "it may be useful later", "deleting is not possible", hint="3k: contain, look, then clean."),
    ],
}

ACCOUNTS = NOTE + """\
Harbor Bikes found this list on a note next to the coffee machine. All passwords have been changed since then.

person   account     password
mia      web shop    lantern-otter-gravel-sunday-pickle
tom      web shop    Kx7!vRq2mZ
tom      cycle club  Kx7!vRq2mZ
sam      web shop    password123
pia      web shop    Harborbikes2026!
omar     web shop    omar1984
"""
SHARED = {
    "7a_links/links.txt": NOTE + "Don't open these: take them apart.\nThe real bank is coastbank.example, and the shop's own domain is harborbikes.example.\n\n" + "".join(f"{n}  {link}\n" for n, link in enumerate(LINKS, 1)),
    "7b_email_headers/mail-1.txt": MAIL_1, "7b_email_headers/mail-2.txt": MAIL_2, "7b_email_headers/mail-3.txt": MAIL_3,
    "7c_passwords/accounts.txt": ACCOUNTS,
    "7d_certificates/certificates.txt": CERTS,
    "7e_did_it_change/baseline.txt": baseline(SITE),
    "7e_did_it_change/pay-original.txt": SITE["pay.html"],
    **{f"7e_did_it_change/website/{name}": text for name, text in NOW.items()},
    "7f_permissions/permissions.txt": PERMISSIONS, "7f_permissions/denied.txt": DENIED,
    "7g_login_log/logins.csv": table("time,account,result,reason,from", WEEK),
    "7h_dns_and_http/page.txt": PAGE, "7h_dns_and_http/names.csv": table("time,computer,name", NAMES),
    "7i_updates/inventory.csv": table("computer,program,version,reachable from the internet", INVENTORY),
    "7i_updates/advisories.txt": ADVISORIES,
    "7j_timeline/sources.txt": SOURCES,
    "7k_project/mail.txt": CASE_MAIL, "7k_project/certificate.txt": CASE_CERT, "7k_project/log.txt": CASE_LOG, "7k_project/hashes.txt": CASE_HASHES,
    "7l_assessment/logins-a.csv": table("time,account,result,reason,from", LOG_A), "7l_assessment/logins-b.csv": table("time,account,result,reason,from", LOG_B),
    "7l_assessment/hashes-a.txt": folder_story(FILES_A, "pay.html", "terms.html", "upload.php"),
    "7l_assessment/hashes-b.txt": folder_story(FILES_B, "login.html", "map.svg", "cache.php"),
}


def main() -> None:
    assert BY_ACCOUNT.most_common(1)[0][0] == "backup" and BY_ACCOUNT["backup"] > BY_ACCOUNT["admin"], "7g: the noisy program must have the most failures"
    assert len({row[4] for row in SPRAY}) == 1 and len(SPRAY) == len(STAFF), "7g: one address, every account once"
    assert OLD_READERS == ["PC-MIA", "PC-SAM"]
    for rel, questions in FILES.items():
        for root, is_reference in ((COURSE, False), (SOL, True)):
            write(root, f"{C}/{rel}", answers_file(rel.split("_")[0], questions, reference=is_reference))
    for rel, text in SHARED.items():
        for root in (COURSE, SOL):
            write(root, f"{C}/{rel}", text)
    print(f"wrote {len(FILES)} question files and {len(SHARED)} practice files into {COURSE} and {SOL}")


if __name__ == "__main__":
    main()
