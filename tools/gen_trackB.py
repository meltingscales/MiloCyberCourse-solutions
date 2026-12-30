"""Generate trackB-C's question files: the quick quiz of each lesson, and the assessment (3g) in two versions.

    python tools/gen_trackB.py ../MiloCyberCourse        # writes the learner copies there, and the references here

The .c and .py references are written by hand. In an accepted answer, | separates alternatives.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
COURSE = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(HERE / "tools")]
from gen_course01 import answers_file, write  # noqa: E402

T = "courses/trackB-C"

QUIZ = {
    "1a_from_python": [
        ("q1", "You changed hello.c and saved it. Then you start ./hello again, and nothing is different. What did you forget?\n  a) to restart Ubuntu   b) to compile it again   c) to delete the old program", "b", "The idea, part 1: which file does the computer run?"),
        ("q2", "What is   17 / 5   in C, when both are ints?", "3 | three", "The idea, part 2: whole numbers only."),
        ("q3", "And what is   17 % 5 ?", "2 | two", "The idea, part 2: what's left over."),
        ("q4", "How many times does   for (int i = 0; i < 6; i++)   run its block?", "6 | six", "The idea, part 3: write down every i, starting with 0."),
        ("q5", "In C, what decides which lines belong to an if?\n  a) the spaces in front of them   b) the semicolons   c) the braces { }", "c", "The idea, part 3: compare Python and C in the table."),
    ],
    "1b_addresses": [
        ("q1", "int a[4] is an array. What is the highest index you may use?", "3 | three", "The idea, part 1: which number does the first one have?"),
        ("q2", "An int needs 4 bytes, and a[0] is at the address 2000. At which address is a[3]?", "2012", "The idea, part 1: how far is it from one to the next?"),
        ("q3", "int n = 5;   int *p = &n;   *p = 9;   What is n now?", "9 | nine", "The idea, part 2: *p is the thing that p points at."),
        ("q4", "A function should change a variable of main. What do you give it? (value / address / copy)", "address | the address", "The idea, part 3: compare both functions of the picture."),
        ("q5", "You write to a[10], but the array has 10 numbers. What does C do?\n  a) it always stops with an error   b) it makes the array longer   c) it writes into whatever is there", "c", "The idea, part 4: who checks it?"),
    ],
    "3a_hello": [
        ("q1", "Which placeholder prints an int as a normal number?", "%d | %i", "The idea, part 2: the first row of the table."),
        ("q2", "What does   printf(\"%.1f\", 2.468);   print?", "2.5", "The idea, part 2: one digit after the point, and it's rounded."),
        ("q3", "What does   printf(\"[%4d]\", 25);   print? Write a dot for each space.", "[..25]", "The idea, part 3: 4 is the whole width, not the number of spaces."),
        ("q4", "What does   printf(\"%x\", 26);   print?", "1a", "The idea, part 2: hex. 26 is 16 + 10."),
        ("q5", "A user types a text into the variable   input   . Which one is safe?\n  a) printf(input);   b) printf(\"%s\", input);   c) both", "b", "The idea, part 4: who writes the first text of printf?"),
    ],
    "3b_alloc": [
        ("q1", "What is in the memory that malloc gives you?\n  a) always zeros   b) whatever was there before   c) random numbers", "b", "The idea, part 2: does anybody clean up?"),
        ("q2", "Which function gives you memory full of zeros?", "calloc | calloc()", "The idea, part 2: the picture has two names."),
        ("q3", "What does malloc give you when there's no memory left?", "NULL", "The idea, part 1: the second step."),
        ("q4", "A server forgets free() for each visitor. What happens?\n  a) nothing: C cleans up after each visitor   b) it uses more and more memory   c) the next visitor sees an error at once", "b", "The idea, part 3: what is a leak?"),
        ("q5", "After free(p), the program reads *p. Is that allowed? (yes or no)", "no", "The idea, part 3: whose memory is it now?"),
    ],
    "3c_memcpy": [
        ("q1", "How many bytes does the string \"router\" need in memory?", "7 | seven", "The idea, part 1: count what's behind the last letter too."),
        ("q2", "And what does strlen(\"router\") give?", "6 | six", "The idea, part 1: does strlen count the end?"),
        ("q3", "Who decides how many bytes memcpy copies?\n  a) the \\0 in the source   b) the size of the target   c) the number you give it", "c", "The idea, part 2: the table."),
        ("q4", "A text in memory has lost its \\0. What does printf(\"%s\") do?\n  a) it prints nothing   b) it goes on, and prints what's behind the text   c) it stops at the last letter", "b", "The idea, part 1: how does it know where the text ends?"),
        ("q5", "char name[8];   What is the longest name that fits, in letters?", "7 | seven", "The idea, part 3: one place is taken."),
    ],
    "3d_speed": [
        ("q1", "What do you give to qsort, so that it knows which of two things comes first? (one word: a ...)", "function | a function | compare function | comparison function | a compare function | a comparison function", "The idea, part 1: the fourth thing it gets."),
        ("q2", "qsort calls compare(a, b), and a has to come first. What does compare return?\n  a) a negative number   b) 0   c) a positive number", "a", "The idea, part 2: the table."),
        ("q3", "a is a const void *. What does   *(const int *)a   give you?\n  a) an address   b) the int that is stored there   c) the size of an int", "b", "The idea, part 2: read it from the right to the left."),
        ("q4", "Which work happens in a Python loop on each round, but not in C?\n  a) looking up what kind of value it is   b) adding the numbers   c) reading the numbers from memory", "a", "The idea, part 3: when does C decide about types?"),
        ("q5", "You calculate (total + x) % 1000 in each round of a long loop, and not only at the end. Why?\n  a) it's faster   b) it looks better   c) the total never gets too big for its type", "c", "The idea, part 4: how many bits are there?"),
    ],
    "3e_dangerous": [
        ("q1", "How does an int with the value 0x0502 lie in memory on your PC? Write its four bytes in hex, with spaces.", "02 05 00 00", "The idea, part 2: the smallest part comes first."),
        ("q2", "Which line stops the buffer overflow?\n  a) a check of the length before the copy   b) a longer buffer   c) a password", "a", "The idea, part 3: what was missing?"),
        ("q3", "A program runs   ping -c 1 <what you type>   in a shell. You type   localhost; whoami   . How many commands does the shell run?", "2 | two", "The idea, part 4: what does ; mean to a shell?"),
        ("q4", "You want to allow only what you expect, and refuse everything else. What is such a list called? (allowlist or blocklist)", "allowlist", "The idea, part 5: which of the two can forget something dangerous?"),
        ("q5", "Both bugs have the same root. Which one?\n  a) the program is too old   b) the program trusts what the user typed   c) the computer has too little memory", "b", "The idea, part 5: the first sentence."),
        ("q6", "May you try this on the website of a shop, if you don't break anything? (yes or no)", "no", "The box at the top of the lesson."),
    ],
    "3f_structs": [
        ("q1", "p is a POINTER to a struct with the field size. How do you write its size?", "p->size | (*p).size", "The idea, part 3: the arrow."),
        ("q2", "And when p is the struct itself?", "p.size", "The idea, part 1: how do you get to a field?"),
        ("q3", "struct Packet b = a;   b.size = 0;   Does a.size change? (yes or no)", "no", "The idea, part 2: is b a copy, or an address?"),
        ("q4", "A struct has two ints and a char[8]. How many bytes does it need?", "16 | sixteen", "The idea, part 1: add up the picture."),
        ("q5", "Why do functions often get a pointer to a struct, even when they only read it?\n  a) otherwise everything would be copied   b) structs can't be given to functions   c) pointers are safer", "a", "The idea, part 3: what does a big struct cost?"),
    ],
    "3h_hex_and_bytes": [
        ("q1", "An int has the value 0x1234. Write its four bytes in memory order, in hex, with spaces.", "34 12 00 00", "The idea, part 3: the smallest byte comes first."),
        ("q2", "Which byte of the int 0x11223344 is stored first in memory? (two hex digits)", "44 | 0x44", "The idea, part 3: which end comes first?"),
        ("q3", "How many bytes does one int take in C?", "4 | four", "The idea, part 2: how big is a whole number in C?"),
        ("q4", "Two hex digits stand for how many bytes?", "1 | one | 1 byte | one byte", "The idea, part 1: one hex digit is four bits."),
        ("q5", "The number 7 is stored as an int. Write its four bytes in memory order, in hex, with spaces.", "07 00 00 00", "The idea, part 3: a small number has zero bytes after it."),
    ],
    "3i_the_stack": [
        ("q1", "main calls greet. While greet is running, which frame is on top? (main or greet)", "greet | greet's | greet's frame", "The idea, part 1: the newest call is on top."),
        ("q2", "A function returns. What happens to its stack frame?\n  a) it stays for later   b) it pops off and is gone   c) it moves into main", "b", "The idea, part 1: like a stack of plates."),
        ("q3", "What does the CPU save so it knows where to carry on after a called function returns? (two words)", "return address | the return address | a return address", "The idea, part 2: it rides along on the stack."),
        ("q4", "The saved return address sits right next to a function's what?\n  a) its local variables   b) the heap   c) the keyboard", "a", "The idea, part 2: where is it kept?"),
        ("q5", "Which bug can overwrite the saved return address?\n  a) a slow program   b) a buffer overflow in a local array   c) a missing printf", "b", "The idea, part 3: what runs off the end of a buffer?"),
        ("q6", "From B3e: the ticket overflow overwrote what?\n  a) a far-away file   b) the neighbouring byte in memory   c) nothing at all", "b", "The idea, part 3: the stack bug reaches further than B3e's neighbour."),
    ],
    "3j_protections": [
        ("q1", "What does a stack canary do when an overflow changes it?\n  a) it quietly fixes the bug   b) the program aborts   c) it makes the program faster", "b", "The idea, part 1: the trip-wire."),
        ("q2", "B3e compiled the vulnerable program with -fno-stack-protector. What did that switch off?\n  a) the stack canary   b) the network   c) printf", "a", "The idea, part 1: what does -fstack-protector add?"),
        ("q3", "What does ASLR change between runs?\n  a) the program's output   b) the addresses of the stack and libraries   c) the source code", "b", "The idea, part 2: why did gdb's addresses differ?"),
        ("q4", "NX / DEP stops memory that holds data from being used as what?", "code | instructions | runnable code | executable code", "The idea, part 3: data is not ___."),
        ("q5", "Do the canary, ASLR and NX together FIX the buffer overflow bug? (yes or no)", "no", "The idea, part 5: the honest part."),
        ("q6", "What is the real fix for the overflow?\n  a) a stronger password   b) checking the length before copying   c) a faster CPU", "b", "The idea, part 5: the fix from B3e."),
    ],
}

ASSESSMENT = {
    "a": [
        ("q1", "Which program turns demo.c into something the computer can run?", "gcc | the compiler | compiler | a compiler", "B1a: the first step, before you can start it."),
        ("q2", "What is   29 / 10   in C, when both are ints?", "2 | two", "B1a: whole numbers only."),
        ("q3", "How many times does   for (int i = 1; i < 8; i++)   run its block?", "7 | seven", "B1a: write down every i."),
        ("q4", "int a[6] is an array. Which index does its last number have?", "5 | five", "B1b: which number does the first one have?"),
        ("q5", "int x = 3;   int *p = &x;   *p = *p + 4;   What is x now?", "7 | seven", "B1b: *p is the thing that p points at."),
        ("q6", "What does   printf(\"%.2f\", 1.239);   print?", "1.24", "B3a: two digits after the point, rounded."),
        ("q7", "Why is   printf(input);   dangerous, when a user typed the input?\n  a) it's too slow   b) placeholders in the input make printf read memory   c) it forgets the new line", "b", "B3a: who writes the first text of printf?"),
        ("q8", "Which function gives memory back?", "free | free()", "B3b: the last step."),
        ("q9", "You need 8 ints, all 0 at the start. What is the best choice?\n  a) malloc(8)   b) calloc(8, sizeof(int))   c) free(8)", "b", "B3b: which one cleans the memory first?"),
        ("q10", "How many bytes does the string \"admin\" need in memory?", "6 | six", "B3c: count the end too."),
        ("q11", "How does strcpy know when to stop?\n  a) at the \\0 of the source   b) when the target is full   c) at the first space", "a", "B3c: it never asks how big the target is."),
        ("q12", "compare(a, b) returns 0. What does that tell qsort?\n  a) a comes first   b) there was an error   c) both are equal", "c", "B3d: the table with the three cases."),
        ("q13", "An int with the value 0x0A01 lies in memory on your PC. Which byte comes first? (in hex)", "01 | 1 | 0x01 | 0x1", "B3e: little-endian."),
        ("q14", "struct { char code[4]; char level; }   Without a check, a program copies 5 letters into code. Where does the fifth one go?\n  a) it's cut off   b) into level   c) it stays in the keyboard", "b", "B3e: the fields are neighbours."),
        ("q15", "A program puts your text into a shell command. Which character ends that command, so that a second one can start?\n  a) *   b) ;   c) -", "b", "B3e: the example with echo."),
        ("q16", "h is a pointer to a struct with the field name. How do you write its name?", "h->name | (*h).name", "B3f: the arrow."),
        ("q17", "You give a struct (not its address) to a function, and the function changes a field. Does the caller see that? (yes or no)", "no", "B3f: what does the function get?"),
        ("q18", "A program that anybody can use runs as administrator, and it has a hole. What makes that worse?\n  a) the attacker gets the rights of the program   b) the program is slower   c) nothing", "a", "0e: least privilege."),
    ],
    "b": [
        ("q1", "Which file do you give to gcc?\n  a) the program   b) the source code   c) the output", "b", "B1a: what do you write, and what does gcc make of it?"),
        ("q2", "What is   29 % 10 ?", "9 | nine", "B1a: what's left over."),
        ("q3", "int n = 20;   while (n > 5) { n = n / 2; }   What is n at the end?", "5 | five", "B1a: write down n after each round."),
        ("q4", "An int needs 4 bytes, and a[0] is at the address 5000. At which address is a[2]?", "5008", "B1b: how far is it from one to the next?"),
        ("q5", "What does   &count   give you?\n  a) the value of count   b) the size of count   c) the address of count", "c", "B1b: & and * are opposites."),
        ("q6", "What does   printf(\"%03d\", 7);   print?", "007", "B3a: a 0 in front of the width fills with zeros."),
        ("q7", "Which placeholder prints a string?", "%s", "B3a: s, like string."),
        ("q8", "A program calls malloc in a loop, and never free. What is that called? (a memory ...)", "leak | memory leak | a memory leak", "B3b: it gets lost, drop by drop."),
        ("q9", "What do you check directly after malloc?\n  a) if the memory is full of zeros   b) if the pointer is NULL   c) if the program is fast enough", "b", "B3b: what if there's no memory left?"),
        ("q10", "char pin[5];   How many digits can you store there as a string?", "4 | four", "B3c: one place is taken."),
        ("q11", "You copy the text \"abc\" with   memcpy(target, \"abc\", 3);   What is missing in the target?\n  a) nothing   b) the first letter   c) the \\0", "c", "B3c: what does strlen count, and what not?"),
        ("q12", "qsort should put the biggest number first. compare(a, b) gets a = 9 and b = 4. What does it return?\n  a) a negative number   b) 0   c) a positive number", "a", "B3d: which of the two comes first here?"),
        ("q13", "The four bytes   10 02 00 00   are an int on your PC. What is it in hex?", "0x210 | 0x0210 | 210 | 0210 | 0x00000210 | x210", "B3e: read the bytes backwards."),
        ("q14", "What protects from a buffer overflow?\n  a) checking the length before copying   b) a strong password   c) HTTPS", "a", "B3e: the missing line."),
        ("q15", "Letters and spaces are allowed, everything else is refused. What is such a list called?", "allowlist | an allowlist | allow list | whitelist", "B3e: it names what's allowed."),
        ("q16", "u is a struct (not a pointer) with the field failed. How do you write its failed?", "u.failed", "B3f: a dot or an arrow?"),
        ("q17", "A struct has an int and a char[12]. How many bytes does it need?", "16 | sixteen", "B3f: add up the fields."),
        ("q18", "A weak spot is known, and somebody writes a program that uses it. What is that program called?\n  a) a patch   b) an exploit   c) a control", "b", "3b: weak spot, and what uses it."),
    ],
}


def main() -> None:
    for root, reference in ((COURSE, False), (HERE, True)):
        for folder, questions in QUIZ.items():
            write(root, f"{T}/{folder}/quiz.txt", answers_file("B" + folder[:2], questions, reference))
        for version, questions in ASSESSMENT.items():
            assert all(": " in hint[:5] for *_, hint in questions)
            write(root, f"{T}/3g_assessment/quiz_{version}.txt", answers_file("B3g", questions, reference))
    print(f"wrote {len(QUIZ)} quizzes and {len(ASSESSMENT)} versions of the assessment into {COURSE} and {HERE}")


if __name__ == "__main__":
    main()
