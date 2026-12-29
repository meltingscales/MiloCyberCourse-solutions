"""E21, part 2, version B: every message starts with the same words.

Somebody XORs messages with a short key that repeats (E13). You don't know the key, or how long it is. But you know how the
messages start, and that part is longer than the key. Write read_with_start.
Run the file to try it:  py b2_known_start.py
It should print   b'mint'   and   b'Status report: all doors are closed.'
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))   # toolbox.py is in the folder above this one

from toolbox import xor


def read_with_start(data: bytes, known_start: bytes) -> tuple[bytes, bytes]:
    """Give back two values: the shortest key that fits, and the text (both bytes).

    Try the lengths 1, 2, 3 ... up to the length of known_start. For each length, calculate what the key would be.
    It fits when the text that you get with it begins with known_start.
    (xor(data, key) repeats the key by itself. data has at least as many bytes as known_start.)
    """
    for length in range(1, len(known_start) + 1):
        key = xor(data[:length], known_start[:length])
        text = xor(data, key)
        if text[:len(known_start)] == known_start:
            return key, text
    raise ValueError("data is shorter than known_start")     # otherwise the last length always fits


MESSAGE = "3e1d0f00181a4e060819010619534e1501054e1002061c074d081c114d0a021b1e0c0a5a"

if __name__ == "__main__":
    key, text = read_with_start(bytes.fromhex(MESSAGE), b"Status report: ")
    print(key)
    print(text)
