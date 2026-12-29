"""Demo for E17: padding, and encrypting with CBC, step by step."""
import secrets
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))   # toolbox.py and aes_block.py are in the folder above this one

from aes_block import encrypt_block
from toolbox import xor

key = b"0123456789abcdef"
text = b"The guard starts at eight."
missing = 16 - len(text) % 16
padded = text + bytes([missing]) * missing
print(len(text), "bytes, so we add", missing)
print(padded[-16:])


def cbc_encrypt(data: bytes, start: bytes) -> bytes:
    before = start
    result = b""
    for place in range(0, len(data), 16):
        block = data[place:place + 16]
        before = encrypt_block(xor(block, before), key)     # mix, encrypt, and remember it for the next one
        result += before
    return result


same = b"the same 16 byte" * 3
result = cbc_encrypt(same, b"................")
for place in range(0, 48, 16):
    print("block:", result[place:place + 16].hex())

# In real use, the start value is random. So the same text gives something else each time:
for _ in range(2):
    start = secrets.token_bytes(16)
    print("start", start.hex()[:8], "...  first block", cbc_encrypt(same, start).hex()[:8], "...")
