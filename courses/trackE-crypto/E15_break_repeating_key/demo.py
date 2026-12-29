"""Demo for E15: the length of the key shows itself."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))   # toolbox.py and aes_block.py are in the folder above this one

from toolbox import break_one_byte, xor

text = (b"the ferry leaves the harbor at ten past seven, and it never waits. if you are late, take the small road along "
        b"the coast. it is slower, but there is a good bakery halfway, and the view over the water is worth the trip.")
encrypted = xor(text, b"tide!")        # we pretend that we don't know this key

for length in range(2, 10):
    pairs = len(encrypted) - length
    equal = 0
    for i in range(pairs):
        if encrypted[i] == encrypted[i + length]:
            equal += 1
    print(f"moved by {length}: {equal:2} of {pairs} are equal  " + "#" * equal)

column = encrypted[0::5]               # every fifth byte: 0, 5, 10, 15 ...
key, letters = break_one_byte(column)
print("first letter of the key:", chr(key))
print("the first column:", letters)
