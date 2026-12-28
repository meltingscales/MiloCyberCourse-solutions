"""1h: opens the safe, if you run it from the right folder and give it the right color. You don't need to understand the code yet."""
import codecs
import sys
from pathlib import Path

box = Path("safe.txt")
if not box.exists():
    sys.exit("I can't find safe.txt in the current folder. Which folder is the terminal in? (Try: pwd)")
if len(sys.argv) != 3 or sys.argv[1] != "--color":
    sys.exit("I need two arguments: --color and the color.")
words = dict(line.split(": ") for line in box.read_text(encoding="utf-8").splitlines())
color = sys.argv[2].lower()
if color not in words:
    sys.exit(f"{color} isn't a color that I know.")
print("The code word is:", codecs.decode(words[color], "rot13"))
