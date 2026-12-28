"""Generate trackA-architecture's question files: the quick quiz of each lesson, and the assessment (2m) in two versions.

    python tools/gen_trackA.py ../MiloCyberCourse        # writes the learner copies there, and the references here

The circuits come from gen_circuits.py. The .asm references are written by hand. 2f's exercise already is a quiz.
In an accepted answer, | separates alternatives.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
COURSE = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(HERE / "tools")]
from gen_course01 import answers_file, write  # noqa: E402

T = "courses/trackA-architecture"

QUIZ = {
    "2a_gates": [
        ("q1", "A is 1 and B is 0. What does XOR give?", "1", "The idea, part 2: are they different?"),
        ("q2", "Which gate gives 0 only when both inputs are 0? (AND / OR / NAND / XOR)", "OR", "The idea, part 3: look for a column with a single 0, in the first row."),
        ("q3", "What does the small circle at the output of a gate mean?\n  a) nothing is connected   b) the output is always 0   c) the result is turned around", "c", "The idea, part 2: compare the pictures of AND and NAND."),
        ("q4", "A circuit has 4 inputs. How many rows does its truth table have?", "16 | sixteen", "The idea, part 3: each new input doubles the number of rows."),
    ],
    "2b_nand_only": [
        ("q1", "Both inputs of a NOR gate are connected to A, and A is 0. What comes out?", "1", "The idea, part 3: the first step of the example."),
        ("q2", "m = A OR B, and out = NOT m. What is out when A is 0 and B is 1?", "0", "The idea, part 1: first the column m, and then the column out."),
        ("q3", "Two circuits look very different inside, but have the same truth table. What follows?\n  a) one of them is wrong   b) they do the same job   c) they have the same number of gates", "b", "The idea, part 2: what does a truth table tell you?"),
        ("q4", "Why is it practical that everything can be built from NAND?\n  a) a factory needs only one kind of part   b) NAND gates need no power   c) the circuits have fewer gates", "a", "The idea, part 2: the last two sentences."),
    ],
    "2c_half_adder": [
        ("q1", "What is 1 + 1 in binary?", "10", "The idea, part 1: which digits are there in binary?"),
        ("q2", "What is 0011 + 0001 in binary? (4 bits)", "0100 | 100", "The idea, part 1: go from right to left, and don't forget the carries."),
        ("q3", "Which output of the half adder goes to the next column? (S or C)", "C", "The idea, part 2: which one do you write down, and which one do you carry?"),
        ("q4", "Why is it called HALF an adder?\n  a) it has no input for a carry from the right   b) it only works half of the time   c) it only adds even numbers", "a", "The idea, part 2: what's missing for the other columns?"),
    ],
    "2d_full_adder": [
        ("q1", "What is 1 + 1 + 1 in binary?", "11", "The idea, part 1: count the ones, and write the number in binary."),
        ("q2", "A is 1, B is 0 and Cin is 1. What is S?", "0", "The idea, part 1: how many ones are there? S is the right digit of that number."),
        ("q3", "And what is Cout?", "1", "The idea, part 1: Cout is the left digit."),
        ("q4", "Can both half adders inside a full adder give a carry at the same time? (yes or no)", "no", "The idea, part 2: if the first one carries, what is its S?"),
    ],
    "2e_adder4": [
        ("q1", "How many full adders do you need for two numbers of 8 bits?", "8 | eight", "The idea, part 1: one for each column."),
        ("q2", "A 4-bit adder calculates 1111 + 0001 (Cin is 0). What is S?", "0000 | 0", "The idea, part 3: S has room for only 4 bits."),
        ("q3", "And what is Cout?", "1", "The idea, part 3: where does the fifth bit go?"),
        ("q4", "Which full adder has to wait the longest until its result is right?\n  a) the one for the lowest bits   b) all wait equally long   c) the one for the highest bits", "c", "The idea, part 1: which way does the carry go?"),
    ],
    "2g_add": [
        ("q1", "R5 is 10. What is in R2 after   ADD R2, R5, #-3 ?", "7 | seven", "The idea, part 3: the first register gets the result."),
        ("q2", "And what is in R5 after it?", "10 | ten", "The idea, part 3: which register is written, and which is only read?"),
        ("q3", "Does the assembler accept   ADD R1, R1, #100 ? (yes or no)", "no", "The idea, part 3: how big can the number after # be?"),
        ("q4", "You forget HALT at the end of your program. What does the CPU do?\n  a) it stops at .END   b) it goes on, and runs whatever comes next in memory   c) it starts again", "b", "The idea, part 4: does the circle ever stop by itself?"),
    ],
    "2h_subtract": [
        ("q1", "What is NOT 0011? (4 bits)", "1100", "The idea, part 1: turn every bit around."),
        ("q2", "What is -7 in 4-bit two's complement?", "1001", "The idea, part 1: two steps, starting with 0111."),
        ("q3", "R2 is 9. Which number is in R1 after   NOT R1, R2 ?", "-10", "The Demo: NOT alone is one step short."),
        ("q4", "Why do you use R3 for the minus number, and not R2 itself?\n  a) R2 is slower   b) the old value of R2 would be lost   c) NOT doesn't work on R2", "b", "The idea, part 3: what if you need it again later?"),
    ],
    "2i_multiply": [
        ("q1", "The last register that was written got a 0. Does BRp jump? (yes or no)", "no", "The idea, part 1: is 0 positive?"),
        ("q2", "R4 is 3. A loop does its work, then   ADD R4, R4, #-1   and   BRp LOOP   . How many times is the work done?", "3 | three", "The idea, part 3: write down R4 after each round."),
        ("q3", "Which register does BRp look at?\n  a) always R0   b) the one with the name of the label   c) the one that was written last", "c", "The idea, part 1: when are N, Z and P set?"),
        ("q4", "Type the instruction that sets R5 to 0, whatever was in it.", "AND R5, R5, #0 | AND R5,R5,#0 | AND R5 R5 #0 | AND R5, R5, 0 | AND R5, R5, x0", "The idea, part 3: the first line of the example does it for R0."),
    ],
    "2j_hello": [
        ("q1", "How many words of memory does   .STRINGZ \"cat\"   take?", "4 | four", "The idea, part 2: count what's behind the last letter too."),
        ("q2", "Which one puts the ADDRESS of a label into a register? (LD or LEA)", "LEA", "The idea, part 3: the A in its name."),
        ("q3", "The 0 at the end of a string was overwritten. What does PUTS do?\n  a) it prints nothing   b) it goes on, and prints what's behind the string   c) it stops at the last letter", "b", "The idea, part 2: how does PUTS know where to stop?"),
        ("q4", "Why does the string come after HALT?\n  a) otherwise the CPU would run the letters as instructions   b) strings have to be at the end of memory   c) it's only prettier", "a", "The idea, part 4: does the CPU see a difference between code and data?"),
    ],
    "2k_max": [
        ("q1", "R1 is x4000. Which address does   LDR R3, R1, #2   read?", "x4002 | 0x4002 | 4002", "The idea, part 2: the number at the end is added."),
        ("q2", "You start with best = 0, and all the numbers in the array are negative. What comes out?", "0 | zero", "The idea, part 4: is any of them bigger than your best?"),
        ("q3", "A - B is negative. What does that mean?\n  a) A is smaller than B   b) A is bigger than B   c) A is negative", "a", "The idea, part 3: try it with 3 and 5."),
        ("q4", "R1 holds the address of a number in the array. What do you add to R1 to get to the next one?", "1 | one | #1", "The idea, part 1: they're neighbours."),
    ],
    "2l_shout": [
        ("q1", "a is 97. Which number is d?", "100", "The idea, part 1: the letters are in order."),
        ("q2", "What do you subtract from a small letter to get the big one? (decimal)", "32 | x20", "The idea, part 1: compare a and A."),
        ("q3", "Why can't you write   ADD R0, R0, #-97 ?\n  a) R0 can't be negative   b) ADD can't subtract   c) -97 doesn't fit into the 5 bits after #", "c", "The idea, part 3: the smallest number is -16."),
        ("q4", "Does GETC show the typed character on the screen? (yes or no)", "no", "The idea, part 2: who prints it?"),
    ],
}

ASSESSMENT = {
    "a": [
        ("q1", "A is 1 and B is 1. What does NAND give?", "0", "A2a: AND, turned around."),
        ("q2", "Which gate gives 1 only when the inputs are different?", "XOR", "A2a: the picture with a second line."),
        ("q3", "How many rows does a truth table with 5 inputs have?", "32", "A2a: 2 inputs have 4, 3 inputs have 8."),
        ("q4", "You have only NAND gates. What do you connect to both inputs of one gate to get NOT A?", "A | A and A | A, A", "A2b: the first thing you built."),
        ("q5", "How do you show that two circuits do the same job?\n  a) count the gates   b) compare the colors of the wires   c) compare their truth tables", "c", "A2b: whatever is inside."),
        ("q6", "What is 0110 + 0011 in binary? (4 bits)", "1001", "A2c: column by column, from the right."),
        ("q7", "Which input does a full adder have that a half adder doesn't? (its name in your circuit)", "Cin | carry in", "A2d: three things to add."),
        ("q8", "A 4-bit adder gets 1000 + 1000. What is S?", "0000 | 0", "A2e: the fifth bit doesn't fit into S."),
        ("q9", "What is x2F in decimal?", "47", "A2f: 2 times 16, and F."),
        ("q10", "What is the 4-bit two's complement number 1110 in decimal?", "-2", "A2f: look at the wheel, or turn the bits around and add 1."),
        ("q11", "Which register holds the address of the next instruction? (two letters)", "PC | program counter", "A2g: it isn't one of R0 to R7."),
        ("q12", "R1 is 4. What is in R1 after   ADD R1, R1, R1   , done twice?", "16 | sixteen", "A2g: do it line by line."),
        ("q13", "LC-3 has no instruction to subtract. Which two instructions make R2 negative? (as: X and Y)", "NOT and ADD | ADD and NOT | NOT, ADD | NOT ADD", "A2h: turn around, and one more."),
        ("q14", "After   ADD R3, R3, #-1   R3 is -1. Which of these jumps?\n  a) BRz   b) BRzp   c) BRn", "c", "A2i: N, Z or P?"),
        ("q15", "How does PUTS know where the string ends?\n  a) at a word that is 0   b) at the first space   c) it knows the length", "a", "A2j: what .STRINGZ puts behind the letters."),
        ("q16", "R1 is x5000. Which address does   LDR R0, R1, #3   read?", "x5003 | 0x5003 | 5003", "A2k: address plus the number at the end."),
        ("q17", "A is 65. Which number is F?", "70", "A2l: the letters are in order."),
        ("q18", "What is the difference between a program and a process?\n  a) none   b) a process is a program that is running   c) a program is always bigger", "b", "0d: one is a file, and one is alive."),
    ],
    "b": [
        ("q1", "A is 0 and B is 0. What does NOR give?", "1", "A2a: OR, turned around."),
        ("q2", "Which gate gives 1 only when both inputs are 1?", "AND", "A2a: the picture with the round side."),
        ("q3", "How many rows does a truth table with 6 inputs have?", "64", "A2a: 2 inputs have 4, 3 inputs have 8."),
        ("q4", "You put a NOT behind a NAND gate. Which gate do you have now?", "AND", "A2b: turned around twice."),
        ("q5", "All gates of your circuit are NAND gates. What can you build?\n  a) only NOT and AND   b) everything   c) everything except XOR", "b", "A2b: what does universal mean?"),
        ("q6", "What is 0101 + 0011 in binary? (4 bits)", "1000", "A2c: column by column, from the right."),
        ("q7", "A full adder gets 1, 1 and 0. What is Cout?", "1", "A2d: how many ones, written in binary?"),
        ("q8", "A 4-bit adder gets 1111 + 0010. What is S?", "0001 | 1", "A2e: the fifth bit doesn't fit into S."),
        ("q9", "What is x3A in decimal?", "58", "A2f: 3 times 16, and A."),
        ("q10", "What is the 4-bit two's complement number 1100 in decimal?", "-4", "A2f: look at the wheel, or turn the bits around and add 1."),
        ("q11", "How many registers does an LC-3 program calculate with? (R0 to ...)", "8 | eight", "A2g: count R0 too."),
        ("q12", "R1 is 3. What is in R1 after   ADD R1, R1, #5   and then   ADD R1, R1, R1 ?", "16 | sixteen", "A2g: do it line by line."),
        ("q13", "R4 is 6. Which number is in R4 after   NOT R4, R4   and then   ADD R4, R4, #1 ?", "-6", "A2h: both steps of making a number negative."),
        ("q14", "After   ADD R3, R3, #-1   R3 is 0. Which of these jumps?\n  a) BRzp   b) BRp   c) BRn", "a", "A2i: N, Z or P?"),
        ("q15", "How many words of memory does   .STRINGZ \"door\"   take?", "5 | five", "A2j: count what's behind the last letter too."),
        ("q16", "You want to know if R1 is bigger than R2. What do you calculate first?\n  a) R1 + R2   b) R1 AND R2   c) R1 - R2", "c", "A2k: comparing is subtracting."),
        ("q17", "a is 97. Which number is h?", "104", "A2l: the letters are in order."),
        ("q18", "Turning letters into numbers with a table that everybody knows: what is that?\n  a) encryption   b) encoding   c) hashing", "b", "3f: is there a secret in it?"),
    ],
}


def main() -> None:
    for root, reference in ((COURSE, False), (HERE, True)):
        for folder, questions in QUIZ.items():
            write(root, f"{T}/{folder}/quiz.txt", answers_file("A" + folder[:2], questions, reference))
        for version, questions in ASSESSMENT.items():
            assert all(": " in hint[:5] for *_, hint in questions)
            write(root, f"{T}/2m_assessment/quiz_{version}.txt", answers_file("A2m", questions, reference))
    print(f"wrote {len(QUIZ)} quizzes and {len(ASSESSMENT)} versions of the assessment into {COURSE} and {HERE}")


if __name__ == "__main__":
    main()
