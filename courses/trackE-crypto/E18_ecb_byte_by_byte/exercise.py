"""E18: read a secret that's encrypted with AES, without the key.

make_badge comes from badge.py. It puts your name in front of a secret code, encrypts both together with ECB, and gives you the result.
You choose the name, and you see the result. That's enough.

Three functions. Run the file to try them:  py exercise.py
"""
from collections.abc import Callable

from badge import make_badge


def filler(known: bytes) -> bytes:
    """known are the bytes of the secret that you've already found. Give back as many letters A (as bytes) as you need, so that
    filler + known + one more byte exactly fill up blocks of 16.

        filler(b"")                 ->  15 letters A
        filler(b"abc")              ->  12 letters A
        filler(b"a" * 15)           ->  b""
        filler(b"a" * 16)           ->  15 letters A
    """
    return b"A" * (15 - len(known) % 16)


def next_byte(make_badge: Callable[[bytes], bytes], known: bytes) -> bytes:
    """Find the byte of the secret that comes after known. Give it back as bytes with one byte, like b"x".

    Only try the readable ones: the numbers from 32 to 126. If none of them fits, give back b"".
    """
    name = filler(known)
    size = len(name) + len(known) + 1
    target = make_badge(name)[:size]
    for number in range(32, 127):
        guess = bytes([number])
        if make_badge(name + known + guess)[:size] == target:
            return guess
    return b""


def find_secret(make_badge: Callable[[bytes], bytes]) -> bytes:
    """Find the whole secret, one byte after the other, until next_byte finds nothing more."""
    known = b""
    while True:
        found = next_byte(make_badge, known)
        if found == b"":
            return known
        known += found


def main() -> None:
    print(filler(b"abc"))
    print("the first byte:", next_byte(make_badge, b""))
    print("the secret:", find_secret(make_badge))


if __name__ == "__main__":
    main()
