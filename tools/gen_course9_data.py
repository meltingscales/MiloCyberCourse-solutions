"""Generate course9-dataAutomation's datasets (deterministic) into both repos.

    python tools/gen_course9_data.py ../MiloCyberCourse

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
C9 = "courses/course9-dataAutomation"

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


def sales_xlsx(seed=9):
    """9i: one sheet per quarter. Bytes, so the file is fixed apart from zip timestamps."""
    from openpyxl import Workbook
    rng = random.Random(seed)
    reps = {"Avery Chen": "North", "Jordan Patel": "South", "Sam Okafor": "East", "Riley Novak": "West",
            "Casey Moreau": "North", "Quinn Larsen": "East", "Morgan Silva": "South"}
    products = {"Widget": 19.99, "Gadget": 49.5, "Gizmo": 125.0, "Doohickey": 7.25}
    wb = Workbook()
    wb.remove(wb.active)
    for q in ("Q1", "Q2", "Q3", "Q4"):
        ws = wb.create_sheet(q)
        ws.append(["rep", "region", "product", "units", "unit_price"])
        for _ in range(rng.randint(28, 40)):
            rep = rng.choice(sorted(reps))
            if q == "Q3" and rep == "Riley Novak":
                continue  # Riley was on leave in Q3: missing values become 0 in the report
            product = rng.choice(sorted(products))
            ws.append([rep, reps[rep], product, rng.randint(1, 40), products[product]])
    wb.properties.created = wb.properties.modified = datetime(2026, 12, 1)
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()


def signups_messy(seed=10):
    """9j: the same kind of person written five different ways."""
    rng = random.Random(seed)
    first = ["alex", "sam", "jordan", "taylor", "casey", "riley", "morgan", "jamie", "drew", "quinn", "avery",
             "parker", "reese", "skyler", "rowan", "emery", "finley", "harper", "kai", "logan", "nova", "mary ann"]
    last = ["chen", "patel", "okafor", "novak", "moreau", "larsen", "silva", "kowalski", "o'neil", "van dyke"]
    countries = {"US": ["USA", "U.S.", "us", "United States", "united states of america", "U.S.A."],
                 "CA": ["Canada", "CA", "canada "], "GB": ["UK", "U.K.", "United Kingdom", "great britain", "GB"],
                 "DE": ["Germany", "DE", "deutschland"], "": ["", "N/A", "?"]}
    rows = []
    for i in range(160):
        f, l = rng.choice(first), rng.choice(last)
        name = f"{f} {l}"
        name = rng.choice([name, name.upper(), name.title(), f"  {name}  ", f"{f}   {l}"])
        email = f"{f.replace(' ', '')}.{l.replace(chr(39), '').replace(' ', '')}{rng.randint(1, 99)}@example.com"
        email = rng.choice([email, email.upper(), f" {email}", email.capitalize()])
        d = datetime(2026, 1, 1) + timedelta(days=rng.randint(0, 330))
        date = rng.choice([d.strftime("%Y-%m-%d"), d.strftime("%m/%d/%Y"), d.strftime("%d %b %Y"),
                           d.strftime("%B %d, %Y"), d.strftime("%Y/%m/%d")])
        if rng.random() < 0.04:
            date = rng.choice(["", "yesterday", "13/45/2026"])
        age = rng.randint(13, 80)
        age = rng.choice([str(age), str(age), f"{age}.0", f" {age} "])
        if rng.random() < 0.08:
            age = rng.choice(["", "N/A", "unknown", "-5", "200"])
        country = rng.choice(countries[rng.choices(list(countries), weights=[50, 15, 15, 10, 5])[0]])
        if rng.random() < 0.03:
            email = rng.choice(["", "   ", "not-an-email"])
        rows.append([name, email, date, age, country])
        if rng.random() < 0.12 and email.strip():
            dup = list(rows[-1])
            dup[1] = dup[1].strip().lower() if rng.random() < 0.5 else dup[1].upper()
            rows.append(dup)  # signed up twice
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["name", "email", "signup_date", "age", "country"])
    w.writerows(rows)
    return buf.getvalue()


def streaming_json(seed=11):
    """9k: the shape of Spotify's "Extended streaming history" export, with made-up artists."""
    import json
    rng = random.Random(seed)
    artists = {"The Null Pointers": ["Segfault Serenade", "Dangling Heart", "Malloc Me Maybe"],
               "Kernel Panic": ["Blue Screen Blues", "Reboot", "Stack Trace"],
               "DJ Bitshift": ["Left Shift", "XOR Love", "Overflow"],
               "Lo-Fi Lattice": ["Study Beats 1", "Study Beats 2", "Rainy Terminal"],
               "Mx. Firewall": ["Port 443", "Deny All", "Packet Heart"],
               "Recursion": ["Recursion", "Base Case"]}
    weights = [30, 20, 15, 25, 8, 2]
    plays = []
    t = datetime(2026, 9, 1, 7, 0, 0)
    for _ in range(900):
        t += timedelta(minutes=rng.choice([3, 3, 4, 4, 5, 30, 120, 600]))
        if t.hour < 7:
            t = t.replace(hour=7)
        artist = rng.choices(list(artists), weights=weights)[0]
        track = rng.choice(artists[artist])
        full = rng.randint(150_000, 260_000)
        ms = full if rng.random() < 0.75 else rng.randint(1_000, 29_000)
        plays.append({"ts": t.strftime("%Y-%m-%dT%H:%M:%SZ"), "platform": "android", "ms_played": ms,
                      "conn_country": "US", "master_metadata_track_name": track,
                      "master_metadata_album_artist_name": artist, "spotify_track_uri": f"spotify:track:{rng.getrandbits(64):016x}",
                      "reason_end": "trackdone" if ms == full else "fwdbtn", "shuffle": rng.random() < 0.4, "skipped": ms != full})
    for _ in range(6):  # podcasts have no track/artist: skip them
        plays.insert(rng.randrange(len(plays)), {"ts": plays[0]["ts"], "platform": "android", "ms_played": 1_800_000,
                     "master_metadata_track_name": None, "master_metadata_album_artist_name": None,
                     "episode_name": "Darknet Diaries-style episode", "skipped": False})
    return json.dumps(plays, indent=1) + "\n"


def emails(seed=12):
    """9l: email metadata with labels. Malicious domains use the reserved .example / .test TLDs."""
    rng = random.Random(seed)
    brands = {"paypal": "paypal.com", "microsoft": "microsoft.com", "netflix": "netflix.com", "amazon": "amazon.com"}
    friends = ["Grandma", "Coach Rivera", "Ms. Alvarez", "Jordan", "Sam", "The Book Club"]
    rows = []
    for i in range(240):
        phish = rng.random() < 0.4
        brand = rng.choice(sorted(brands))
        B = brand.capitalize()
        if phish:
            kind = rng.choice(["brand", "brand", "ip", "plain", "reply"])
            from_name = B if kind != "plain" else rng.choice(friends)
            fake = rng.choice([f"{brand}-security.example", f"secure-{brand}-login.test", f"{brand}.account-verify.example",
                               "mail-notice.test"])
            from_addr = f"no-reply@{fake}" if kind != "plain" else f"{from_name.split()[-1].lower()}{rng.randint(1, 99)}@freemail.example"
            reply_to = f"support@{rng.choice(['helpdesk-team.test', fake])}" if kind in ("reply", "brand") and rng.random() < 0.6 else ""
            subject = rng.choice([f"URGENT: your {B} account is suspended", f"Action required: verify your {B} account",
                                  "Unusual sign-in activity", "Your invoice is attached", "Re: quick favor",
                                  f"Final notice from {B}", "You have won a gift card!"])
            body = rng.choice(["Your account will be closed within 24 hours. Verify your password immediately.",
                               "We detected unusual activity. Login now to confirm your identity.",
                               "Please review the attached invoice and confirm payment today.",
                               "Are you free? I need you to buy gift cards for me, it's urgent.",
                               "Click below to claim your reward before it expires."])
            if kind == "ip":
                links = f"http://{rng.randint(11, 220)}.{rng.randint(0, 255)}.{rng.randint(0, 255)}.{rng.randint(1, 254)}/{brand}/login"
            elif kind == "plain":
                links = rng.choice(["", f"https://docs-share.example/{rng.getrandbits(32):x}"])
            else:
                links = f"{rng.choice(['http', 'https'])}://{fake}/verify?id={rng.getrandbits(24):x}"
            if rng.random() < 0.15:  # some phish are quiet and well made: no rule catches them
                subject, body, reply_to = "Document shared with you", "A document has been shared with you.", ""
        else:
            kind = rng.choice(["brand", "friend", "friend", "newsletter"])
            if kind == "brand":
                from_name, from_addr = B, f"no-reply@{brands[brand]}"
                subject = rng.choice([f"Your {B} receipt", "Your monthly statement is ready", "New sign-in to your account",
                                      "Your order has shipped"])
                body = rng.choice(["Thanks for your purchase.", "If this was you, no action is needed.",
                                   "Your statement is available in the app."])
                links = f"https://www.{brands[brand]}/account"
            elif kind == "newsletter":
                from_name, from_addr = "Robotics Club", "news@robotics-club.example.org"
                subject = rng.choice(["Meeting moved to Thursday", "URGENT: bring your laptop tomorrow", "Competition results!"])
                body = "See you there. Reply if you can't make it."
                links = "https://robotics-club.example.org/calendar"
            else:
                from_name = rng.choice(friends)
                from_addr = f"{from_name.split()[-1].lower().strip('.')}{rng.randint(1, 99)}@freemail.example"
                subject = rng.choice(["Dinner Sunday?", "Photos from the trip", "homework question", "Re: practice",
                                      "Password for the wifi"])
                body = rng.choice(["Let me know!", "Here they are.", "Can you call me later? Not urgent.",
                                   "The wifi password is on the fridge."])
                links = rng.choice(["", "", "https://photos.example.com/album/42"])
            reply_to = ""
        rows.append([i + 1, from_name, from_addr, reply_to, subject, body, links, "phish" if phish else "ham"])
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["id", "from_name", "from_address", "reply_to", "subject", "body", "links", "label"])
    w.writerows(rows)
    return buf.getvalue()


FILES = {
    "9c_access_log/access.log": access_log,
    "9d_auth_log/auth.log": auth_log,
    "9e_passwords/breach.csv": passwords,
    "9f_benford/expenses.csv": expenses,
    "9g_pandas/critters.csv": critters,
    "9i_excel/sales.xlsx": sales_xlsx,
    "9j_cleanup/signups_messy.csv": signups_messy,
    "9k_my_data/sample_streaming_history.json": streaming_json,
    "9l_phishing/emails.csv": emails,
}


def main():
    targets = [HERE] + ([Path(sys.argv[1]).resolve()] if len(sys.argv) > 1 else [])
    for rel, make in FILES.items():
        data = make()
        for root in targets:
            out = root / C9 / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            if isinstance(data, bytes):
                out.write_bytes(data)
            else:
                out.write_text(data, encoding="utf-8", newline="\n")
        print(f"wrote {rel} ({len(data):,} bytes)")


if __name__ == "__main__":
    main()
