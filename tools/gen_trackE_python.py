"""Generate the files of trackE-crypto's Python part (E12 to E21) into BOTH repos: quizzes, practice files and pictures.

    python tools/gen_trackE_python.py ../MiloCyberCourse            # deterministic: the same files every time
    python tools/gen_trackE_python.py ../MiloCyberCourse --certs    # also new certificates for E20 (needs openssl 3.4 or newer; not deterministic)

The .py files (skeletons, demos, badge.py, door.py, practice_tls.py) are written by hand. The encrypted files are made with the track's own
toolbox.py, and the answers that depend on them are calculated here. In an accepted answer, | separates alternatives.
gen_trackE.py makes the files of the by-hand part (E1 to E11).
"""
import base64
import random
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parents[1]
COURSE = Path(sys.argv[1]).resolve()
T = "courses/trackE-crypto"
sys.path[:0] = [str(HERE / "tools"), str(COURSE / T)]
from aes_block import encrypt_block  # noqa: E402
from gen_course01 import answers_file, write  # noqa: E402
from toolbox import blocks, break_one_byte, cbc_encrypt, ecb_encrypt, pad, xor  # noqa: E402

RNG = random.Random(2026)


# ---------------------------------------------------------------- practice files
def b64_lines(data: bytes, width: int = 76) -> str:
    text = base64.b64encode(data).decode("ascii")
    return "\n".join(text[i:i + width] for i in range(0, len(text), width)) + "\n"


def hex_lines(data: bytes, width: int = 32) -> str:
    return "\n".join(data[i:i + width].hex() for i in range(0, len(data), width)) + "\n"


NOTE = "The backups run at 02:30. The disks are in cabinet 7, behind the café."
LETTER_KEY = b"kettle"
LETTER = b"""Dear colleague,

the spare key of the server room moved again. It now hangs in the kitchen, behind the blue calendar.
Please put it back after use, and write your name on the list next to it.

Greetings from the facility team
"""
LINE = b"meet the courier at gate 9 at a quarter to five"
LINE_KEY, LINE_NUMBER, LINES = 0xA7, 23, 40
SECRET_KEY = b"orchard9"
SECRET = b"""Notes about the move to the new office.

The movers come on the last friday of the month, early in the morning. Everything that stays has a green sticker, and everything
that goes has a yellow one. Nobody carries the servers except the two people from our own team: they take them in the small van,
and they never leave the van alone, not even for a coffee.

The code of the new alarm is 7714 until the end of the first week. After that, everybody gets a code of their own. Please don't
write it on the door, and don't send it by mail. If you forget it, ask at the desk on the ground floor.

The internet connection should work from monday on. If it doesn't, we stay at home for one more day, and nobody has to feel sad
about that.
"""
ECB_KEY = b"tulips in spring"
ECB_LETTER = b"The parcel is in locker 31. Its door sticks, so pull it hard :-)"
ECB_NUMBER, MESSAGES = 14, 20
CBC_KEY = b"night shift 2026"
REPORT = b"""Night report
22:10 all windows closed
01:45 alarm in the archive, it was the cat again
05:30 first cleaner, badge 118
"""
CODE = b"LIGHTHOUSE-4-crates-of-tea"      # what badge.py hides (E18); 26 letters, so it needs two blocks


def data_files() -> dict[str, str]:
    lines = [RNG.randbytes(len(LINE)).hex() for _ in range(LINES)]
    lines[LINE_NUMBER - 1] = xor(LINE, bytes([LINE_KEY])).hex()
    assert len(ECB_LETTER) % 16 == 0
    table = b"door closed ok  " * 2 + b"window 3 is open" + b"door closed ok  " * 3 + b"end of the list."
    messages = [RNG.randbytes(len(table)).hex() for _ in range(MESSAGES)]
    messages[ECB_NUMBER - 1] = ecb_encrypt(table, RNG.randbytes(16)).hex()
    start = RNG.randbytes(16)
    return {
        "E12_bytes/note.txt": b64_lines(NOTE.encode("utf-8")),
        "E13_xor_in_python/letter.hex": hex_lines(xor(LETTER, LETTER_KEY)),
        "E14_break_one_byte/lines.txt": "\n".join(lines) + "\n",
        "E15_break_repeating_key/secret.txt": b64_lines(xor(SECRET, SECRET_KEY)),
        "E16_aes_blocks/letter.hex": hex_lines(ecb_encrypt(ECB_LETTER, ECB_KEY)),
        "E16_aes_blocks/messages.txt": "\n".join(messages) + "\n",
        "E17_padding_and_cbc/report.hex": hex_lines(start + cbc_encrypt(REPORT, CBC_KEY, start)),
    }


# ---------------------------------------------------------------- certificates for E20
NOTICE = """This file belongs to lesson E20 of MiloCyberCourse. It is public ON PURPOSE.
{what}
Never use it for anything real, and never add practice-ca.pem to the certificates that your computer trusts.

"""


def make_certs() -> dict[str, str]:
    """Certificates that keep working (until 2126), and one that is always expired. The authority's own key is thrown away afterwards."""
    with tempfile.TemporaryDirectory() as folder:
        tmp = Path(folder)

        def openssl(*args: str) -> None:
            subprocess.run(["openssl", *args], cwd=tmp, check=True, capture_output=True)

        def new_key(name: str) -> None:
            openssl("genpkey", "-algorithm", "EC", "-pkeyopt", "ec_paramgen_curve:P-256", "-out", f"{name}.key")

        def certificate(name: str, subject: str, extensions: str, key: str, signer: str | None, begins="20250101000000Z", ends="21260101000000Z") -> str:
            (tmp / "ext").write_text(extensions, encoding="utf-8")
            openssl("req", "-new", "-key", f"{key}.key", "-subj", subject, "-out", "req")
            sign = ["-CA", f"{signer}.pem", "-CAkey", f"{signer}.key"] if signer else ["-signkey", f"{key}.key"]
            openssl("x509", "-req", "-in", "req", *sign, "-extfile", "ext", "-not_before", begins, "-not_after", ends, "-sha256", "-out", f"{name}.pem")
            return (tmp / f"{name}.pem").read_text(encoding="ascii")

        ca = "basicConstraints=critical,CA:TRUE\nkeyUsage=critical,keyCertSign,cRLSign\nsubjectKeyIdentifier=hash\n"

        def site(name: str, own: bool = False) -> str:
            identifier = "" if own else "authorityKeyIdentifier=keyid\n"
            return (f"basicConstraints=critical,CA:FALSE\nkeyUsage=critical,digitalSignature\nextendedKeyUsage=serverAuth\n"
                    f"subjectKeyIdentifier=hash\n{identifier}subjectAltName=DNS:{name}\n")

        for key in ("site", "authority", "unknown"):
            new_key(key)
        files = {
            "practice-ca.pem": ("The certificate of the practice authority that the exercise trusts.",
                                certificate("authority", "/O=MiloCyberCourse practice/CN=Practice Authority", ca, "authority", None))}
        certificate("unknown", "/O=MiloCyberCourse practice/CN=Some Other Authority", ca, "unknown", None)
        files |= {
            "shop.pem": ("The certificate of shop.example, signed by the practice authority.",
                         certificate("shop", "/CN=shop.example", site("shop.example"), "site", "authority")),
            "old.pem": ("The certificate of old.example. It expired in 2021, and that's the exercise.",
                        certificate("old", "/CN=old.example", site("old.example"), "site", "authority", "20200101000000Z", "20210101000000Z")),
            "self-signed.pem": ("The certificate of printer.example. Nobody vouches for it but itself.",
                                certificate("self", "/CN=printer.example", site("printer.example", own=True), "site", None)),
            "stranger.pem": ("The certificate of stranger.example, signed by an authority that nobody knows.",
                             certificate("stranger", "/CN=stranger.example", site("stranger.example"), "site", "unknown")),
            "practice-key.pem": ("The private key of the practice websites. A real private key is NEVER published.",
                                 (tmp / "site.key").read_text(encoding="ascii")),
        }
        return {name: NOTICE.format(what=what) + text for name, (what, text) in files.items()}


# ---------------------------------------------------------------- pictures
INK, BLUE, PALE, ORANGE, LIGHT, GREY = "#16232f", "#33506b", "#eef4fa", "#b3400e", "#fde8dc", "#5b6b7a"
SANS, MONO = "Segoe UI, Arial, sans-serif", "Consolas, Menlo, monospace"


class Svg:
    def __init__(self, width: int, height: int, title: str):
        self.size, self.parts, self.title = (width, height), [], title

    def text(self, x, y, text, size=15, anchor="start", bold=False, color=INK, mono=False):
        text = str(text).replace("&", "&amp;").replace("<", "&lt;")
        self.parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-size="{size}"'
                          f'{" font-weight=" + chr(34) + "bold" + chr(34) if bold else ""}{f" font-family={chr(34)}{MONO}{chr(34)}" if mono else ""}>{text}</text>')

    def box(self, x, y, w, h, text="", hot=False, size=16, fill=None, stroke=None, mono=True):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill or (LIGHT if hot else "#ffffff")}" stroke="{stroke or (ORANGE if hot else BLUE)}" stroke-width="1.5"/>')
        if text != "":
            self.text(x + w / 2, y + h / 2 + size * 0.35, text, size, "middle", hot, ORANGE if hot else INK, mono)

    def row(self, x, y, cells, w=30, h=32, gap=2, hot=(), size=15, fill=None):
        for i, cell in enumerate(cells):
            self.box(x + i * (w + gap), y, w, h, cell, i in hot, size, None if i in hot else fill)

    def arrow(self, x1, y1, x2, y2, color=BLUE):
        self.parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2" marker-end="url(#{"hot" if color == ORANGE else "head"})"/>')

    def render(self) -> str:
        w, h = self.size
        heads = "".join(f'<marker id="{name}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{color}"/></marker>'
                        for name, color in (("head", BLUE), ("hot", ORANGE)))
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="{SANS}" role="img" aria-labelledby="t">\n'
                f'  <title id="t">{self.title}</title>\n  <defs>{heads}</defs>\n  <rect width="{w}" height="{h}" rx="8" fill="#ffffff"/>\n  ' + "\n  ".join(self.parts) + "\n</svg>\n")


def pic_base64() -> Svg:
    s = Svg(790, 250, "Three bytes become four Base64 characters")
    word = b"Sun"
    bits = "".join(f"{b:08b}" for b in word)
    signs = base64.b64encode(word).decode("ascii")
    for i, byte in enumerate(word):
        x = 130 + i * 208
        s.box(x, 20, 206, 34, f"{chr(byte)}  =  {byte}", fill=PALE)
    s.text(20, 42, "3 bytes", bold=True)
    s.text(20, 118, "24 bits", bold=True)
    for i, bit in enumerate(bits):
        s.box(130 + i * 26, 96, 24, 32, bit, hot=(i // 6) % 2 == 1, size=15)
    for i in range(3):
        s.arrow(233 + i * 208, 58, 233 + i * 208, 90)
    s.text(20, 204, "4 characters", bold=True)
    for i, sign in enumerate(signs):
        x = 130 + i * 156
        s.arrow(x + 77, 132, x + 77, 172, ORANGE if i % 2 else BLUE)
        s.box(x, 180, 154, 36, f"{int(bits[i * 6:i * 6 + 6], 2)}  =  {sign}", hot=i % 2 == 1)
    s.text(130, 238, "Each group of 6 bits is a number from 0 to 63, and each number has its own character.", 13, color=GREY)
    return s


def pic_repeat() -> Svg:
    text, key = "MEET AT 9", "fox"
    s = Svg(640, 230, "A short key repeats below a longer message")
    rows = [("message", list(text)), ("place i", list(range(len(text)))), ("i % 3", [i % 3 for i in range(len(text))]), ("key", [key[i % 3] for i in range(len(text))])]
    for n, (name, cells) in enumerate(rows):
        y = 20 + n * 44
        s.text(20, y + 22, name, bold=True)
        for i, cell in enumerate(cells):
            s.box(120 + i * 54, y, 50, 34, "" if cell == " " else cell, hot=n >= 2 and i % 3 == 0, fill=PALE if n in (0, 3) and not (n >= 2 and i % 3 == 0) else None)
    s.text(120, 214, "The first letter of the key (orange) works at places 0, 3 and 6.", 14, color=GREY)
    return s


def pic_columns() -> Svg:
    text, key = "THE BOAT IS LATE", "moss"
    s = Svg(720, 330, "The message in rows as long as the key: each column has one key letter")
    s.text(40, 32, "one long row, key below it", bold=True)
    s.row(40, 44, ["" if c == " " else c for c in text], w=36, gap=3, hot=[i for i in range(len(text)) if i % 4 == 0])
    s.row(40, 80, [key[i % 4] for i in range(len(text))], w=36, gap=3, h=26, hot=[i for i in range(len(text)) if i % 4 == 0], size=13)
    s.arrow(118, 114, 118, 142)
    s.text(135, 134, "cut it into rows of 4", 14, color=GREY)
    for r in range(4):
        s.row(40, 150 + r * 35, ["" if c == " " else c for c in text[r * 4:r * 4 + 4]], w=36, gap=3, hot=[0])
    s.row(40, 295, list(key), w=36, gap=3, h=26, hot=[0], size=13)
    s.text(215, 172, "data[0::4]", 16, mono=True, color=ORANGE, bold=True)
    s.text(320, 172, "is the orange column: T, B, a space, L.", 15)
    s.text(215, 204, "All of them used the same key letter: m.", 15)
    s.text(215, 236, "So it's E14 again: a key of one byte.", 15)
    s.text(215, 312, "the key", 14, color=GREY)
    return s


PICTURE = [   # an umbrella
    "........................",
    "...........##...........",
    ".........######.........",
    "......############......",
    "....################....",
    "...##################...",
    "..####################..",
    "..#..####..##..####..#..",
    "...........##...........",
    "...........##...........",
    "...........##...........",
    "...........##...........",
    "...........##...##......",
    "...........##...##......",
    "............#####.......",
    "........................",
]


def pic_umbrella() -> Svg:
    key = b"rain or sunshine"
    flat = b"".join((b"\xff" if c == "." else b"\x20") * 16 for row in PICTURE for c in row)
    start = bytes(range(16))
    before, chained = start, []
    for block in blocks(flat):
        before = encrypt_block(xor(block, before), key)
        chained.append(before)
    alone = blocks(ecb_encrypt(flat, key))
    s = Svg(790, 240, "A picture of an umbrella, encrypted with AES in two ways")
    shades = ["#16232f", "#33506b", "#6f8faa", "#a9c1d4", "#dbe7f0", "#fde8dc", "#f0a77f", "#b3400e"]
    colors = [[("#ffffff" if b[0] == 255 else INK) for b in blocks(flat)], [shades[b[0] % 8] for b in alone], [shades[b[0] % 8] for b in chained]]
    assert len(set(colors[1])) == 2
    for n, (name, cells) in enumerate(zip(("the picture", "ECB: each block by itself", "CBC: chained"), colors)):
        x0 = 20 + n * 260
        s.text(x0 + 115, 28, name, 15, "middle", True)
        for i, color in enumerate(cells):
            s.parts.append(f'<rect x="{x0 + (i % 24) * 9.6:.1f}" y="{42 + (i // 24) * 9.6:.1f}" width="9.7" height="9.7" fill="{color}"/>')
        s.parts.append(f'<rect x="{x0}" y="42" width="230.4" height="153.6" fill="none" stroke="{BLUE}"/>')
        s.text(x0 + 115, 220, f"{len(set([blocks(flat), alone, chained][n]))} different blocks", 14, "middle", color=GREY)
    return s


def pic_padding() -> Svg:
    s = Svg(700, 250, "Padding fills the last block, and says how much was added")

    def show(y, text):
        cells = list(text) + [16 - len(text) % 16] * (16 - len(text) % 16)
        for i, cell in enumerate(cells):
            row, col = divmod(i, 16)
            s.box(30 + col * 40, y + row * 42, 37, 34, "" if cell == " " else cell, hot=i >= len(text), size=15, fill=PALE)

    s.text(30, 28, "12 letters: 4 bytes are missing, so add four bytes with the value 4", 14, bold=True)
    show(40, "GREEN BOTTLE")
    s.text(30, 122, "16 letters: nothing is missing, so add a whole block of 16", 14, bold=True)
    show(134, "TWO GREEN BOTTLE")
    s.text(30, 236, "The last byte always says how many bytes to throw away.", 14, color=GREY)
    return s


def pic_window() -> Svg:
    s = Svg(760, 330, "The secret moves into the first block, one letter at a time")
    secret = "KIWI-77"

    def show(y, title, filler, known, hot):
        text = "A" * filler + known + secret[len(known):] if not hot else None
        cells = list(text or "A" * filler + known + hot + secret)
        s.text(20, y + 14, title, 14, bold=True)
        for i, cell in enumerate(cells[:22]):
            x = 20 + i * 32 + (10 if i >= 16 else 0)
            is_hot = i == 15
            s.box(x, y + 24, 30, 32, cell, hot=is_hot, size=14, fill="#ffffff" if cell == "A" and i < filler else PALE)
        s.parts.append(f'<rect x="16" y="{y + 20}" width="518" height="40" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="6 4"/>')

    show(10, "15 letters A: the first letter of the secret falls into the first block", 15, "", "")
    show(90, "15 letters A, and our guess K: the same first block, so the guess is right", 15, "", "K")
    show(170, "14 letters A: now the second letter is the last one in the block", 14, "", "")
    show(250, "14 letters A, the K that we know, and our guess I: the same again", 14, "K", "I")
    return s


def pic_flip() -> Svg:
    s = Svg(760, 320, "One changed byte in an encrypted block changes the same place in the next block of the text")
    s.text(20, 30, "the encrypted message", bold=True)
    for n, name in enumerate(["start value", "block 1", "block 2", "block 3"]):
        s.box(20 + n * 185, 42, 170, 44, name, fill=PALE, size=15, mono=False)
    s.box(206, 43, 12, 42, "", hot=True)
    s.text(206, 106, "one byte changed", 13, bold=True, color=ORANGE)
    s.arrow(290, 116, 290, 196)
    s.arrow(330, 90, 402, 196, ORANGE)
    s.text(385, 140, "XOR", 14, bold=True, color=ORANGE)
    for y, line in ((146, "decrypt, then XOR"), (164, "with the encrypted"), (182, "block before it")):
        s.text(20, y, line, 14, color=GREY)
    s.text(20, 232, "the text", bold=True)
    for n, text in enumerate(("?2#^%8f~&=x@bz!k", "90 chairs, pleas", "to room 4 today.")):
        x = 205 + n * 185
        s.box(x, 205, 170, 44, hot=n == 0)
        if n == 1:
            s.box(x + 2, 209, 13, 36, hot=True)
        for i, letter in enumerate(text):
            s.text(x + 8.5 + i * 10.2, 232, letter, 14, "middle", color=ORANGE if n == 0 or (n, i) == (1, 0) else INK, mono=True, bold=(n, i) == (1, 0))
        s.text(x + 85, 272, ("garbage", "only one letter is new", "unchanged")[n], 14, "middle", color=GREY)
    s.text(20, 304, "20 chairs became 90 chairs, without the key.", 15, bold=True)
    return s


def pic_seal() -> Svg:
    s = Svg(760, 210, "A sealed message has three parts")
    for x, w, name, below, hot in ((20, 170, "start value", "16 bytes, not secret", False), (194, 330, "encrypted blocks", "only the key opens them", False), (528, 210, "seal (HMAC)", "32 bytes", True)):
        s.box(x, 60, w, 48, name, hot=hot, fill=None if hot else PALE, mono=False)
        s.text(x + w / 2, 132, below, 13, "middle", color=GREY)
    s.text(272, 36, "all of this goes into the seal", 14, "middle", True)
    s.parts.append(f'<path d="M22 54 V46 H522 V54" fill="none" stroke="{BLUE}" stroke-width="2"/>')
    s.text(20, 170, "Change anything on the left, and the seal is wrong.", 15)
    s.text(20, 192, "To make a new seal, you need the seal key.", 15)
    return s


PICTURES = {
    "E12_bytes/base64.svg": pic_base64,
    "E13_xor_in_python/repeat.svg": pic_repeat,
    "E15_break_repeating_key/columns.svg": pic_columns,
    "E16_aes_blocks/umbrella.svg": pic_umbrella,
    "E17_padding_and_cbc/padding.svg": pic_padding,
    "E18_ecb_byte_by_byte/window.svg": pic_window,
    "E19_flipping_bits/flip.svg": pic_flip,
    "E19_flipping_bits/seal.svg": pic_seal,
}

# ---------------------------------------------------------------- quizzes
QUIZ = {
    "E12_bytes": [
        ("q1", "A word has 10 letters, and two of them are é. How many bytes does it have in UTF-8?", "12 | twelve", "The idea, part 1: how many bytes does a letter with an accent need?"),
        ("q2", "data = b\"ABC\"   What does   data[1]   give you?", "66", "The idea, part 1: one place of bytes is a number, and the first place is 0."),
        ("q3", "Which normal number is the byte   1f   in hex?", "31", "The idea, part 2: the first digit counts 16 times."),
        ("q4", "How many characters does Base64 make from 9 bytes?", "12 | twelve", "The idea, part 3: how many characters for every 3 bytes?"),
        ("q5", "A colleague says: \"The password in this file is in Base64, so nobody can read it.\" Is that right? (yes or no)", "no", "The idea, part 3: what do you need to turn it back?"),
        ("q6", "Run your exercise. In which cabinet are the disks? (a number)", "7 | seven | cabinet 7", "Your turn: open_base64 opens note.txt."),
    ],
    "E13_xor_in_python": [
        ("q1", "What does Python give for   200 ^ 200 ?", "0 | zero", "The idea, part 1: in how many bits do they differ?"),
        ("q2", "The key has 5 bytes. Which place of the key belongs to place 12 of the message? (Both start with place 0.)", "2 | two", "The idea, part 3: the remainder."),
        ("q3", "You have a message, and the same message encrypted with XOR. What does   message XOR encrypted   give you?", "the key | key", "The idea, part 4: the third of three things."),
        ("q4", "Every byte of the key is 0. What does the encrypted message look like?\n  a) like random signs   b) exactly like the message   c) only zeros", "b", "The idea, part 1: 0 differs from a bit only when that bit is 1."),
        ("q5", "Run your exercise. Behind what does the spare key hang now?", "the blue calendar | blue calendar | a blue calendar | the calendar | calendar | a calendar", "Your turn: find_key gives you the key of letter.hex, and repeat_key opens it."),
    ],
    "E14_break_one_byte": [
        ("q1", "How many different keys of one byte are there?", "256", "The idea, part 1: the numbers from 0 to 255."),
        ("q2", "With the points from this lesson, what is   score(b\"tea 4\") ?", "4 | four", "The idea, part 2: one point for each common sign. The space is one of them."),
        ("q3", "Why does a byte that nobody can type cost so many points?\n  a) it takes longer to encrypt   b) one of them already shows that the key is wrong   c) it's a rule of Python", "b", "The idea, part 2: how often are they in a real letter?"),
        ("q4", "The encrypted message has only two letters. Why does this attack fail then?\n  a) two letters can't be encrypted   b) the key is longer than one byte   c) many keys give two letters that look fine", "c", "The idea, part 3: what does the program need to judge well?"),
        ("q5", "Run your exercise. Which line of lines.txt is the message? (a number)", "23 | line 23", "Your turn: find_message gives back two values."),
    ],
    "E15_break_repeating_key": [
        ("q1", "The key has 6 letters. Place 2 of the message uses the same key letter as place ... (write the next one)", "8 | eight", "The idea, part 2: how far is it to the next one?"),
        ("q2", "Which letters does   b\"abcdefgh\"[1::3]   take?", "beh | b\"beh\" | b'beh' | b e h | b, e, h", "The idea, part 2: start at place 1, and jump 3 further each time."),
        ("q3", "Moved by 2: 3 percent are equal. By 3: 2 percent. By 4: 3 percent. By 5: 8 percent. By 6: 2 percent. How long is the key?", "5 | five", "The idea, part 1: which one stands out?"),
        ("q4", "The key has 4 letters. Which other number up to 10 gives many equal places, too?", "8 | eight", "The idea, part 1: when does the key fit on itself again?"),
        ("q5", "Which message can this attack NOT open?\n  a) a long one with a short key   b) one with a random key that is as long as the message   c) one with the key \"password\"", "b", "The idea, part 3: how long is a column then?"),
        ("q6", "Run your exercise. What is the code of the new alarm?", "7714", "Your turn: break_repeating_key opens secret.txt."),
    ],
    "E16_aes_blocks": [
        ("q1", "How many bytes does one block of AES have?", "16 | sixteen", "The idea, part 1: the box in the picture."),
        ("q2", "A message has 80 bytes. How many blocks is that?", "5 | five", "The idea, part 2: cut it into pieces."),
        ("q3", "The encrypted blocks are   P Q P P R   . What does count_repeats give?", "2 | two", "The idea, part 3: how many were there before?"),
        ("q4", "ECB shows the pattern. Does a longer key help? (yes or no)", "no", "The idea, part 2: same block, same key, whatever the key is."),
        ("q5", "An encrypted message has no equal blocks. Do you know for sure that it isn't ECB? (yes or no)", "no", "The idea, part 3: what if the text itself has no equal blocks?"),
        ("q6", "Run your exercise. Which message in messages.txt uses ECB? (a number)", "14 | message 14 | fourteen", "Your turn: find_ecb counts from 1."),
    ],
    "E17_padding_and_cbc": [
        ("q1", "A message has 9 bytes. How many bytes of padding does it get?", "7 | seven", "The idea, part 1: up to the next 16."),
        ("q2", "And a message with 48 bytes?", "16 | sixteen", "The idea, part 1: what happens when nothing is missing?"),
        ("q3", "A decrypted message ends with the bytes   9, 4, 4   . Is that correct padding? (yes or no)", "no", "The idea, part 1: what does the last byte promise?"),
        ("q4", "In CBC, what do you XOR the decrypted block 3 with?\n  a) the encrypted block 2   b) the decrypted block 2   c) the key", "a", "The idea, part 2: follow the arrow in the picture."),
        ("q5", "The start value should be\n  a) secret   b) new and random for every message   c) always the same", "b", "The idea, part 3: what happens to two equal messages?"),
        ("q6", "Run your exercise. Which badge did the first cleaner have? (a number)", "118 | badge 118", "Your turn: cbc_decrypt opens report.hex."),
    ],
    "E18_ecb_byte_by_byte": [
        ("q1", "You know the first 20 bytes of the secret. How many letters A do you need for the next one?", "11 | eleven", "The idea, part 3: the filler, the known bytes and one more fill whole blocks."),
        ("q2", "The secret has 10 readable letters, and there are 95 readable signs. How many guesses do you need at most?", "950", "The idea, part 3: is it 95 times itself, or a sum?"),
        ("q3", "What does this attack need?\n  a) a part of the key   b) that you choose some of the text, and see the result   c) a very fast computer", "b", "The idea, part 1: what may you do with the printer?"),
        ("q4", "The printer uses CBC with a random start value. Can you still compare the first blocks? (yes or no)", "no", "The idea, part 4: what happens when you print the same name twice?"),
        ("q5", "Run your exercise. What is the secret code?", CODE.decode("ascii"), "Your turn: find_secret puts one letter behind the other."),
    ],
    "E19_flipping_bits": [
        ("q1", "Somebody changes one byte in the encrypted block 2 (CBC). Which block of the text becomes garbage? (a number)", "2 | block 2 | two", "The idea, part 1: which block goes through AES?"),
        ("q2", "And in which block of the text does only that one letter change? (a number)", "3 | block 3 | three", "The idea, part 1: which block is mixed with block 2?"),
        ("q3", "Why does a change in the start value make no garbage at all?\n  a) the start value isn't decrypted, only mixed in   b) the start value is secret   c) the start value is too short", "a", "The idea, part 2: which step does it skip?"),
        ("q4", "A program puts a normal SHA-256 behind each message, without any key. Does that stop an attacker? (yes or no)", "no", "The idea, part 3: who can calculate a normal hash?"),
        ("q5", "What do you do first with a message that comes in?\n  a) decrypt it   b) take the padding away   c) check the seal", "c", "The idea, part 3: the last sentences."),
        ("q6", "Which mode of AES encrypts and seals in one step?", "gcm | aes-gcm | galois/counter mode", "The idea, part 4: three letters. E10 named it, too."),
    ],
    "E20_tls": [
        ("q1", "What does the website show in the handshake, to prove who it is?", "a certificate | certificate | its certificate | the certificate", "The idea, part 1: step 2 in the picture."),
        ("q2", "How do both sides get the same secret key?\n  a) the website sends it in the certificate   b) they make it together, as in E4   c) the browser reads it from a list", "b", "The idea, part 1: step 1 in the picture."),
        ("q3", "What can somebody on the way still see?\n  a) your password   b) the text of the page   c) the name of the website", "c", "The idea, part 3: the demo looks for it."),
        ("q4", "You visit   mail.example   , and the certificate is for   shop.example   . Which text does your program give back?", "wrong name", "The idea, part 2: one of the four reasons."),
        ("q5", "A colleague switches the check of the certificate off, \"because it's encrypted anyway\". What's the problem?\n  a) none   b) it gets slower   c) you may be talking to anybody", "c", "The idea, part 4: encrypted for whom?"),
        ("q6", "Which part of TLS stops the attack from E19?\n  a) every piece of data has a seal   b) the certificate   c) the longer key", "a", "The idea, part 3: the table."),
    ],
}

ASSESSMENT = {
    "a": [
        ("q1", "data = b\"BAD\"   What does   data[0]   give you?", "66", "E12: one place of bytes is a number. A is 65."),
        ("q2", "Base64 makes how many characters from 30 bytes?", "40 | forty", "E12: 4 characters for every 3 bytes."),
        ("q3", "The key has 4 bytes. Which place of the key belongs to place 10 of the message? (Both start with 0.)", "2 | two", "E13: the remainder."),
        ("q4", "You know the first 6 letters of a message. The key has 5 bytes and repeats. How much of the message can you read?\n  a) nothing   b) 6 letters   c) all of it", "c", "E13: what do you get from message XOR encrypted?"),
        ("q5", "How does the program in E14 know which of 256 texts is the right one?\n  a) it asks you   b) it gives points for common letters   c) it tests the key on a website", "b", "E14: the score."),
        ("q6", "Moved by 5: 2 percent are equal. By 6: 3 percent. By 7: 7 percent. By 8: 2 percent. How long is the key?", "7 | seven", "E15: which one stands out?"),
        ("q7", "You know that the key has 3 letters. How many separate one-byte puzzles do you solve?", "3 | three", "E15: one for each column."),
        ("q8", "What does   b\"0123456789\"[2::4]   take?", "26 | b\"26\" | b'26' | 2 6 | 2, 6", "E15: start at 2, and jump 4 further each time."),
        ("q9", "How many bytes does an AES block have?", "16 | sixteen", "E16: the same as the short key."),
        ("q10", "An encrypted file has 1000 blocks, but only 40 different ones. What does that point to?\n  a) CBC   b) ECB   c) a one-time pad", "b", "E16: what happens to equal blocks?"),
        ("q11", "How many bytes of padding does a message of 30 bytes get?", "2 | two", "E17: up to the next multiple of 16."),
        ("q12", "Is it a problem if somebody sees the start value? (yes or no)", "no", "E17: where do you put it when you send the message?"),
        ("q13", "In E18, you find the secret letter by letter. Why is that so much faster than guessing all of it?\n  a) the guesses are added up, not multiplied   b) AES gets slower   c) the key gets shorter", "a", "E18: count the guesses for 10 letters."),
        ("q14", "In CBC, somebody changes a byte of the start value. What happens to the text?\n  a) everything becomes garbage   b) one letter in the first block changes   c) nothing", "b", "E19: the start value is only mixed in."),
        ("q15", "What do you need to make a correct HMAC?\n  a) only the message   b) the message and the seal key   c) the certificate", "b", "E19: what's the difference between a hash and an HMAC?"),
        ("q16", "The certificate is for the right name and valid today, but its signer is unknown to you. Does Python connect with its normal settings? (yes or no)", "no", "E20: the three questions. One \"no\" is enough."),
        ("q17", "Two people make a secret key together, while everybody listens. What is that called?", "key exchange | a key exchange | diffie-hellman | diffie hellman | diffie–hellman | dh", "E4: the trick with the clock."),
        ("q18", "Which one can be turned back by anybody, without a key?\n  a) encoding   b) hashing   c) encryption", "a", "3f: the table with the three ways."),
    ],
    "b": [
        ("q1", "What does   bytes([72, 105])   give you as text? (H is 72, h is 104)", "Hi | b\"Hi\" | b'Hi'", "E12: each number is one letter. Count on from the ones you know."),
        ("q2", "Which normal number is the byte   20   in hex?", "32", "E12: the first digit counts 16 times."),
        ("q3", "What is   (77 ^ 25) ^ 25   in Python?", "77", "E13: do the same XOR twice."),
        ("q4", "The key has 3 bytes. Which place of the key belongs to place 11 of the message? (Both start with 0.)", "2 | two", "E13: the remainder."),
        ("q5", "A message is encrypted with one byte. How many keys do you try at most?", "256", "E14: 0 to 255."),
        ("q6", "With the points of E14, which text gets the most?\n  a) b\"XQZ WKJ\"   b) b\"the late train\"   c) bytes with the values 1, 2 and 3", "b", "E14: common small letters and spaces."),
        ("q7", "The key has 6 letters. Which slice takes the bytes of its first letter?\n  a) data[0:6]   b) data[6]   c) data[0::6]", "c", "E15: a column."),
        ("q8", "Why do so many places fit when you move the data by the length of the key?\n  a) equal letters then have the same key letter   b) the data gets shorter   c) the key disappears", "a", "E15: what's needed for two equal bytes?"),
        ("q9", "A message has 96 bytes. How many blocks of AES is that?", "6 | six", "E16: pieces of 16."),
        ("q10", "Does ECB with a key of 256 bits hide equal blocks? (yes or no)", "no", "E16: the key isn't the problem."),
        ("q11", "The last byte after decrypting is 6. How many bytes do you throw away?", "6 | six", "E17: that's what the last byte says."),
        ("q12", "You send the same message twice with CBC and the same key. What makes both look different?\n  a) the padding   b) the start value   c) the length", "b", "E17: it's new every time."),
        ("q13", "You know 5 letters of the secret in E18. How many letters A do you put in front?", "10 | ten", "E18: together with one more byte, they fill 16."),
        ("q14", "Data is encrypted with CBC, and has no seal. An attacker can\n  a) read it   b) change it without being noticed   c) find the key", "b", "E19: encrypted isn't the same as unchanged."),
        ("q15", "When do you check the seal?\n  a) before decrypting   b) after decrypting   c) only if the text looks strange", "a", "E19: what do you do first?"),
        ("q16", "A website shows a certificate that it signed itself. What is it called?", "self-signed | self signed | self-signed certificate | a self-signed certificate", "E20: one of the four reasons."),
        ("q17", "How often may you use the key of a one-time pad?", "once | 1 | one | one time | only once | 1 time", "E3: the name says it."),
        ("q18", "Why should you use AES from a known library, and not your own cipher?\n  a) your own is always slower   b) many experts have tried to break AES   c) it's the law", "b", "E9: secret methods aren't stronger."),
    ],
}


def main() -> None:
    assert break_one_byte(xor(LINE, bytes([LINE_KEY]))) == (LINE_KEY, LINE)
    files = data_files() | {rel: draw().render() for rel, draw in PICTURES.items()}
    if "--certs" in sys.argv:
        files |= {f"E20_tls/certs/{name}": text for name, text in make_certs().items()}
    for root, reference in ((COURSE, False), (HERE, True)):
        for rel, text in files.items():
            write(root, f"{T}/{rel}", text)
        for folder, questions in QUIZ.items():
            write(root, f"{T}/{folder}/quiz.txt", answers_file(folder.split("_")[0], questions, reference))
        for version, questions in ASSESSMENT.items():
            assert all(": " in hint[:6] for *_, hint in questions)
            write(root, f"{T}/E21_assessment/quiz_{version}.txt", answers_file("E21", questions, reference))
    print(f"wrote {len(files)} files, {len(QUIZ)} quizzes and {len(ASSESSMENT)} versions of the assessment into {COURSE} and {HERE}")


if __name__ == "__main__":
    main()
