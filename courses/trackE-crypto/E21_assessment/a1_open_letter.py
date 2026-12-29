"""E21, part 1, version A: open a sealed letter.

The other office sends its letters like this:
    1. The text is encoded as UTF-8, padded (E17), and encrypted with AES in CBC mode. The start value is put in front.
    2. A seal (HMAC-SHA-256, 32 bytes) of all that is put behind it (E19).
    3. Everything together is written in Base64 (E12).

Write open_letter, which goes the way back. Run the file to try it:  py a1_open_letter.py
It should print   The van leaves at 6:15.   and then   None
"""
import base64
import hashlib
import hmac
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))   # toolbox.py is in the folder above this one

from toolbox import cbc_decrypt


def open_letter(letter: str, key: bytes, seal_key: bytes) -> str | None:
    """letter is a string in Base64. Give back the text (a string). If the seal is wrong, give back None.

    Check the seal BEFORE you decrypt. cbc_decrypt(data, key, start) also takes the padding away.
    """
    data = base64.b64decode(letter)
    message = data[:-32]
    right = hmac.new(seal_key, message, hashlib.sha256).digest()
    if not hmac.compare_digest(data[-32:], right):
        return None
    return cbc_decrypt(message[16:], key, message[:16]).decode("utf-8")


KEY = b"the van is white"
SEAL_KEY = b"and the door is green"
LETTER = "OLTmUuRNp/I3DZ4mDicTZRkAoRBNdi5gD75bF2kwRIxJiS9Ao8H5MgK594xNkde2m5akPANQkEHlYKQDiytPGV/t/zo1Gw9q6C96hjdfTsI="

if __name__ == "__main__":
    print(open_letter(LETTER, KEY, SEAL_KEY))
    print(open_letter("AAAA" + LETTER[4:], KEY, SEAL_KEY))
