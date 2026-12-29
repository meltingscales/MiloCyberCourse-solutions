"""The tools that you make in E13 to E17, finished, so that the later lessons can use them.

Make your own first! Then look here, and compare. Each function says which lesson it comes from.
A program in a lesson folder gets them like this:

    import sys
    from pathlib import Path
    sys.path.append(str(Path(__file__).resolve().parents[1]))   # the folder above this one

    from toolbox import xor, break_one_byte

For learning, never for real secrets.
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent))

from aes_block import decrypt_block, encrypt_block  # noqa: E402

COMMON = b" etaoinshrdlu"


def xor(data: bytes, key: bytes) -> bytes:
    """E13: XOR each byte of data with a byte of the key. A key that's too short starts again."""
    result = []
    for i in range(len(data)):
        result.append(data[i] ^ key[i % len(key)])
    return bytes(result)


def score(data: bytes) -> int:
    """E14: how much does it look like English?"""
    points = 0
    for byte in data:
        if byte in COMMON:
            points += 1
        elif byte != 10 and (byte < 32 or byte > 126):
            points -= 10
    return points


def break_one_byte(data: bytes) -> tuple[int, bytes]:
    """E14: try all 256 keys. Gives back the best key (a number), and the text (bytes)."""
    best_key = 0
    best_score = score(data)
    for key in range(1, 256):
        points = score(xor(data, bytes([key])))
        if points > best_score:
            best_key, best_score = key, points
    return best_key, xor(data, bytes([best_key]))


def blocks(data: bytes) -> list[bytes]:
    """E16: cut data into pieces of 16 bytes."""
    pieces = []
    for start in range(0, len(data), 16):
        pieces.append(data[start:start + 16])
    return pieces


def ecb_encrypt(data: bytes, key: bytes) -> bytes:
    """E16: every block by itself. The length of data must be a multiple of 16."""
    result = b""
    for block in blocks(data):
        result += encrypt_block(block, key)
    return result


def ecb_decrypt(data: bytes, key: bytes) -> bytes:
    """E16: every block by itself, backwards."""
    result = b""
    for block in blocks(data):
        result += decrypt_block(block, key)
    return result


def pad(data: bytes) -> bytes:
    """E17: fill up the last block. Each new byte says how many were added."""
    missing = 16 - len(data) % 16
    return data + bytes([missing]) * missing


def unpad(data: bytes) -> bytes:
    """E17: take the padding away. ValueError if it's wrong."""
    if len(data) == 0 or len(data) % 16 != 0:
        raise ValueError("the length isn't a multiple of 16")
    count = data[-1]
    if count < 1 or count > 16 or data[-count:] != bytes([count]) * count:
        raise ValueError("wrong padding")
    return data[:-count]


def cbc_encrypt(data: bytes, key: bytes, start: bytes) -> bytes:
    """E17: XOR each block with the encrypted block before it, then encrypt it. Uses pad."""
    before = start
    result = b""
    for block in blocks(pad(data)):
        before = encrypt_block(xor(block, before), key)
        result += before
    return result


def cbc_decrypt(data: bytes, key: bytes, start: bytes) -> bytes:
    """E17: the way back. Uses unpad."""
    before = start
    result = b""
    for block in blocks(data):
        result += xor(decrypt_block(block, key), before)
        before = block
    return unpad(result)
