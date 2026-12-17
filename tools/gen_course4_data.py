"""Generate course4's datasets (deterministic) into both repos.

    python tools/gen_course4_data.py ../MiloCyberCourse

All IPs come from the documentation-only ranges (RFC 5737): 192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24.
All people, usernames and passwords are made up.
"""
from __future__ import annotations

import csv
import io
import math
import random
import sys
from datetime import datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
C4 = "courses/course4-pythonExcel"

AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_2) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Safari/605.1.15",
    "Mozilla/5.0 (X11; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_2 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148",
]
PAGES = ["/", "/index.html", "/about", "/blog", "/blog/hello-world", "/blog/lc3-is-fun", "/contact",
         "/static/site.css", "/static/app.js", "/images/logo.png", "/favicon.ico", "/products", "/products/42"]


def apache(ip, when, method, path, status, size, agent):
    stamp = when.strftime("%d/%b/%Y:%H:%M:%S +0000")
    return f'{ip} - - [{stamp}] "{method} {path} HTTP/1.1" {status} {size} "-" "{agent}"'


def access_log(seed=4):
    rng = random.Random(seed)
    start = datetime(2026, 12, 16, 0, 0, 0)
    lines = []
    visitors = [f"192.0.2.{i}" for i in rng.sample(range(2, 250), 35)] + \
               [f"203.0.113.{i}" for i in rng.sample(range(2, 250), 10)]
    for _ in range(2600):
        ip = rng.choice(visitors[:8]) if rng.random() < 0.35 else rng.choice(visitors)
        when = start + timedelta(seconds=rng.randint(0, 86399))
        path = rng.choice(PAGES)
        status = 200 if rng.random() < 0.93 else rng.choice([304, 404, 500])
        lines.append((when, apache(ip, when, "GET", path, status, rng.randint(200, 40000) if status == 200 else 0,
                                   rng.choice(AGENTS))))
    # the brute forcer: 240 POSTs to /wp-login.php in ~4 minutes
    t = datetime(2026, 12, 16, 3, 14, 0)
    for i in range(240):
        t += timedelta(seconds=rng.choice([0, 1, 1, 1, 2]))
        lines.append((t, apache("198.51.100.23", t, "POST", "/wp-login.php", 401, 312, "python-requests/2.31")))
    # a slow attacker: 36 attempts over 6 hours (never 20 in one minute -> should NOT be flagged)
    t = datetime(2026, 12, 16, 9, 0, 0)
    for i in range(36):
        t += timedelta(minutes=10)
        lines.append((t, apache("198.51.100.77", t, "POST", "/wp-login.php", 401, 312, "curl/8.5.0")))
    # a vulnerability scanner: lots of 404s for juicy paths
    t = datetime(2026, 12, 16, 14, 2, 0)
    juicy = ["/.env", "/.git/config", "/admin", "/phpmyadmin/", "/wp-admin/", "/backup.zip", "/config.php",
             "/server-status", "/.aws/credentials", "/debug", "/api/v1/users", "/shell.php"]
    for i in range(150):
        t += timedelta(seconds=rng.choice([0, 1, 2]))
        lines.append((t, apache("203.0.113.66", t, "GET", rng.choice(juicy) + ("" if i % 3 else f"?id={i}"), 404, 0,
                                "Mozilla/5.0 (compatible; Nmap Scripting Engine)")))
    # a legit user who mistyped their password a few times, then logged in
    t = datetime(2026, 12, 16, 18, 30, 0)
    for status in (401, 401, 401, 200):
        t += timedelta(seconds=20)
        lines.append((t, apache("192.0.2.200", t, "POST", "/wp-login.php", status, 312, AGENTS[0])))
    lines.sort(key=lambda x: x[0])
    text = [line for _, line in lines]
    # a few malformed lines (truncated, junk) that must be skipped, not crash the parser
    for k, junk in zip((100, 1200, 2500), ['192.0.2.9 - - [16/Dec/2026:01:0', "", "\x16\x03\x01 garbage TLS bytes"]):
        text.insert(k, junk)
    return "\n".join(text) + "\n"


def auth_log(seed=5):
    rng = random.Random(seed)
    out = []
    t = datetime(2026, 12, 15, 22, 0, 0)
    pid = 1000

    def emit(msg, proc="sshd"):
        nonlocal pid
        pid += rng.randint(1, 9)
        out.append(f"{t.strftime('%b %d %H:%M:%S')} web01 {proc}[{pid}]: {msg}")

    def port():
        return rng.randint(30000, 65000)

    users = ["root", "admin", "test", "oracle", "ubuntu", "pi", "postgres", "user", "git", "deploy"]
    while t < datetime(2026, 12, 16, 12, 0, 0):
        t += timedelta(seconds=rng.randint(20, 400))
        r = rng.random()
        if r < 0.12:
            emit("pam_unix(cron:session): session opened for user root(uid=0) by (uid=0)", "CRON")
        elif r < 0.16:
            emit(f"Accepted publickey for milo from 192.0.2.10 port {port()} ssh2: ED25519 SHA256:q9Xb0Lk3xF0Ae0r8kQ")
        elif r < 0.55:
            ip = f"203.0.113.{rng.choice([5, 17, 99, 140, 201])}"
            u = rng.choice(users)
            if u in ("root", "ubuntu", "git", "deploy"):
                emit(f"Failed password for {u} from {ip} port {port()} ssh2")
            else:
                emit(f"Invalid user {u} from {ip} port {port()}")
                emit(f"Failed password for invalid user {u} from {ip} port {port()} ssh2")
        else:
            emit(f"Connection closed by 192.0.2.{rng.randint(2, 99)} port {port()} [preauth]")
    # the successful attack: 198.51.100.42 hammers 'deploy' and gets in
    t = datetime(2026, 12, 16, 3, 0, 0)
    attack = []
    for i in range(57):
        t += timedelta(seconds=rng.randint(1, 4))
        u = "deploy" if i % 3 else rng.choice(["root", "admin"])
        attack.append((t, f"Failed password for {u} from 198.51.100.42 port {port()} ssh2"))
    t += timedelta(seconds=3)
    attack.append((t, f"Accepted password for deploy from 198.51.100.42 port {port()} ssh2"))
    t += timedelta(seconds=1)
    attack.append((t, "pam_unix(sshd:session): session opened for user deploy(uid=1001) by (uid=0)"))
    # a real admin who fat-fingers their password twice (not an attack)
    t2 = datetime(2026, 12, 16, 8, 15, 0)
    benign = [(t2, "Failed password for milo from 192.0.2.10 port 51515 ssh2"),
              (t2 + timedelta(seconds=6), "Failed password for milo from 192.0.2.10 port 51516 ssh2"),
              (t2 + timedelta(seconds=12), "Accepted password for milo from 192.0.2.10 port 51517 ssh2")]
    merged = [(datetime.strptime("2026 " + l[:15], "%Y %b %d %H:%M:%S"), l) for l in out]
    for when, msg in attack + benign:
        pid += 3
        merged.append((when, f"{when.strftime('%b %d %H:%M:%S')} web01 sshd[{pid}]: {msg}"))
    merged.sort(key=lambda x: x[0])
    return "\n".join(l for _, l in merged) + "\n"


def passwords(seed=6):
    rng = random.Random(seed)
    common = ["123456", "password", "123456789", "qwerty", "12345678", "111111", "iloveyou", "dragon", "monkey",
              "letmein", "football", "baseball", "sunshine", "princess", "admin", "welcome", "shadow", "master",
              "superman", "trustno1", "hello123", "freedom", "whatever", "qazwsx", "password1", "abc123"]
    bases = ["summer", "winter", "dragon", "monkey", "soccer", "pokemon", "minecraft", "batman", "chicken",
             "pizza", "hunter", "tiger", "purple", "starwars", "ninja"]
    first = ["alex", "sam", "jordan", "taylor", "casey", "riley", "morgan", "jamie", "drew", "quinn", "avery",
             "parker", "reese", "skyler", "rowan", "emery", "finley", "harper", "kai", "logan", "milo", "nova"]
    rows, used = [], set()
    for i in range(1500):
        while True:
            user = f"{rng.choice(first)}{rng.choice(['', '_', '.'])}{rng.randint(1, 999)}"
            if user not in used:
                used.add(user)
                break
        r = rng.random()
        if r < 0.30:
            pw = rng.choices(common, weights=[30 - k for k in range(len(common))])[0]
        elif r < 0.55:
            pw = rng.choice(bases) + rng.choice(["", "1", "12", "123", "2024", "2025", "!", "1!", "99"])
            if rng.random() < 0.3:
                pw = pw.capitalize()
        elif r < 0.68:
            name = user.rstrip("0123456789._")
            pw = name + rng.choice(["123", "1", "2026", "!", "pass"])
        elif r < 0.85:
            pw = "".join(rng.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(rng.randint(6, 10)))
            pw += str(rng.randint(0, 99))
        else:
            alphabet = "abcdefghijkmnopqrstuvwxyzABCDEFGHJKLMNPQRSTUVWXYZ23456789!@#$%"
            pw = "".join(rng.choice(alphabet) for _ in range(rng.randint(12, 20)))
        rows.append((user, f"{user.replace('.', '')}@example.com", pw))
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["username", "email", "password"])
    w.writerows(rows)
    return buf.getvalue()


def expenses(seed=7):
    """Most employees' amounts follow Benford's law (log-uniform); one fabricates theirs."""
    rng = random.Random(seed)
    honest = ["Avery Chen", "Jordan Patel", "Sam Okafor", "Riley Novak", "Casey Moreau", "Quinn Larsen",
              "Morgan Silva", "Drew Kowalski"]
    faker = "Taylor Brandt"
    vendors = ["Airline", "Hotel", "Taxi", "Restaurant", "Office Supply Co", "Conference", "Software", "Train"]
    rows = []
    start = datetime(2026, 1, 1)
    for person in honest + [faker]:
        for _ in range(rng.randint(70, 110)):
            day = start + timedelta(days=rng.randint(0, 340))
            if person == faker:
                # made-up numbers: people pick "random-looking" amounts evenly, and stay under the $500 approval limit
                amount = rng.choice([rng.uniform(300, 499.99), rng.uniform(40, 99.99), rng.uniform(600, 999)])
            else:
                amount = 10 ** rng.uniform(0.7, 3.4)  # $5 .. $2500, log-uniform -> Benford
            rows.append((day.strftime("%Y-%m-%d"), person, rng.choice(vendors), f"{amount:.2f}"))
    rows.sort()
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["date", "employee", "vendor", "amount"])
    w.writerows(rows)
    return buf.getvalue()


def critters(seed=8):
    """An original monster-collecting game's stats (all names made up)."""
    rng = random.Random(seed)
    types = ["Fire", "Water", "Grass", "Electric", "Rock", "Ghost", "Ice", "Steel"]
    bias = {"Fire": (8, 0, -2), "Water": (0, 6, 0), "Grass": (-2, 4, 2), "Electric": (4, -4, 12),
            "Rock": (2, 14, -10), "Ghost": (6, -2, 6), "Ice": (0, 0, 0), "Steel": (0, 18, -8)}
    syll = ["zor", "fla", "mi", "ku", "tor", "bel", "gra", "pix", "dun", "vo", "sha", "lum", "rak", "zee", "nox", "pi"]
    rows, names = [], set()
    for gen in range(1, 5):
        for _ in range(30):
            while True:
                name = "".join(rng.choice(syll) for _ in range(rng.randint(2, 3))).capitalize()
                if name not in names:
                    names.add(name)
                    break
            kind = rng.choice(types)
            a, d, s = bias[kind]
            hp = rng.randint(35, 110)
            atk = max(10, rng.randint(30, 120) + a)
            dfn = max(10, rng.randint(30, 120) + d)
            spd = max(10, rng.randint(30, 120) + s)
            rows.append((name, kind, gen, hp, atk, dfn, spd))
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["name", "type", "generation", "hp", "attack", "defense", "speed"])
    w.writerows(rows)
    return buf.getvalue()


FILES = {
    "4c_access_log/access.log": access_log,
    "4d_auth_log/auth.log": auth_log,
    "4e_passwords/breach.csv": passwords,
    "4f_benford/expenses.csv": expenses,
    "4g_pandas/critters.csv": critters,
}


def main():
    targets = [HERE] + ([Path(sys.argv[1]).resolve()] if len(sys.argv) > 1 else [])
    for rel, make in FILES.items():
        data = make()
        for root in targets:
            out = root / C4 / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(data, encoding="utf-8", newline="\n")
        print(f"wrote {rel} ({data.count(chr(10))} lines)")


if __name__ == "__main__":
    main()
