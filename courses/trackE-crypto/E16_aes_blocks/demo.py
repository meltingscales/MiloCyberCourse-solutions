"""Demo for E16: AES on one block, and what stays visible when every block is encrypted by itself."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))   # toolbox.py and aes_block.py are in the folder above this one

from aes_block import decrypt_block, encrypt_block

key = b"a key of 16 byte"
print("key:", len(key), "bytes")

one = encrypt_block(b"gate 4 is open..", key)
two = encrypt_block(b"gate 5 is open..", key)
print(one.hex())
print(two.hex())
print("back:", decrypt_block(one, key))

# A picture, one block for each character: 16 times the same letter
picture = [
    "................",
    ".......##.......",
    ".....######.....",
    "...##########...",
    "..############..",
    "..#...####...#..",
    ".......##.......",
    ".......##.......",
    ".......##..#....",
    "........###.....",
    "................",
]
names = {}                     # which letter do we draw for which encrypted block?
for row in picture:
    drawn = ""
    for character in row:
        block = encrypt_block(character.encode("utf-8") * 16, key)
        if block not in names:
            names[block] = "xo+*"[len(names)]
        drawn += names[block]
    print(drawn)
print("different blocks:", len(names))
