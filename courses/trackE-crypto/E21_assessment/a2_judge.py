"""E21, part 2, version A: which mistake did they make?

A colleague found encrypted messages, and wants to know which ones are weak. Write judge.
Run the file to try it:  py a2_judge.py
It should print   ecb   one byte   no idea   (each on its own line)
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))   # toolbox.py is in the folder above this one

from toolbox import break_one_byte, score


def judge(data: bytes) -> str:
    """data is an encrypted message (bytes, not empty). Give back one of these three texts:

        "ecb"        when two blocks of 16 bytes are equal (count from the start: bytes 0 to 15, 16 to 31 ...)
        "one byte"   when it isn't "ecb", and a key of one byte makes it readable: the score (E14) of the best text is
                     more than half of its length
        "no idea"    otherwise
    """
    pieces = []
    for start in range(0, len(data), 16):
        pieces.append(data[start:start + 16])
    if len(pieces) > len(set(pieces)):
        return "ecb"
    key, text = break_one_byte(data)
    if score(text) > len(text) / 2:
        return "one byte"
    return "no idea"


MESSAGES = [
    "cd22b10bf458f6a77cab9118252ade11cd22b10bf458f6a77cab9118252ade1196af449a27de83773f56939b08494bdc",
    "2f333e7b3c3a293f3e357b3f3434297b32287b342b3e357b3a3c3a3235777b2b373e3a283e7b383734283e7b322f",
    "2b902f8911e81818f8c99d5d5d9831957504d90e945de2e8f54ee781cc75f636d85099095aa300165a67036f9b540d6b",
]

if __name__ == "__main__":
    for message in MESSAGES:
        print(judge(bytes.fromhex(message)))
