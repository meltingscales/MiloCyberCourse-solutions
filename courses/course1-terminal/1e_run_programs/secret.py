"""1e: a small program for practising running programs from the terminal. You don't need to understand the code yet.

It reads clue.txt from the CURRENT folder (the terminal's folder), so it only works when you run it from the folder that has clue.txt.
"""
import sys
from pathlib import Path

clue = Path("clue.txt")
if not clue.exists():
    sys.exit("I can't find clue.txt in the current folder. Which folder is the terminal in? (Try: pwd)")
word = clue.read_text(encoding="utf-8").strip()
if "--shout" in sys.argv[1:]:
    word = word.upper() + "!"
print(f"The secret word is: {word}")
