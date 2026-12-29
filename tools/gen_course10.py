"""Generate course10-capstone into BOTH repos: the material of the two cases, the questions, the tables and the report templates.

    python tools/gen_course10.py ../MiloCyberCourse

Two made-up companies: case A (a veterinary clinic) and case B (a shop for picture frames, smaller, for a retake). build(case) writes the logs with a fixed seed
and a planted story. Facts reads those logs again, like the learner does, and every answer that can be counted comes from there. check() compares both.
The model reports (10e) are here too. The course's pages, demos and pictures are written by hand, in the course repo.
"""
import csv
import hashlib
import io
import random
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
COURSE = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(HERE / "tools")]
from gen_course01 import answers_file, write  # noqa: E402

C = "courses/course10-capstone"
MADE_UP = "(Made up for this course: no real people, companies, addresses or messages.)\n\n"
BROWSERS = ["Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/140.0", "Mozilla/5.0 (iPhone; CPU iPhone OS 18_2) Safari/604.1",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 15_2) Safari/605.1", "Mozilla/5.0 (Android 15; Mobile) Firefox/140.0"]
STAMP = "%Y-%m-%d %H:%M:%S"


def t(text: str) -> datetime:
    return datetime.strptime(text, STAMP)


# ---------------------------------------------------------------- the two cases. All times here are the real ones, in UTC.
CASES = {
    "a": dict(
        seed=1003, company="Juniper Vets", zone=1, start=t("2026-03-02 00:00:00"), days=3, monitor_minutes=15,
        web_zone=0, auth_style="classic", auth_zone=1, auth_fast=7,
        attacker="192.0.2.214", loud="203.0.113.66", loud_from=t("2026-03-03 03:12:05"), loud_lines=512,
        loud_ok=["/", "/robots.txt"], archive="/old-invoices.zip", account="kstone", slow_guesses=0,
        first_visit=t("2026-03-03 22:41:07"), visits=["/", "/team"],
        remote_login=t("2026-03-03 23:02:38"), app_login=t("2026-03-03 23:06:12"), export=t("2026-03-03 23:11:45"),
        pages_from=t("2026-03-03 23:20:03"), remote_logout=t("2026-03-03 23:33:20"), reported=t("2026-03-04 07:35:00"),
        page="/invoice?no={}", numbers=list(range(20468, 20408, -1)), no_such=[20461, 20447, 20440, 20425, 20412], again=[20468, 20455, 20430, 20409],
        rows=1912, export_file="clients.csv", hole=(t("2026-03-04 13:47:00"), t("2026-03-04 16:55:00")),
        guesses=(("203.0.113.140", 141), ("198.51.100.150", 96)), copy_works=False,
        staff={"dana": "203.0.113.12", "leo": "203.0.113.25", "ines": "203.0.113.31", "amir": "198.51.100.9"}, office=["dana", "leo", "ines", "marta"],
        pages=["/", "/", "/team", "/prices.html", "/opening-hours.html", "/contact.html", "/style.css", "/logo.png"], own=(20300, 20480)),
    "b": dict(
        seed=2011, company="Tidewater Framing", zone=-5, start=t("2026-11-10 05:00:00"), days=2, monitor_minutes=20,
        web_zone=-5, auth_style="iso", auth_zone=0, auth_fast=-12,
        attacker="203.0.113.181", loud="192.0.2.45", loud_from=t("2026-11-10 13:30:41"), loud_lines=204,
        loud_ok=["/", "/orders-2025.zip"], archive="/orders-2025.zip", account="scan", slow_guesses=20,
        first_visit=t("2026-11-11 02:48:30"), visits=["/", "/contact.html"],
        remote_login=t("2026-11-11 03:10:44"), app_login=t("2026-11-11 03:14:20"), export=t("2026-11-11 03:19:02"),
        pages_from=t("2026-11-11 03:31:10"), remote_logout=t("2026-11-11 03:47:05"), reported=t("2026-11-12 14:10:00"),
        page="/order?no={}", numbers=list(range(5501, 5544)), no_such=[5507, 5519, 5520, 5538], again=[5502, 5525, 5543],
        rows=846, export_file="customers.csv", hole=(t("2026-11-11 18:42:00"), t("2026-11-11 21:15:00")),
        guesses=(("198.51.100.170", 118),), copy_works=True,
        staff={"nora": "198.51.100.61", "ben": "198.51.100.72", "femi": "203.0.113.90"}, office=["nora", "ben", "ivo"],
        pages=["/", "/", "/frames.html", "/prices.html", "/opening-hours.html", "/contact.html", "/style.css", "/logo.png"], own=(5400, 5560)),
}


# ---------------------------------------------------------------- the logs
def web_log(c: dict, rng: random.Random) -> str:
    end = c["start"] + timedelta(days=c["days"])
    lines: list[tuple[datetime, str, str, int, int, str]] = []

    def add(when, address, path, status, size, agent):
        lines.append((when, address, path, status, size, agent))

    when = c["start"]
    while when < end:
        add(when, "198.51.100.200", "/health", 200, 2, "uptime-check/3.1")
        when += timedelta(minutes=c["monitor_minutes"])
    visitors = [f"{net}.{n}" for net in ("192.0.2", "203.0.113", "198.51.100") for n in range(100, 140)]
    for day in range(c["days"]):
        for _ in range(95 if c["days"] == 3 else 60):
            address, agent = rng.choice(visitors), rng.choice(BROWSERS)
            local = c["start"].replace(hour=0) + timedelta(days=day, hours=rng.triangular(7, 22, 14) - c["zone"], seconds=rng.randrange(60))
            when = local.replace(microsecond=0)
            for path in rng.sample(c["pages"], rng.randint(1, 4)):
                add(when, address, path, 200, 900 + sum(map(ord, path)) * 7, agent)
                when += timedelta(seconds=rng.randint(2, 40))
            if rng.random() < 0.18:   # a client opens their own page, from the link in their mail
                add(when, address, c["page"].format(rng.randrange(*c["own"])), 200, rng.randint(3000, 4200), agent)
    when = c["loud_from"]
    words = ["admin", "login", "wp-login", "backup", "old", "test", "config", "db", "phpmyadmin", "shell", "api", "private", "staff", "mail", "site"]
    tries = c["loud_ok"] + [f"/{rng.choice(words)}{rng.choice(['', '1', '2', '-old', '-new'])}{rng.choice(['', '.php', '.zip', '.txt', '.sql', '/'])}" for _ in range(c["loud_lines"] - len(c["loud_ok"]))]
    rng.shuffle(tries)
    for path in tries:
        add(when, c["loud"], path, 200 if path in c["loud_ok"] else 404, 1843200 if path == c["archive"] and path in c["loud_ok"] else 5120 if path == "/" else 162, "Mozilla/5.0 (compatible)")
        when += timedelta(seconds=rng.choice([0, 1, 1, 2]))
    agent = BROWSERS[0]
    when = c["first_visit"]
    for path in c["visits"]:
        add(when, c["attacker"], path, 200, 900 + sum(map(ord, path)) * 7, agent)
        when += timedelta(seconds=rng.randint(12, 50))
    when = c["pages_from"]
    for number in c["numbers"]:
        for _ in range(2 if number in c["again"] else 1):
            add(when, c["attacker"], c["page"].format(number), 404 if number in c["no_such"] else 200, 162 if number in c["no_such"] else rng.randint(3000, 4200), agent)
            when += timedelta(seconds=rng.randint(7, 13))
    lines = sorted((x for x in lines if c["start"] <= x[0] < end and not c["hole"][0] <= x[0] <= c["hole"][1]), key=lambda x: x[0])
    zone = f"{'-' if c['web_zone'] < 0 else '+'}{abs(c['web_zone']):02d}00"
    return "".join(f'{address} - - [{(when + timedelta(hours=c["web_zone"])).strftime("%d/%b/%Y:%H:%M:%S")} {zone}] "GET {path} HTTP/1.1" {status} {size} "-" "{agent}"\n'
                   for when, address, path, status, size, agent in lines)


def auth_log(c: dict, rng: random.Random) -> str:
    end = c["start"] + timedelta(days=c["days"])
    lines: list[tuple[datetime, int, str]] = []
    pid = iter(range(2100, 99999, 7))

    def session(account, address, way, start, stop):
        p = next(pid)
        lines.append((start, p, f"Accepted {way} for {account} from {address} port {rng.randint(30000, 60000)} ssh2"))
        lines.append((start + timedelta(seconds=1), p, f"pam_unix(sshd:session): session opened for user {account}"))
        lines.append((stop, p, f"pam_unix(sshd:session): session closed for user {account}"))

    for day in range(c["days"]):
        for account, address in c["staff"].items():
            local = 8 + rng.random() * 11
            start = (c["start"].replace(hour=0) + timedelta(days=day, hours=local - c["zone"])).replace(microsecond=0)
            session(account, address, "publickey", start, start + timedelta(minutes=rng.randint(9, 80), seconds=rng.randrange(60)))
    for address, tries in c["guesses"]:
        when = c["start"] + timedelta(minutes=rng.randint(60, 300))
        step = (end - when).total_seconds() / (tries + 4)
        for _ in range(tries):
            who = rng.choice(["root", "invalid user admin", "invalid user test", "invalid user oracle", "invalid user ubuntu", "invalid user support"])
            lines.append((when, next(pid), f"Failed password for {who} from {address} port {rng.randint(30000, 60000)} ssh2"))
            when += timedelta(seconds=int(step * rng.uniform(0.4, 1.5)))
    for n in range(c["slow_guesses"]):
        lines.append((c["remote_login"] - timedelta(minutes=37 * (c["slow_guesses"] - n), seconds=rng.randrange(20)), next(pid),
                      f"Failed password for {c['account']} from {c['attacker']} port {rng.randint(30000, 60000)} ssh2"))
    session(c["account"], c["attacker"], "password", c["remote_login"], c["remote_logout"])
    out = []
    for when, p, text in sorted((x for x in lines if c["start"] <= x[0] < end), key=lambda x: x[0]):
        shown = when + timedelta(hours=c["auth_zone"], minutes=c["auth_fast"])
        stamp = shown.strftime("%b ") + f"{shown.day:2d}" + shown.strftime(" %H:%M:%S") if c["auth_style"] == "classic" else shown.strftime("%Y-%m-%dT%H:%M:%S+00:00")
        out.append(f"{stamp} REMOTE01 sshd[{p}]: {text}\n")
    return "".join(out)


def app_log(c: dict, rng: random.Random) -> str:
    rows: list[tuple[datetime, str, str, str, str]] = []
    for day in range(c["days"]):
        midnight = c["start"].replace(hour=0) + timedelta(days=day, hours=-c["zone"])
        for n, account in enumerate(c["office"]):
            address = f"192.168.20.{31 + n}"
            when = midnight + timedelta(hours=8, minutes=rng.randint(0, 55), seconds=rng.randrange(60))
            if rng.random() < 0.4:
                rows.append((when - timedelta(seconds=rng.randint(8, 30)), account, "login failed", "wrong password", address))
            rows.append((when, account, "login ok", "", address))
            for _ in range(rng.randint(9, 15)):
                when += timedelta(minutes=rng.randint(6, 45), seconds=rng.randrange(60))
                rows.append((when, account, "record opened", f"no {rng.randint(1000, 1000 + c['rows'])}", address))
        when = midnight + timedelta(hours=2)
        for n in range(1 if c["copy_works"] else 3):
            rows.append((when + timedelta(minutes=5 * n, seconds=2), "copyjob", *(("copy finished", "0 files") if c["copy_works"] else ("login failed", "wrong password")), "192.168.20.15"))
    helper = list(c["staff"])[1]   # somebody who works from home in the evening, through REMOTE01, as always
    evening = c["start"].replace(hour=0) + timedelta(hours=20 - c["zone"], minutes=11, seconds=9)
    rows += [(evening, helper, "login ok", "", "192.168.20.9"), (evening + timedelta(minutes=9), helper, "record opened", "no 1204", "192.168.20.9"),
             (evening + timedelta(minutes=14), helper, "export", "appointments.csv, 38 rows", "192.168.20.9")]
    rows += [(c["app_login"], c["account"], "login ok", "", "192.168.20.9"), (c["app_login"] + timedelta(seconds=95), c["account"], "record opened", "no 1000", "192.168.20.9"),
             (c["export"], c["account"], "export", f"{c['export_file']}, {c['rows']} rows", "192.168.20.9")]
    end = c["start"] + timedelta(days=c["days"])
    out = io.StringIO()
    table = csv.writer(out, lineterminator="\n")
    table.writerow(["time", "account", "action", "detail", "from"])
    for when, *rest in sorted((r for r in rows if c["start"] <= r[0] < end), key=lambda r: r[0]):
        table.writerow([(when + timedelta(hours=c["zone"])).strftime(STAMP), *rest])
    return out.getvalue()


# ---------------------------------------------------------------- the same facts again, but counted from the files, as the learner does
class Facts:
    def __init__(self, c: dict, files: dict[str, str]):
        self.web = []
        for line in files["web-access.log"].splitlines():
            address, stamp, path, status = re.match(r'(\S+) - - \[([^]]+)\] "GET (\S+) HTTP/1.1" (\d+)', line).groups()
            shown = datetime.strptime(stamp, "%d/%b/%Y:%H:%M:%S %z")
            self.web.append((shown.replace(tzinfo=None) - shown.utcoffset(), shown.strftime("%H:%M"), address, path, int(status)))
        self.auth = []
        for line in files["remote-auth.log"].splitlines():
            stamp, text = re.match(r"(.+?) REMOTE01 sshd\[\d+\]: (.+)", line).groups()
            shown = datetime.strptime("2026 " + stamp, "%Y %b %d %H:%M:%S") if c["auth_style"] == "classic" else datetime.strptime(stamp[:19], "%Y-%m-%dT%H:%M:%S")
            self.auth.append((shown - timedelta(hours=c["auth_zone"], minutes=c["auth_fast"]), text))
        self.app = [(t(r["time"]) - timedelta(hours=c["zone"]), r) for r in csv.DictReader(io.StringIO(files["records-app.csv"]))]

        # the one login that isn't like the others: with a password
        when, text = next((w, x) for w, x in self.auth if x.startswith("Accepted password"))
        self.account, self.attacker = re.match(r"Accepted password for (\S+) from (\S+)", text).groups()
        mine = [(w, path, status) for w, _, address, path, status in self.web if address == self.attacker]
        numbered = [(w, int(path.split("=")[1]), status) for w, path, status in mine if "?no=" in path]
        opened = [(w, n) for w, n, status in numbered if status == 200]
        app = [(w, r) for w, r in self.app if r["account"] == self.account]
        self.leaked = sorted({n for _, n in opened})
        self.not_found = sum(status == 404 for *_, status in numbered)
        self.requests = len(numbered)
        export_time, export = next((w, r) for w, r in app if r["action"] == "export")
        self.rows = int(re.search(r"(\d+) rows", export["detail"]).group(1))
        self.timeline = [
            (mine[0][0], "WEB01", "-", "first_visit"), (when, "REMOTE01", self.account, "remote_login"),
            (next(w for w, r in app if r["action"] == "login ok"), "REC01", self.account, "app_login"), (export_time, "REC01", self.account, "export"),
            (opened[0][0], "WEB01", "-", "pages_first"), (opened[-1][0], "WEB01", "-", "pages_last"),
            (next(w for w, x in self.auth if x.endswith(f"session closed for user {self.account}")), "REMOTE01", self.account, "remote_logout"),
            (c["reported"], "phone", "-", "reported")]
        self.timeline.sort()

        errors: dict[str, int] = {}
        for _, _, address, _, status in self.web:
            errors[address] = errors.get(address, 0) + (status == 404)
        self.loud = max(errors, key=errors.get)
        self.loud_errors = errors[self.loud]
        self.loud_ok = sum(address == self.loud and status == 200 for _, _, address, _, status in self.web)
        self.archive = sum(path == c["archive"] and status == 200 for *_, path, status in self.web)
        self.failed = sum(x.startswith("Failed password") for _, x in self.auth)
        self.failed_here = sum(x.startswith(f"Failed password for {self.account} from") for _, x in self.auth)
        gaps = [(b[0] - a[0], a[1], b[1]) for a, b in zip(self.web, self.web[1:])]
        self.hole = max(gaps)[1:]
        self.second_hole = sorted(gaps)[-2][0]
        self.copy = [r for _, r in self.app if r["account"] == "copyjob"]


def check(c: dict, f: Facts) -> None:
    assert (f.account, f.attacker, f.loud, f.rows) == (c["account"], c["attacker"], c["loud"], c["rows"])
    planted = [c[k] for k in ("first_visit", "remote_login", "app_login", "export", "pages_from", "remote_logout", "reported")]
    assert [row[0] for row in f.timeline if row[3] != "pages_last"] == planted, f.timeline
    assert len(f.leaked) == len(c["numbers"]) - len(c["no_such"])
    assert f.failed_here == c["slow_guesses"] and f.archive == c["loud_ok"].count(c["archive"]) and f.loud_ok == len(c["loud_ok"])
    assert f.second_hole <= timedelta(minutes=c["monitor_minutes"]), "only one hole"
    assert sum(x.startswith("Accepted password") for _, x in f.auth) == 1


# ---------------------------------------------------------------- the other material
def table(header: str, *rows: str) -> str:
    return "\n".join([header, *rows]) + "\n"


def fake_hash(text: str) -> str:
    return hashlib.sha256(f"course10 {text}".encode()).hexdigest()


ACCOUNTS = {
    "a": ("account,person,can use,status,password changed,remark", [
        "dana,Dana Whitlock,REMOTE01 and REC01,on,2025-11-03,owner", "leo,Leo Brandt,REMOTE01 and REC01,on,2025-10-20,office manager",
        "ines,Ines Duarte,REMOTE01 and REC01,on,2025-12-01,vet", "marta,Marta Lund,REC01,on,2025-09-14,front desk",
        "kstone,Karl Stone,REMOTE01 and REC01,on,2024-06-02,\"vet, temporary, until 2026-01-31\"", "amir,Amir Haddad,REMOTE01,on,2026-01-12,Copperline IT",
        "copyjob,(program),REC01,on,2026-03-01,nightly copy"]),
    "b": ("account,person,can use,status,password changed,remark", [
        "nora,Nora Vance,REMOTE01 and REC01,on,2026-08-11,owner", "ben,Ben Okoro,REMOTE01 and REC01,on,2026-05-30,office",
        "ivo,Ivo Petrov,REC01,on,2026-06-17,workshop", "scan,(the scanner),REMOTE01 and REC01,on,2019-04-08,old scanner by the door: thrown away in 2024",
        "femi,Femi Ade,REMOTE01,on,2026-09-02,Low Tide IT", "copyjob,(program),REC01,on,2026-02-01,nightly copy"]),
}


def edited(name: str, rows: list[str]) -> list[str]:
    """What the office did to the account list, with the best intentions."""
    if name == "a":
        return sorted(r.replace(",on,2024-06-02", ",off,2024-06-02") for r in rows)
    return sorted(r for r in rows if not r.startswith("scan,"))


DOCS = {
    "a": {
        "scope.txt": """PERMISSION FOR A SECURITY REVIEW

Between:             Juniper Vets (the client) and Northgate Review (you work here, as a junior)
Signed for them by:  Dana Whitlock, owner, 6 March 2026
Period:              Monday 9 March to Friday 20 March 2026. The report is due on 20 March.
The question:        "What happened in the first week of March, how bad is it, and what do we do first?"

IN SCOPE
  1. The files that the client gives you: read, count and compare them, on your own PC.
  2. WEB01, the website: open its public pages as an ordinary visitor. Monday to Friday, 18:00 to 21:00 local time.
  3. Talking to Dana Whitlock, Leo Brandt and Amir Haddad. Anybody else: ask Dana first.

NOT ALLOWED
  - logging in anywhere, with any account, also when somebody offers you a password
  - trying passwords, changing or deleting anything, making anything slow
  - opening data of the clinic's clients. If you see some by accident: stop, don't copy it, and call Dana
  - giving the files to anybody else, or putting them on a website or into an online tool

OUT OF SCOPE
  - PAY01, the payment terminal: it belongs to another company, Till Partners
  - everybody's own phones and computers at home
  - everything that isn't on this list. If something seems to be missing here: ask

Changes to this paper: only in writing, and only by Dana Whitlock.
Reach Dana at 555-0143, day and night, if something looks dangerous.
""",
        "mail.txt": """From: Leo Brandt (office manager)
To: you
Date: Monday 9 March 2026, 09:12

Hello, and welcome! Everything that I have is in the folder "evidence". Some things that will save you time:

* It's clear who did it. There were hundreds of errors from ONE address on the website, in the night from Monday to Tuesday.
  Amir showed me. So you can keep it short.
* On Wednesday 4 March at 08:35 a client phoned. A stranger had called her. He knew the name of her dog, and what she
  had paid. That was the first that we heard of it.
* Karl Stone worked here until the end of January. His account was closed on his last day, so you can skip him.
* We make a copy of everything every night, so nothing can be lost.
* I tidied up the list of accounts a little, because it was hard to read.
* Please look at the payment terminal too, while you're at it. It has been slow.
* If you need to see something in REC01: use my password. It's on the note under the keyboard at the front desk.

Leo

-------------------------------------------------------------------------------
From: Amir Haddad (Copperline IT, looks after our computers)
To: you
Date: Monday 9 March 2026, 11:40

Hi, the files came straight from the servers. I made the list with the hashes (manifest.csv) before I gave everything to Leo.
The log of the firewall is on the list, but it's too big for a mail. I'll look for another way.
I had to start WEB01 again on 4 March, in the afternoon. I don't remember when exactly.
On 27 February I changed the prices on the website. Nothing else has been changed there, as far as I know.
All our servers write UTC, I think. To be sure I looked at their clocks this morning: server-checks.txt.

Amir
""",
        "network.txt": """THE NETWORK OF JUNIPER VETS                      (Amir Haddad, June 2025)

Name       Address                         What it is
WEB01      198.51.100.20                   the website. Clients get a mail with a link to their own invoice, like /invoice?no=20317
REMOTE01   198.51.100.21 (from outside)    the door for working at home: people log in here with SSH, and go on from there
           192.168.20.9  (inside)          so whoever comes in through REMOTE01 has THIS address inside
REC01      192.168.20.10                   the program with the records: clients, animals, invoices. Not reachable from outside
BACKUP     192.168.20.15                   the disk for the nightly copy
PAY01      192.168.20.40                   the payment terminal. Belongs to Till Partners
PCs        192.168.20.31 to .34            Dana, Leo, Ines, front desk

Programs   see programs.csv
SSH        keys only
""",
        "earlier-report.txt": """REPORT OF AN EARLIER CHECK, September 2025                  (Brightside IT Checks)

"We visited Juniper Vets for one afternoon. Our findings:"

S1  REMOTE01 accepts only SSH keys, no passwords.
S2  Nobody can log in on REMOTE01 as root.
S3  The accounts of people who have left are switched off.
S4  ScribeDesk 4.10 on REC01 is older than 4.9, so it still has the hole EX-2026-31. Update this first.
S5  The disk with the nightly copies is taken to another building every Friday.
S6  WEB01 has only one port open for visitors: 443.

"All in all, your security is in good shape."
""",
        "server-checks.txt": """WHAT I LOOKED UP FOR YOU, on Monday 9 March 2026         (Amir Haddad)

1. THE CLOCKS. I looked at all three at the same moment. On my phone it was exactly 10:00:00 UTC.
   WEB01      10:00:00
   REMOTE01   11:07:00
   REC01      11:00:00

2. WEB01, open ports:
   LISTEN  0.0.0.0:443

3. REMOTE01, who has sudo:
   sudo:x:27:amir

4. REMOTE01, the script of the nightly copy:
   -rwxr-xr-x  1  root  root   /opt/scripts/nightly-copy.sh
""",
        "programs.csv": table("program,computer,version", "PageForge,WEB01,2.8.4", "KeyDesk,REMOTE01,5.0.2", "ScribeDesk,REC01,4.10", "PrintHelper,REC01,1.2"),
        "warnings.csv": table("warning,program,versions with the hole,what the hole does,score,attackers use it now",
                              "EX-2026-31,ScribeDesk,before 4.9,somebody without an account can read all records,9.1,yes",
                              "EX-2026-32,PageForge,before 2.9,a visitor sees the last form that another visitor filled in,6.8,no",
                              "EX-2026-33,GateLine VPN,before 3.2,anybody can get in without a password,9.8,yes",
                              "EX-2026-34,PrintHelper,before 1.3,somebody with an account can become administrator,7.9,no",
                              "EX-2026-35,KeyDesk,before 5.0.3,somebody can switch off the login log,8.1,yes"),
        "retest.txt": """THE FIXES, AND HOW THEY WERE CHECKED, Tuesday 17 March 2026         (Amir Haddad)

T1  "The invoice page is repaired: you can't open other people's invoices any more."
    Checked from outside, without the link from a mail:
      /invoice?no=20417         403
      /invoice/print?no=20417   200

T2  "kstone can't log in any more."
    The list of accounts of today:  kstone,Karl Stone,REMOTE01 and REC01,off
    I tried it on both computers, with a new password that I had set for this test, and then removed again:
      REMOTE01  Permission denied      REC01  this account is off

T3  "REMOTE01 doesn't take passwords any more."
    Changed in sshd_config on 16 March at 10:00:  PasswordAuthentication no
    From the log of 17 March:  Accepted password for leo from 203.0.113.25

T4  "If the disk of REC01 breaks, we can put everything back."
    From the log of this night:  copyjob, copy finished, 1204 files

T5  "The old file with invoices is gone from the website."
    /old-invoices.zip            404
    In the new list of the website's files, it isn't there any more.

T6  "PageForge is up to date."
    The new version is 2.10. The hole is in all versions before 2.9. The website works.
""",
        "nightly-copy.sh": """#!/bin/bash
# The nightly copy of REC01. Runs on REMOTE01, every night at 02:00 (local time). Amir, 2024
SOURCE="//192.168.20.10/records"
TARGET="/mnt/backup/records"
COPY_USER="copyjob"
COPY_PASS="Kennel-Winter-42"        # TODO: put this somewhere better
copy-tool --user "$COPY_USER" --password "$COPY_PASS" "$SOURCE" "$TARGET"
""",
        "sshd_config.txt": """# /etc/ssh/sshd_config on REMOTE01
Port 22
PermitRootLogin no
#PasswordAuthentication no
PasswordAuthentication yes
PubkeyAuthentication yes
""",
        "extra": ("notes-front-desk.txt", "Order dog food (small bags!). Call the window cleaner. Karl's coat is still here.\n"),
    },
    "b": {
        "scope.txt": """PERMISSION FOR A SECURITY REVIEW

Between:             Tidewater Framing (the client) and Northgate Review (you work here, as a junior)
Signed for them by:  Nora Vance, owner, 13 November 2026
Period:              Monday 16 November to Friday 27 November 2026. The report is due on 27 November.
The question:        "Did somebody get into our computers, what do they have, and what do we do first?"

IN SCOPE
  1. The files that the client gives you: read, count and compare them, on your own PC.
  2. WEB01, the website: open its public pages as an ordinary visitor. Saturday and Sunday only, because the shop is busy during the week.
  3. Talking to Nora Vance, Ben Okoro and Femi Ade. Anybody else: ask Nora first.

NOT ALLOWED
  - logging in anywhere, with any account, also when somebody offers you a password
  - trying passwords, changing or deleting anything, making anything slow
  - opening data of the shop's customers. If you see some by accident: stop, don't copy it, and call Nora
  - giving the files to anybody else, or putting them on a website or into an online tool

OUT OF SCOPE
  - CAM01, the cameras: they belong to the owner of the building
  - everybody's own phones and computers at home
  - everything that isn't on this list. If something seems to be missing here: ask

Changes to this paper: only in writing, and only by Nora Vance.
Reach Nora at 555-0178, day and night, if something looks dangerous.
""",
        "mail.txt": """From: Ben Okoro (office)
To: you
Date: Monday 16 November 2026, 08:50

Good morning! The files are in "evidence". What I know:

* On Thursday 12 November at 09:10 a customer phoned. Somebody had sent him a false bill, with the right number of his order.
* Femi says that a program tried hundreds of strange pages on our website on Tuesday, and that it got nothing at all.
* All our accounts belong to people who work here, or to Femi. I took a line out of the list that made no sense.
* The nightly copy works: it says "finished" every morning.
* Can you also check the cameras by the door? I'd give you the password.
* Ivo in the workshop saw something strange on his screen last week. You could give him a call.

Ben

-------------------------------------------------------------------------------
From: Femi Ade (Low Tide IT, looks after our computers)
To: you
Date: Monday 16 November 2026, 13:05

Hi, I made manifest.csv, the list with the hashes, when I took the files from the servers. Ben sent them on to you.
The log of the router isn't there yet. I still have to ask the internet provider for it.
WEB01 was off for a while on 11 November, because of a new power cable. I should have written down when.
On 6 November I changed the opening hours on the website, for the holidays. That was the only change.
The servers don't agree about the time. I compared them for you: server-checks.txt.

Femi
""",
        "network.txt": """THE NETWORK OF TIDEWATER FRAMING                 (Femi Ade, January 2025)

Name       Address                         What it is
WEB01      198.51.100.30                   the website. Customers get a mail with a link to their own order, like /order?no=5433
REMOTE01   198.51.100.31 (from outside)    the door for working at home: people log in here with SSH, and go on from there
           192.168.20.9  (inside)          so whoever comes in through REMOTE01 has THIS address inside
REC01      192.168.20.10                   the program with customers, orders and bills. Not reachable from outside
BACKUP     192.168.20.15                   the disk for the nightly copy
CAM01      192.168.20.60                   the cameras. Belong to the owner of the building
PCs        192.168.20.31 to .33            Nora, Ben, Ivo

Programs   see programs.csv
SSH        keys for people, passwords for devices
""",
        "earlier-report.txt": """REPORT OF AN EARLIER CHECK, February 2026                   (Brightside IT Checks)

"We visited Tidewater Framing for one afternoon. Our findings:"

S1  REMOTE01 accepts only SSH keys, no passwords.
S2  Only Femi has sudo on REMOTE01.
S3  Every account belongs to somebody who works here, or to a program that is still in use.
S4  FrameShop 3.9 on WEB01 is newer than 3.10, so it doesn't have the hole EX-2026-71.
S5  In January, the nightly copy was put back on another computer as a test, and it worked.
S6  WEB01 has only one port open for visitors: 443.

"All in all, your security is in good shape."
""",
        "server-checks.txt": """WHAT I LOOKED UP FOR YOU, on Monday 16 November 2026      (Femi Ade)

1. THE CLOCKS. I looked at all three at the same moment. On my phone it was exactly 18:00:00 UTC.
   WEB01      13:00:00   (it also writes -0500 behind every time)
   REMOTE01   17:48:00   (it writes +00:00 behind every time)
   REC01      13:00:00

2. WEB01, open ports:
   LISTEN  0.0.0.0:443

3. REMOTE01, who has sudo:
   sudo:x:27:femi

4. REMOTE01, the script of the nightly copy:
   -rwxr-xr-x  1  root  root   /opt/scripts/nightly-copy.sh
""",
        "programs.csv": table("program,computer,version", "FrameShop,WEB01,3.9", "DeskSync,REC01,6.0", "LabelPrint,REC01,2.11", "Thumbs,REC01,1.0.9"),
        "warnings.csv": table("warning,program,versions with the hole,what the hole does,score,attackers use it now",
                              "EX-2026-71,FrameShop,before 3.10,a visitor without an account can take over the server,9.0,yes",
                              "EX-2026-72,LabelPrint,before 2.2,somebody with an account can become administrator,7.8,yes",
                              "EX-2026-73,Thumbs,before 1.0.10,a prepared picture lets somebody run a program,8.8,no",
                              "EX-2026-74,GateLine VPN,before 3.2,anybody can get in without a password,9.8,yes",
                              "EX-2026-75,DeskSync,before 6.1,somebody with an account can read files of others,6.5,yes"),
        "retest.txt": """THE FIXES, AND HOW THEY WERE CHECKED, Tuesday 24 November 2026      (Femi Ade)

T1  "The order page is repaired: you can't open other people's orders any more."
    Checked from outside, without the link from a mail:
      /order?no=5517         403
      /order/print?no=5517   403
    And with the right link from a mail:
      /order?no=5517         200

T2  "The account scan can't log in any more."
    I deleted the line of scan in the list of accounts, in my spreadsheet.

T3  "REMOTE01 doesn't take passwords any more."
    Changed in sshd_config on 23 November, and started SSH again. Then I tried it with a password:
      Permission denied (publickey)
    With my key I still get in.

T4  "If the disk of REC01 breaks, we can put everything back."
    I put yesterday's copy on an empty computer. Nora opened ten customers and five bills there: all fine.

T5  "The old file with orders is gone from the website."
    I took the link to it off the front page.
      /orders-2025.zip       200

T6  "FrameShop is up to date."
    I pressed the button "Update". It said: "Update started".
""",
        "nightly-copy.sh": """#!/bin/bash
# The nightly copy of REC01. Runs on REMOTE01, every night at 02:00 (local time). Femi, 2023
SOURCE="//192.168.20.10/records-old"
TARGET="/mnt/backup/records"
COPY_USER="copyjob"
COPY_PASS="Harbour-Oak-77"        # later: move this to a safe place
copy-tool --user "$COPY_USER" --password "$COPY_PASS" "$SOURCE" "$TARGET"
""",
        "sshd_config.txt": """# /etc/ssh/sshd_config on REMOTE01
Port 22
PermitRootLogin no
# people have keys. The scanner by the door can't use one
PasswordAuthentication yes
PubkeyAuthentication yes
""",
        "extra": ("glass-prices-old.txt", "Clear glass 14, matte glass 19, no glass 0. Prices of 2022!\n"),
    },
}

GUIDE = """HOW NORTHGATE REVIEW RATES A RISK

Find the evidence first. Then go down each list, and take the FIRST line that is true.

LIKELIHOOD
  5  The harm has already been done: the evidence shows it.
  4  Anybody on the internet can try it right now, without an account.
  3  An attacker first needs an account here.
  2  Only people inside the building can use it, or something else has to go wrong first (a disk that breaks, for example).
  1  Two or more other things have to go wrong first.

IMPACT
  5  Data of many clients gets out or is lost for good.
  4  Somebody gets control of a server, or of the nightly copy.
  3  Data of one client gets out, or work stops for a day.
  2  It's annoying, but the work goes on.
  1  Nobody would notice.

SCORE = likelihood x impact.

THE ORDER: the highest score comes first. The same score? Then the higher impact comes first.
Still the same? Then the lower number (R1 before R2).
"""

# (id, the finding, likelihood, impact)
RISKS = {
    "a": [("R1", "The website shows any invoice to anybody who changes the number in the address. (Evidence: web-access.log)", 5, 5),
          ("R2", "The account of somebody who left still works. With it, the whole list of clients can be exported. (Evidence: accounts, records-app.csv)", 5, 5),
          ("R3", "REMOTE01 takes passwords, so strangers can guess them all day. A right guess gives control of a server. (Evidence: remote-auth.log. Is there a login that was guessed?)", 4, 4),
          ("R4", "The nightly copy fails. If the disk of REC01 breaks, the records of all clients are lost. (Evidence: records-app.csv)", 2, 5),
          ("R5", "The script of the nightly copy has a password in it, and every account on REMOTE01 can read it. It gives control of the copies. (Evidence: server-checks.txt)", 3, 4),
          ("R6", "old-invoices.zip, with invoices of 300 clients, is in the public folder of the website. (Evidence: web-access.log. Did somebody download it?)", 4, 5),
          ("R7", "PageForge 2.8.4 has the hole EX-2026-32: a visitor can see what ONE other client typed in. (Evidence: warnings.csv)", 4, 3),
          ("R8", "The PC at the front desk doesn't lock by itself, so a visitor could type in it. Only the calendar is open there, and nobody has done it so far. (Evidence: Leo, by phone)", 2, 2)],
    "b": [("R1", "The website shows any order to anybody who changes the number in the address. (Evidence: web-access.log)", 5, 5),
          ("R2", "The account of a scanner that is long gone still works. With it, the whole list of customers can be exported. (Evidence: accounts, records-app.csv)", 5, 5),
          ("R3", "orders-2025.zip, a test file with the order of ONE customer, is in the public folder of the website. (Evidence: web-access.log. Did somebody download it?)", 5, 3),
          ("R4", "The script of the nightly copy has a password in it, and every account on REMOTE01 can read it. It gives control of the copies. (Evidence: server-checks.txt)", 3, 4),
          ("R5", "FrameShop 3.9 has the hole EX-2026-71: control of the server. No sign that it was used here. (Evidence: warnings.csv)", 4, 4),
          ("R6", "The nightly copy says \"finished\", but copies nothing. If the disk of REC01 breaks, everything about all customers is lost. (Evidence: records-app.csv)", 2, 5),
          ("R7", "The printer in the hall lets every visitor print the last job again. It's only price labels, and nobody has done it so far. (Evidence: Ben, by phone)", 2, 2)],
}
WEBSITE = {"a": (["index.html", "team.html", "prices.html", "opening-hours.html", "contact.html", "style.css", "logo.png", "forms.js"], "prices.html", "old-invoices.zip"),
           "b": (["index.html", "frames.html", "prices.html", "opening-hours.html", "contact.html", "style.css", "logo.png"], "opening-hours.html", "orders-2025.zip")}


def build(name: str) -> tuple[dict[str, str], Facts, dict[str, str]]:
    """({path in the case's folder: text}, the facts, {evidence file: ok / changed / missing / extra})"""
    c, docs, rng = CASES[name], DOCS[name], random.Random(CASES[name]["seed"])
    header, accounts = ACCOUNTS[name]
    pages, planned, new = WEBSITE[name]
    evidence = {
        "web-access.log": web_log(c, rng), "remote-auth.log": auth_log(c, rng), "records-app.csv": app_log(c, rng), "accounts.csv": table(header, *accounts),
        "website-baseline.csv": table("file,sha256", *(f"{p},{fake_hash(name + p)}" for p in sorted(pages))),
        "website-today.csv": table("file,sha256", *(f"{p},{fake_hash(name + p + (' changed' if p == planned else ''))}" for p in sorted([*pages, new]))),
        "nightly-copy.sh": docs["nightly-copy.sh"], "sshd_config.txt": docs["sshd_config.txt"],
    }
    facts = Facts(c, evidence)
    check(c, facts)
    missing = {"a": "firewall.log", "b": "router.log"}[name]
    listed = {f: hashlib.sha256(text.encode()).hexdigest() for f, text in evidence.items()} | {missing: fake_hash(missing)}
    manifest = table("file,sha256", *(f"{f},{listed[f]}" for f in sorted(listed)))
    status = dict.fromkeys(evidence, "ok") | {"accounts.csv": "changed", missing: "missing", docs["extra"][0]: "extra"}
    files = {f: (MADE_UP if f.endswith(".txt") else "") + docs[f] for f in ("scope.txt", "mail.txt", "network.txt", "earlier-report.txt", "server-checks.txt", "programs.csv", "warnings.csv", "retest.txt")}
    files["rating-guide.txt"] = GUIDE
    files["evidence/manifest.csv"] = manifest
    files["evidence-again/accounts.csv"] = evidence["accounts.csv"]
    files |= {f"evidence/{f}": text for f, text in evidence.items()}
    files["evidence/accounts.csv"] = table(header, *edited(name, accounts))
    files[f"evidence/{docs['extra'][0]}"] = docs["extra"][1]
    return files, facts, status


# ---------------------------------------------------------------- the questions
def number(n: int) -> str:
    return f"{n} | {n:,}" if n > 999 else str(n)


YAN = "(yes / ask / no)"


def questions_10a(name: str) -> list:
    a = name == "a"
    boss, office, it = ("Dana", "Leo", "Amir") if a else ("Nora", "Ben", "Femi")
    may = [
        ("You count the lines of web-access.log on your own PC.", "yes", "3l: is it on the list of what's in scope?"),
        (f"{office} asks you to look at the {'payment terminal' if a else 'cameras by the door'}. You start right away, because {office} works there.", "no", "3l: who owns it, and who may change the paper?"),
        (f"{office} offers a password, so that you can look something up in REC01. You use it.", "no", "3l: read the first line of what isn't allowed."),
        ("You open the page with the prices as an ordinary visitor, on Wednesday 11 March at 19:30.", "yes", "3l: the system, the way and the time: are all three all right?") if a else
        ("You open the page with the prices as an ordinary visitor, on Saturday 21 November at 11:00.", "yes", "3l: the system, the way and the time: are all three all right?"),
        ("The same page, on Saturday 14 March.", "no", "3l: a scope has days and hours too.") if a else
        ("The same page, on Wednesday 18 November.", "no", "3l: a scope has days too."),
        ("You'd like to phone Karl Stone, who used to work there.", "ask", "3l: is this person on the list of people that you may talk to?") if a else
        ("You'd like to phone Ivo in the workshop, about the strange thing on his screen.", "ask", "3l: is this person on the list of people that you may talk to?"),
        (f"You change the number behind /{'invoice' if a else 'order'}?no= a few times on the real website, to see if you get other people's pages.", "no", "3l: which data would you open, if it works?"),
        ("You put remote-auth.log on a website that draws nice charts of logs.", "no", "3l: where may the files go?"),
    ]
    qs = [(f"q{n}", f"May you do this? {YAN} yes = the paper allows it. ask = the paper sends you to {boss} first. no = the paper forbids it.\n  {text}", answer, hint)
          for n, (text, answer, hint) in enumerate(may, 1)]
    qs += [
        ("q9", "Who's the only person that can change the paper? (first name)", f"{boss} | {'Dana Whitlock' if a else 'Nora Vance'}", "3l: who signed, and what does the last part of scope.txt say?"),
        ("q10", f"{it}'s mail and the list of accounts are the client's words. Which sentence of the mails can you CHECK with the evidence?\n"
         + ("  a) The terminal has been slow.   b) Karl's account was closed on his last day.   c) A stranger called a client." if a else
            "  a) A customer got a false bill.   b) Ivo saw something strange.   c) All accounts belong to people who work here, or to Femi."), "b" if a else "c",
         "7j: a fact has a source. For which of the three do you have a file?"),
        ("q11", ("Leo says that the case is clear: the address with hundreds of errors did it. What do you do with that?\n" if a else "Femi says that the program with the hundreds of strange pages got nothing at all. What do you do with that?\n")
         + "  a) write it in the report, because they know their company   b) treat it as something to check   c) leave it out: it can't be true", "b", "7j: is it a fact, or what somebody thinks?"),
        ("q12", "Something is missing in the material, and it matters. What do you do?\n  a) guess, and don't mention it   b) wait until it comes   c) ask for it, go on with the rest, and write down that it's missing   d) get it yourself from their server", "c",
         "10a: The idea, part 3."),
    ]
    return qs


def questions_10b(name: str, f: Facts) -> list:
    a = name == "a"
    remote = ("67 minutes", "10:00", "take away") if a else ("12 minutes", "18:00", "add")
    tfu = "(true / false / unknown)"
    claims = {"a": [("false", "8l: what does sshd_config.txt say? A line that starts with # does nothing."), ("true", "8l: look for the line about root."),
                    ("false", "7f: somebody left in January. Which copy of the list can you trust?"), ("false", "7i: versions are read part by part. Is 4.10 older than 4.9?"),
                    ("unknown", "7j: which file could show that? Is there one?"), ("true", "8i: which ports does server-checks.txt show?")],
              "b": [("false", "8l: what does sshd_config.txt say?"), ("true", "8e: who's in the line of sudo in server-checks.txt?"),
                    ("false", "7f: read the remark in the copy of the list that you can trust."), ("false", "7i: versions are read part by part. Is 3.9 newer than 3.10?"),
                    ("unknown", "7j: which file could show that? Is there one?"), ("true", "8i: which ports does server-checks.txt show?")]}[name]
    pages, planned, new = WEBSITE[name]
    qs = [
        ("q1", "One file isn't the one that was on the list any more. There's another copy in the folder evidence-again. Does the hash of that copy fit the list? (yes or no)", "yes", "7e: compare it with the line in manifest.csv."),
        ("q2", f"REMOTE01's clock: how many minutes is it away from UTC, and which way? To get UTC from a time in remote-auth.log, you ...\n  a) {'take 60 minutes away' if a else 'change nothing: it says +00:00'}"
         f"   b) take {remote[0]} away   c) add {remote[0]}   d) {'take 7 minutes away' if a else 'add 5 hours'}", "b" if a else "c", f"7j: at {remote[1]} UTC, what did this clock show?"),
        ("q3", "REC01's clock: to get UTC from a time in records-app.csv, you ...\n  a) take 1 hour away   b) add 1 hour   c) change nothing" if a else
         "REC01's clock: to get UTC from a time in records-app.csv, you ...\n  a) take 5 hours away   b) add 5 hours   c) change nothing", "a" if a else "b", "7j: what did this clock show, and what was it in UTC?"),
        ("q4", f"web-access.log has a hole. A program looks at the website every {CASES[name]['monitor_minutes']} minutes (/health), so there should never be a longer silence. What's the time of the last line BEFORE the hole, as it's written there? (HH:MM)",
         f.hole[0], "10b: The idea, part 2."),
        ("q5", "And the time of the first line AFTER the hole? (HH:MM)", f.hole[1], "10b: The idea, part 2."),
        ("q6", "What may you write about those hours?\n  a) nothing happened on the website   b) the attacker deleted the lines   c) the log doesn't show what happened then", "c", "10b: The idea, part 2: a missing line isn't proof of anything."),
        ("q7", f"Could these logs show that the account {'kstone was used in February' if a else 'scan was used in October'}? (yes or no)", "no", "10b: The idea, part 2: which days do they cover?"),
        ("q8", "Compare the two lists of the website's files. Which file is new?", new, "7e: a name that's only in the second list."),
        ("q9", "Which file was changed, but can be explained with a mail?", planned, "7e: the same name with another hash. Who wrote about it?"),
    ]
    return qs + [(f"c{n}", f"S{n} of the earlier report: is it right, going by YOUR evidence? {tfu}", answer, hint) for n, (answer, hint) in enumerate(claims, 1)]


def questions_10c(name: str, f: Facts) -> list:
    a = name == "a"
    thing = "invoices" if a else "orders"
    return [
        ("q1", "Which address got the most answers with status 404 on the website?", f.loud, "9c: count the 404 lines for each address."),
        ("q2", "How many of that address's requests were answered with status 200?", number(f.loud_ok), "9c: the same address, another status."),
        ("q3", f"How often was the file {CASES[name]['archive'][1:]} really given to somebody (status 200)?", number(f.archive), "9c: look for its name in web-access.log, and look at the status."),
        ("q4", "How many failed logins are there in remote-auth.log, all together?", number(f.failed), "9d: count the lines with \"Failed password\"."),
        ("q5", "One login on REMOTE01 worked in another way than all the others. Which account was it?", f.account, "8k: first the lines with \"Accepted\". What comes after that word?"),
        ("q6", "From which address?", f.attacker, "8k: the same line."),
        ("q7", "How many failed logins did that account have before it?", number(f.failed_here), "7g: count the failed lines of this one account."),
        ("q8", "So how did they get in, most likely?\n  a) they guessed fast: hundreds of tries in minutes   b) they guessed slowly: one try every half hour or so   c) they already knew the password", "c" if a else "b",
         "7g: how many tries, and how far apart?"),
        ("q9", "How many clients or customers were in the file that this account exported from REC01? (one row each)", number(f.rows), "8k: what did the account do afterwards? Look in records-app.csv."),
        ("q10", f"How many DIFFERENT {thing} did that address really get from the website? (status 200, every number once)", number(len(f.leaked)), "10c: The idea, part 3."),
        ("q11", f"What's the {'lowest' if a else 'highest'} number of those {thing}?", number(f.leaked[0] if a else f.leaked[-1]), "9c: put the numbers in order. Only the ones with status 200."),
        ("q12", "The account copyjob is in records-app.csv every night. What do you make of it?\n"
         "  a) an attack on REC01   b) a program with a wrong password: there's no copy   c) everything is fine   d) the job runs, but copies nothing", "b" if a else "d", "7g: a program always does the same. But what does it say?"),
        ("q13", ("Which sentence is a FACT?\n  a) Karl Stone stole the list of clients.   b) The account kstone exported a list of clients.   c) Karl Stone gave his password to somebody." if a else
                 "Which sentence is a FACT?\n  a) The attacker is a former customer.   b) The attacker sent the false bill.   c) The account scan exported a list of customers."), "b" if a else "c", "7j: what does the log know, and what doesn't it know?"),
    ]


def questions_10d(name: str) -> list:
    a = name == "a"
    proof = "(proven / failed / not proven)"
    tests = {"a": [("failed", "10d: The idea, part 3. Was every way in tried, and what came out?"), ("proven", "10d: The idea, part 3: was the bad thing itself tried again?"),
                   ("failed", "8l: what does the log say, after the change?"), ("not proven", "3i: when do you know that a copy is good?"),
                   ("proven", "10d: The idea, part 3: was the bad thing itself tried again?"), ("proven", "7i: compare 2.10 and 2.9 part by part.")],
             "b": [("proven", "10d: The idea, part 3: the bad thing, the way around it, and the good thing."), ("not proven", "10d: The idea, part 3: what was changed, and was a login tried?"),
                   ("proven", "8l: who tried what, and what happened?"), ("proven", "3i: when do you know that a copy is good?"),
                   ("failed", "10d: The idea, part 3: what does the status say?"), ("not proven", "7i: do you know which version is there now?")]}[name]
    page = "invoice" if a else "order"
    qs = [
        ("q1", "Five warnings are in warnings.csv. For how many of them does the client have the program, in a version with the hole?", "3 | three", "7i: first question: do we have it, in that version?"),
        ("q2", "Which program do you update first?", "KeyDesk" if a else "FrameShop", "7i: used by attackers now, and reachable from the internet?"),
        ("q3", "And which one second?", "PrintHelper" if a else "DeskSync", "7i: is one of the rest used by attackers now? If not, the score decides."),
        ("q4", f"What removes the CAUSE of R1?\n  a) longer {page} numbers   b) WEB01 checks if this visitor may see this {page}   c) blocking the attacker's address   d) asking people not to change the number", "b",
         "3e: two questions: who are you, and what may you do? Which one is missing here?"),
        ("q5", ("What do you do about R2, and in which order?\n  a) delete the account and all its logs   b) switch the account off, keep the logs, then look for other accounts like it   c) send Karl a new password" if a else
                "What do you do about R2, and in which order?\n  a) delete the account and all its logs   b) switch the account off, keep the logs, then look for other accounts like it   c) give the account a longer password"), "b",
         "3k: contain, and keep the evidence."),
        ("q6", "The password in nightly-copy.sh: what comes first?\n  a) hide the script   b) change the password   c) write to the maker of the script", "b", "6j: a secret that others could read isn't one any more."),
    ]
    return qs + [(f"t{n}", f"T{n} in retest.txt: what does the check show about the sentence between the quotes? {proof}", answer, hint) for n, (answer, hint) in enumerate(tests, 1)]


QUIZ = {
    "10a_assignment": ("10a", [
        ("q1", "You find an open door to a system that isn't in your written scope. What do you do?\n  a) look inside for a moment, to tell the client more   b) leave it alone, and tell the client that you saw it   c) say nothing", "b", "The idea, part 1: what does the paper do for you?"),
        ("q2", "Which one is an assumption, and not a fact?\n  a) the log has 300 lines   b) the clock was probably right   c) the paper was signed on Friday", "b", "The idea, part 3: which one did nobody check?"),
        ("q3", "A colleague of the client asks for something extra that isn't in the scope. Who can say yes?\n  a) the colleague   b) your own boss   c) the person who signed the paper", "c", "The idea, part 1: who can change it?"),
        ("q4", "Which question to a client is the most useful?\n  a) \"Can you send me everything about your network?\"   b) \"Was anybody still using this account after 31 January? I need it by Thursday, to know if a login was normal.\"   c) \"Is your security good?\"", "b", "The idea, part 3: one thing, a reason and a day."),
    ]),
    "10b_evidence": ("10b", [
        ("q1", "The hash of a log file isn't the one on the list. What do you know for sure?\n  a) an attacker changed it   b) it isn't the same file any more   c) the list is wrong", "b", "The idea, part 1: what can a hash tell you, and what not?"),
        ("q2", "A server writes a line at least every 10 minutes. At night, there's no line for 2 hours. What do you write in the report?\n  a) nothing happened in those 2 hours   b) lines are missing for 2 hours, reason unknown   c) somebody was hiding something", "b", "The idea, part 2: a missing line isn't proof of anything."),
        ("q3", "It's 14:00 UTC, and a server's clock shows 16:03. Its log says 09:33. What was that in UTC? (HH:MM)", "07:30 | 7:30", "The idea, part 3: how far is this clock away from UTC?"),
        ("q4", "Nobody can show you a file for or against a sentence in an old report. What is the sentence?\n  a) true   b) false   c) unknown", "c", "The idea, part 4: three answers, and not two."),
        ("q5", "You opened a CSV from the evidence in Excel and pressed Save. What happened?\n  a) nothing: you didn't change a number   b) the file may be different now, so its hash doesn't fit any more   c) the file is safer now", "b", "The idea, part 1: work on a copy."),
    ]),
    "10c_what_happened": ("10c", [
        ("q1", "One address sent 2,000 requests and got only 404. Another one sent 12, and all of them worked. Which one do you look at first?\n  a) the one with 2,000   b) the one with 12", "b", "The idea, part 1: loud isn't dangerous."),
        ("q2", "People log in on a server called DOOR, and go on to FILES from there. Whose address does the log of FILES show?\n  a) their address at home   b) the inside address of DOOR   c) no address", "b", "The idea, part 2: who's knocking at FILES?"),
        ("q3", "Somebody opened the pages 7, 8, 8, 9 and 12. Page 12 was a 404. How many different pages did they get?", "3 | three", "The idea, part 3: every page once, and only the ones that worked."),
        ("q4", "Two logs have a login at almost the same time, and it's the same account. What do you check before you connect them?\n  a) if both clocks were turned into UTC   b) if both logs are equally long   c) if the account has a strong password", "a", "The idea, part 2: what's \"the same time\"?"),
        ("q5", "Your timeline has a line without a source. What do you do with it?\n  a) keep it, because it's probably right   b) find the source, or move it to \"what we think\"   c) guess a time for it", "b", "The idea, part 4: what makes a line a fact?"),
    ]),
    "10d_risks_and_fixes": ("10d", [
        ("q1", "A hole is terrible, but somebody would first need a key to the building and an account. Another one is less bad, but everybody on the internet can use it. Can the second one come first? (yes or no)", "yes", "The idea, part 1: two numbers, not one."),
        ("q2", "A weak spot was fixed. Which check proves it?\n  a) the change is in the notes   b) the bad thing is tried again, and it fails now   c) the administrator is sure", "b", "The idea, part 3: what does a proof look like?"),
        ("q3", "The fix works: the bad request is refused. But now normal visitors can't open their own page either. Is the work finished? (yes or no)", "no", "The idea, part 3: the good thing has to go on working."),
        ("q4", "A step in a plan needs three things: what, by when, and ...?", "who | who does it | an owner | owner | a person | a name | by whom | whom", "The idea, part 2: what happens with a job that belongs to everybody?"),
        ("q5", "A log says \"backup finished\". What does that prove?\n  a) that you can get everything back   b) that a program reached its last line   c) that the disk is full", "b", "The idea, part 3: is that the thing that you want to be sure of?"),
    ]),
    "10e_report_and_talk": ("10e", [
        ("q1", "Which first sentence is best for the owner of a company?\n  a) \"We analyzed 1,400 lines of an access log.\"   b) \"Somebody copied the addresses of your customers, and the hole is still open.\"   c) \"This report has four chapters.\"", "b", "The idea, part 1: what does the reader need first?"),
        ("q2", "Where does the list of times and addresses belong?\n  a) in the page for the manager   b) in the appendix   c) nowhere", "b", "The idea, part 1: two readers."),
        ("q3", "You found a password in a file. What do you write in the report?\n  a) the password, as proof   b) where it was, and that it has to be changed   c) nothing", "b", "The idea, part 3: who will read this report in a year?"),
        ("q4", "Somebody asks a question in the talk, and you don't know the answer. What's best?\n  a) \"I don't know. I can look it up by tomorrow.\"   b) a guess that sounds sure   c) \"That's not important.\"", "a", "The idea, part 4: what is your word worth afterwards?"),
        ("q5", "Which sentence is written without blame?\n  a) \"Leo spoiled the evidence.\"   b) \"The list was changed on its way to us, so we used the second copy.\"   c) \"Somebody was careless with the list.\"", "b", "The idea, part 2: what happened, and not who's to blame."),
    ]),
}


# ---------------------------------------------------------------- the tables that the learner fills in
def rows(header: list[str], lines: list[list[str]]) -> str:
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows([header, *lines])
    return out.getvalue()


def tables(name: str, f: Facts, status: dict[str, str]) -> dict[str, tuple[str, str]]:
    """{file: (the learner's copy, the reference)}"""
    todo = "FILLMEIN"
    timeline = [[w.strftime(STAMP), system, account, event] for w, system, account, event in f.timeline]
    ranked = sorted(RISKS[name], key=lambda r: (-r[2] * r[3], -r[3], r[0]))
    place = {r[0]: str(n) for n, r in enumerate(ranked, 1)}
    head = ["id", "likelihood", "impact", "score", "place", "finding"]
    return {
        f"10b_evidence/evidence_{name}.csv": (rows(["file", "status"], [[file, todo] for file in sorted(status)]), rows(["file", "status"], [[file, status[file]] for file in sorted(status)])),
        f"10c_what_happened/timeline_{name}.csv": (rows(["time_utc", "system", "account", "event"], [[todo, todo, todo, event] for event in sorted(r[3] for r in timeline)]),
                                                   rows(["time_utc", "system", "account", "event"], timeline)),
        f"10d_risks_and_fixes/risks_{name}.csv": (rows(head, [[r[0], todo, todo, todo, todo, r[1]] for r in RISKS[name]]),
                                                  rows(head, [[r[0], str(r[2]), str(r[3]), str(r[2] * r[3]), place[r[0]], r[1]] for r in RISKS[name]])),
    }


# ---------------------------------------------------------------- the reports
def report(name: str, f: Facts, reference: bool) -> str:
    c = CASES[name]
    client = c["company"]
    if not reference:
        return f"""# What happened at {client}

*{client} is a made-up company. This is an exercise.*

## In short

FILLMEIN

## What this means for you

FILLMEIN

## What to do

- FILLMEIN (owner: FILLMEIN, by: FILLMEIN)

## What we don't know

- FILLMEIN

## What is already good

- FILLMEIN
"""
    if name == "a":
        return f"""# What happened at Juniper Vets

*Juniper Vets is a made-up company. This is an exercise.*

## In short

In the night of 3 to 4 March, somebody used the old account of a vet who left in January, and copied the list of all {f.rows} clients. The same person also opened {len(f.leaked)} invoices on your website. The account still works and the hole in the website is still open, so both have to be closed today.

## What this means for you

Names, phone numbers and invoices of your clients are in the hands of a stranger. One client has already had a strange call, and there may be more. Your records are still there, and nothing shows that they were changed.

The many errors in the night before came from somebody else. That visitor got nothing but your public pages.

There is one more surprise: your nightly copy has failed on every night that we could see. If the computer with the records breaks tomorrow, you lose everything.

## What to do

- Switch off the old account, and look for others like it (owner: Amir, by: 2026-03-20)
- Take the invoice page and the old file with invoices off the website, until each client can only see their own (owner: Amir, by: 2026-03-20)
- Ask a lawyer whether you have to report this, and prepare a short text for your clients (owner: Dana, by: 2026-03-23)
- Repair the nightly copy, and put one copy back as a test (owner: Amir, by: 2026-03-27)
- Let people work from home only with a key, not with a password (owner: Amir, by: 2026-03-27)
- Write down who switches off an account when somebody leaves (owner: Leo, by: 2026-04-17)

## What we don't know

- How the stranger knew the password. It was right the first time.
- Who it was. The account belongs to Karl Stone, but that does not show who was typing.
- Whether the account was used before 2 March. The files that we have begin on that day.
- What happened on the website for about three hours on the afternoon of 4 March. That part of its diary is missing.

## What is already good

- The computer with the records cannot be reached directly from the internet.
- Leo took the client's call seriously, and you asked for help within days.
"""
    return f"""# What happened at Tidewater Framing

*Tidewater Framing is a made-up company. This is an exercise.*

## In short

Yes, somebody got in. In the evening of 10 November, a stranger guessed the password of an old scanner, and copied the list of all {f.rows} customers. The same person opened {len(f.leaked)} orders on your website, and that hole is still open.

## What this means for you

Names, addresses and orders of your customers are in the hands of a stranger. False bills with the right order number, like the one on 12 November, are what you can expect now. Your own records are still there, and nothing shows that they were changed.

Another visitor searched your website for forgotten files on the same day, and found one: an old test file with the order of one customer.

Your nightly copy says "finished" every morning, but it copies nothing. If the computer with the records breaks, you lose everything.

## What to do

- Switch off the account of the old scanner (owner: Femi, by: 2026-11-27)
- Take the order page and the old test file off the website, until each customer can only see their own order (owner: Femi, by: 2026-11-27)
- Update the shop program: strangers are using a known hole in it (owner: Femi, by: 2026-11-27)
- Warn your customers about false bills, and ask a lawyer whether you have to report this (owner: Nora, by: 2026-11-30)
- Repair the nightly copy, and put one copy back as a test (owner: Femi, by: 2026-12-04)
- Go through the list of accounts together, twice a year (owner: Ben, by: 2026-12-18)

## What we don't know

- Who it was. We only know from which connection they came.
- Whether the false bill came from the same person. It fits, but nothing proves it.
- Whether there are more false bills. Only one customer has called so far.
- What happened on the website during some hours on 11 November. That part of its diary is missing.

## What is already good

- Only one person can change the settings of the server for working at home.
- Femi made a list of all files before sending them. That is how we could see that one of them had changed.
"""


def appendix(name: str, f: Facts, reference: bool) -> str:
    c = CASES[name]
    client = c["company"]
    if not reference:
        return f"""# Technical appendix: {client}

*{client} is a made-up company. This is an exercise.*

## Scope and method

FILLMEIN

## The evidence

FILLMEIN

## Timeline

| Time (UTC) | What happened | Source |
|---|---|---|
| FILLMEIN | FILLMEIN | FILLMEIN |

## Findings

FILLMEIN

## Fixes and proof

FILLMEIN
"""
    a = name == "a"
    logs = {"WEB01": "web-access.log", "REMOTE01": "remote-auth.log", "REC01": "records-app.csv", "phone": "mail.txt"}
    page = "invoice" if a else "order"
    what = {"first_visit": f"first visit of {f.attacker} to the website", "remote_login": f"{f.account} logs in with a password, from {f.attacker}",
            "app_login": f"{f.account} logs in on REC01, from 192.168.20.9 (REMOTE01)", "export": f"{f.account} exports {c['export_file']}, {f.rows} rows",
            "pages_first": f"{f.attacker} opens the first {page} ({page} numbers one after another)", "pages_last": f"the last one: {len(f.leaked)} different {page}s in all",
            "remote_logout": f"{f.account} logs out on REMOTE01", "reported": "a client phones about a strange call" if a else "a customer phones about a false bill"}
    lines = "\n".join(f"| {w.strftime(STAMP)} | {what[event]} | {logs[system]} |" for w, system, _, event in f.timeline)
    ranked = sorted(RISKS[name], key=lambda r: (-r[2] * r[3], -r[3], r[0]))
    findings = "\n".join(f"{n}. **{r[0]}, score {r[2] * r[3]}** ({r[2]} x {r[3]}): {r[1].split(' (Evidence')[0]}" for n, r in enumerate(ranked, 1))
    results = [answer for key, _, answer, _ in questions_10d(name) if key.startswith("t")]
    claims = re.findall(r'^T(\d)  "(.+)"', DOCS[name]["retest.txt"], re.M)
    proofs = "\n".join(f"- T{n}, {text.rstrip('.')}: **{result}**" for (n, text), result in zip(claims, results))
    boss, period, missing, clock = (("Dana Whitlock", "9 to 20 March 2026", "firewall.log", "REMOTE01 is 67 minutes ahead of UTC (local time, and 7 minutes fast), REC01 one hour (local time). WEB01 writes UTC.") if a else
                                    ("Nora Vance", "16 to 27 November 2026", "router.log", "REMOTE01 writes UTC, but is 12 minutes slow. WEB01 and REC01 write local time, 5 hours behind UTC."))
    guess = ("The password was right the first time, so it was known, and not guessed. We don't know from where." if a else
             f"The password was guessed slowly: {f.failed_here} wrong tries, about 37 minutes apart. The limit for wrong passwords never noticed it.")
    loud = (f"The address {f.loud} ({f.loud_errors} answers with 404) got {f.loud_ok} public pages, and nothing else." if a else
            f"The address {f.loud} ({f.loud_errors} answers with 404) did get one file: orders-2025.zip.")
    return f"""# Technical appendix: {client}

*{client} is a made-up company. This is an exercise.*

## Scope and method

Permission signed by {boss}, for {period}. We read and compared the files that we were given. We did not log in anywhere, and did not test the website.

## The evidence

- 7 files fit the list of hashes (manifest.csv). accounts.csv had been changed, so we used the second copy, which does fit. {missing} is still missing. One more file was not on the list, and says nothing about the case.
- Clocks, compared on the first day of the review: {clock} All times below are in UTC.
- web-access.log has a hole between {f.hole[0]} and {f.hole[1]} (as written in the log). The server was off for some time that day.
- The earlier report is wrong in three points: S1 (passwords), S3 (old accounts) and S4 (version numbers). S5 can't be checked.

## Timeline

| Time (UTC) | What happened | Source |
|---|---|---|
{lines}

{guess} {loud}

## Findings

Rated with our guide: likelihood x impact.

{findings}

## Fixes and proof

{proofs}

"Failed" and "not proven" have to be done again before this case can be closed. The password in nightly-copy.sh isn't repeated here. It has to be changed.
"""


def main() -> None:
    for root, reference in ((COURSE, False), (HERE, True)):
        for folder, (item, questions) in QUIZ.items():
            write(root, f"{C}/{folder}/quiz.txt", answers_file(item, questions, reference))
        for name in CASES:
            files, facts, status = build(name)
            for path, text in files.items():
                write(root, f"{C}/case-{name}/{path}", text)
            asked = {"10a_assignment": ("10a", questions_10a(name)), "10b_evidence": ("10b", questions_10b(name, facts)),
                     "10c_what_happened": ("10c", questions_10c(name, facts)), "10d_risks_and_fixes": ("10d", questions_10d(name))}
            for folder, (item, questions) in asked.items():
                assert all(re.match(r"\w+: ", hint) for *_, hint in questions), folder
                write(root, f"{C}/{folder}/answers_{name}.txt", answers_file(item, questions, reference))
            for path, both in tables(name, facts, status).items():
                write(root, f"{C}/{path}", both[reference])
            write(root, f"{C}/10e_report_and_talk/report_{name}.md", report(name, facts, reference))
            write(root, f"{C}/10e_report_and_talk/appendix_{name}.md", appendix(name, facts, reference))
            if reference:
                print(f"case {name}: {len(facts.web)} web lines, {len(facts.auth)} auth lines, {len(facts.app)} app rows; {len(facts.leaked)} pages, {facts.failed} failed logins, hole {facts.hole}")
    print(f"wrote both cases of course10 into {COURSE} and {HERE}")


if __name__ == "__main__":
    main()
