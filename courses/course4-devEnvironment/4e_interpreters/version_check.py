# Is this Python new enough for the course? Only run this one. course5 explains if and else.
import sys
print("This is Python", sys.version.split()[0])
if sys.version_info >= (3, 12):
    print("New enough. The code word is", "-".join(["BLUE", "HERON"]))
else:
    print("Too old for this course: it needs 3.12 or newer. See part 2 of the lesson.")
