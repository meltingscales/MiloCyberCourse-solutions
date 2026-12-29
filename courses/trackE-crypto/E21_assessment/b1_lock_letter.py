"""E21, part 1, version B: lock and seal a letter.

The other office wants to get its letters like this:
    1. The text is encoded as UTF-8, padded (E17), and encrypted with AES in CBC mode. The start value is put in front.
    2. A seal (HMAC-SHA-256, 32 bytes) of all that is put behind it (E19).
    3. Everything together is written in Base64 (E12).

Write lock_letter. Run the file to try it:  py b1_lock_letter.py
It should print the same line twice.
"""
import base64
import hashlib
import hmac
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))   # toolbox.py is in the folder above this one

from toolbox import cbc_encrypt


def lock_letter(text: str, key: bytes, seal_key: bytes, start: bytes) -> str:
    """text is a string, and start is the start value (16 bytes). Give back the letter: a string in Base64.

    cbc_encrypt(data, key, start) also does the padding, but it doesn't put the start value in front.
    """
    message = start + cbc_encrypt(text.encode("utf-8"), key, start)
    seal = hmac.new(seal_key, message, hashlib.sha256).digest()
    return base64.b64encode(message + seal).decode("ascii")


KEY = b"the bus is empty"
SEAL_KEY = b"and the shop is closed"
START = bytes(range(16))     # only for this test. A real start value is random
RIGHT = "AAECAwQFBgcICQoLDA0OD0I66Hb7HbXjhca8YL9Pg3h/xTQjnqPYgurPaf82N6s1AKWyCUkW1TWkS/eozfqRMgN87m26wk08Qo0tgW0MsgQ="

if __name__ == "__main__":
    print(lock_letter("The bus leaves at 7:40.", KEY, SEAL_KEY, START))
    print(RIGHT)
