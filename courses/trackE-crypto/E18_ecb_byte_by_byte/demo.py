"""Demo for E18: the first letter of a secret, with a small printer of its own."""
import secrets
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))   # toolbox.py and aes_block.py are in the folder above this one

from toolbox import ecb_encrypt, pad

KEY = secrets.token_bytes(16)


def printer(name: bytes) -> bytes:
    return ecb_encrypt(pad(name + b"KIWI-77"), KEY)       # we pretend that we can't see KIWI-77


def show(name: bytes) -> None:
    print(f"{name.decode('utf-8'):18} first block: {printer(name)[:16].hex()[:12]}...")


show(b"A" * 14)
show(b"A" * 15)                    # one place is free: the first letter of the secret falls into it
target = printer(b"A" * 15)[:16]
print("Now we fill the free place ourselves:")
for letter in "HIJKL":
    name = b"A" * 15 + letter.encode("utf-8")
    show(name)
    if printer(name)[:16] == target:
        print("the same block! So the secret starts with", letter)
        break
