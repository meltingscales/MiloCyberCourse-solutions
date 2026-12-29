"""A door that reads encrypted cards. This is the program that you attack, and then repair.

A card is the start value (16 bytes) and then AES-CBC blocks. Its text is   level=guest;name=Milo;
The key is new every time the program starts, and only the door has it.
"""
import secrets
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))   # toolbox.py and aes_block.py are in the folder above this one

from toolbox import cbc_decrypt, cbc_encrypt

_KEY = secrets.token_bytes(16)
SEAL_KEY = b"for the exercise only: a seal key"


def make_card(name: str) -> bytes:
    """A card for a guest."""
    text = f"level=guest;name={name};"
    start = secrets.token_bytes(16)
    return start + cbc_encrypt(text.encode("utf-8"), _KEY, start)


def level_on(card: bytes) -> str:
    """What the door sees: the word between   level=   and the first   ;   of the card."""
    text = cbc_decrypt(card[16:], _KEY, card[:16])
    first = text.split(b";")[0]
    return first.replace(b"level=", b"").decode("utf-8", errors="replace")
