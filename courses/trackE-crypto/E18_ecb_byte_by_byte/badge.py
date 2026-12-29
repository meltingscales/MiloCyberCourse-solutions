"""A badge printer: it encrypts your name together with a secret code. This is the program that you attack.

The key is new every time the program starts, and nobody ever sees it. So reading this file doesn't help you with the key.
(The code is written in Base64, so that you don't read it by accident. Decoding it here would spoil the fun.)
"""
import base64
import secrets
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))   # toolbox.py and aes_block.py are in the folder above this one

from toolbox import ecb_encrypt, pad

_KEY = secrets.token_bytes(16)
_CODE = base64.b64decode("TElHSFRIT1VTRS00LWNyYXRlcy1vZi10ZWE=")


def make_badge(name: bytes) -> bytes:
    """Give back AES-ECB(name + secret code)."""
    return ecb_encrypt(pad(name + _CODE), _KEY)
