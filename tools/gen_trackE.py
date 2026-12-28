"""Generate trackE-crypto's question files and practice files into BOTH repos (deterministic).

    python tools/gen_trackE.py ../MiloCyberCourse

Same format as gen_course01.py. Every number in an answer is calculated here with the track's own by_hand.py (or Python's pow), never typed in.
Re-running it overwrites these files, so run it only on upstream, never on a learner's fork.
"""
import importlib.util
import random
import re
import sys
from pathlib import Path

from gen_course01 import SOL, answers_file, write

COURSE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else SOL.parent / "MiloCyberCourse"
C = "courses/trackE-crypto"
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("by_hand", COURSE / C / "by_hand.py")
lab = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lab)


def b(row: str) -> str:
    """Accept a row of bits with or without spaces in it."""
    half = len(row) // 2
    forms = dict.fromkeys([row, f"{row[:half]} {row[half:]}", " ".join(row), *([f"{row[:2]} {row[2:]}"] if len(row) == 4 else [])])
    return " | ".join(forms)


def letter(row: str) -> str:
    return chr(int(row, 2))


def eight(c: str) -> str:
    return f"{ord(c):08b}"


# ---------- the numbers ----------
SHIFT_NOTE, SHIFT_BY = "meet me at the old bridge at noon", 9
LONG_TEXT = """\
the shop on the corner opens at nine every morning, except on sunday. the owner keeps the keys in a small green tin
under the counter, next to the spare fuses. when the last customer has left, she counts the money, locks the safe,
and sets the alarm. then she takes the late bus home. nobody has ever broken in, but she checks the street twice,
because the shop next door was robbed three times in ten weeks. she tells every new helper the same thing:
never leave the tin on the counter, never tell a stranger where it is, and never write the code on the lid.
"""
LONG_BY = 11
PAD = "10110101"                       # one key for two letters: the mistake in E3
FIRST, SECOND = "N", "O"
DH_CLOCK, DH_START, DH_A, DH_B = 29, 2, 5, 8
P, Q, KEY_E = 5, 11, 3                 # the learner's own key in E5 and E6
N, PHI = P * Q, (P - 1) * (Q - 1)
D, K = lab.private_key(KEY_E, PHI)
BREAK_N, BREAK_E = 77, 7
BREAK_P = lab.smallest_factor(BREAK_N)[0]
BREAK_Q = BREAK_N // BREAK_P
BREAK_D = lab.private_key(BREAK_E, (BREAK_P - 1) * (BREAK_Q - 1))[0]
BREAK_M = 9
KEY, BLOCK = "1001110010", "11110110"  # the learner's simplified DES in E7 and E8 (the README walks through another pair)
STEPS = lab.sdes_steps(BLOCK, KEY)
KEYS = STEPS["keys"]
ONE, TWO = STEPS["round1"], STEPS["round2"]
FOUND = lab.keys_that_fit(BLOCK, STEPS["out"])
SECOND_BLOCK = next(p for p in (f"{n:08b}" for n in range(256))
                    if [k for k in FOUND if lab.sdes(p, k) == lab.sdes(p, KEY)] == [KEY])
PICTURE = lab.picture_blocks()


def different(rows: list[list[str]]) -> int:
    return len({block for row in rows for block in row})


def power_hint(base: int, exponent: int, clock: int) -> str:
    return f"Multiply by {base} again and again, and take the remainder on the clock of {clock} after every step. {exponent} steps in all."


FILES = {
    "E1_clock/answers.txt": [
        ("q1", "It's 10 o'clock. What does a 12-hour clock show 5 hours later?", "3 | 3 o'clock", "10 + 5 = 15, and then take 12 away."),
        ("q2", "What is the remainder of 38 on a clock with 7 hours?", str(38 % 7), "How many whole 7s fit in 38? What's left?"),
        ("q3", "What is 100 mod 9?", str(100 % 9), "\"mod\" is short for: the remainder on a clock with that many hours."),
        ("q4", "What is 24 mod 6?", str(24 % 6), "6 fits in 24 exactly. What's left?"),
        ("q5", "What is the biggest remainder you can get on a clock with 11 hours?", "10", "The hours go from 0 to ...?"),
        ("q6", "What is 4^3 mod 5? (4 x 4 x 4, on a clock with 5 hours.)", str(pow(4, 3, 5)), power_hint(4, 3, 5)),
        ("q7", "What is 3^8 mod 7? Use small steps, or the spreadsheet.", str(pow(3, 8, 7)), power_hint(3, 8, 7)),
        ("q8", "What is 7^20 mod 13? Use the spreadsheet.", str(pow(7, 20, 13)), power_hint(7, 20, 13)),
        ("q9", "Somebody says: \"on a clock with 12 hours, my number is 5\". Can you tell which number they started with?\n  a) yes: 5   b) no: 5, 17, 29 and many others all give 5   c) yes: 17", "b", "The idea, part 4: many numbers end at the same hour."),
    ],
    "E2_caesar/answers.txt": [
        ("q1", "Move every letter of \"zebra\" 3 places forward. What do you get?", lab.shift("zebra", 3), "After z, the alphabet starts again at a (E1: a clock with 26 hours)."),
        ("q2", "Read note.txt. What does it say?", SHIFT_NOTE, "Try all 25 shifts. Only one of them gives real words."),
        ("q3", "With which shift was it made? (How many places forward?)", str(SHIFT_BY), "How far did you have to go back?"),
        ("q4", "How many shifts can somebody try before they've tried them all? (Not counting the one that changes nothing.)", "25", "There are 26 hours on this clock, and 0 does nothing."),
        ("q5", "Read message.txt. Which letter is in it most often?", lab.shift("e", LONG_BY), "Use the count command on the file."),
        ("q6", "Which letter does it stand for, most likely?", "e", "What's the most common letter in English?"),
        ("q7", "So how many places forward was every letter moved?", str(LONG_BY), "Count from the English letter to the one you see: e, f, g, ..."),
        ("q8", "Decrypt it. Where does the owner keep the keys? (Two or three words are enough: in a small green ...)", "tin | in a tin | a tin | in a small green tin | small green tin | a small green tin", "Move every letter back by your answer to q7. It's in the first two lines."),
        ("q9", "Now every letter gets its own random partner, instead of one shift. That gives far too many keys to try. Is it safe?\n  a) yes, nobody can try them all   b) no: the most common letter is still the most common one", "b", "The idea, part 3: what stays the same after the swap?"),
    ],
    "E3_xor/answers.txt": [
        ("q1", "Which number is 00001101 in bits?", str(0b1101), "Add the places that have a 1: 8, 4, 2, 1."),
        ("q2", "Write 77 as 8 bits.", b(f"{77:08b}"), "Start with the biggest place that fits: 64. What's left?"),
        ("q3", "Which letter is 01001101? (A is 65, B is 66, and so on.)", letter(eight("M")), "First turn the bits into a number."),
        ("q4", "What is 1100 XOR 1010?", b(lab.xor("1100", "1010")), "Column by column: 1 where the two bits differ, 0 where they are the same."),
        ("q5", f"Encrypt {eight('K')} (the letter K) with the key 01101010.", b(lab.xor(eight("K"), "01101010")), "XOR each bit with the bit of the key below it."),
        ("q6", "Decrypt your answer to q5 with the same key. Which letter do you get?", "K", "XOR with the same key twice gives back what you had."),
        ("q7", f"Two letters were encrypted with the SAME key. They became {lab.xor(eight(FIRST), PAD)} and {lab.xor(eight(SECOND), PAD)}.\nYou happen to know that the first letter is {FIRST}, so {eight(FIRST)}. What is the key?", b(PAD), "Known letter XOR encrypted letter = key."),
        ("q8", "Then what is the second letter?", SECOND, "Use the key from q7 on the second one."),
        ("q9", "What makes a one-time pad impossible to break?\n  a) the key is random, as long as the message, secret, and used only once   b) XOR is a secret method   c) the key is a very good password", "a", "The idea, part 4."),
    ],
    "E4_diffie_hellman/answers.txt": [
        ("q1", f"You and Kim agree in public on a clock with {DH_CLOCK} hours and the start number {DH_START}.\nYour secret number is {DH_A}. Which number do you send to Kim?", str(pow(DH_START, DH_A, DH_CLOCK)), power_hint(DH_START, DH_A, DH_CLOCK)),
        ("q2", f"Kim sends you {pow(DH_START, DH_B, DH_CLOCK)}. What is your shared secret?", str(pow(DH_START, DH_A * DH_B, DH_CLOCK)), "Kim's number to the power of YOUR secret, on the same clock."),
        ("q3", f"Check it from the other side: Kim's secret is {DH_B}. Kim takes your number (q1) to the power {DH_B}. What comes out?", str(pow(DH_START, DH_A * DH_B, DH_CLOCK)), "It should be the same number as q2. If not, one of the two went wrong."),
        ("q4", "Somebody listens to everything you two send. Which numbers do they know?\n  a) the clock, the start number, and the two numbers you sent   b) only the clock   c) the clock, and both secret numbers", "a", "The picture in part 2: what crosses the line in the middle?"),
        ("q5", f"With small numbers, the listener can try every secret. Another pair uses clock 19 and start number 2, and one of them sends {pow(2, 7, 19)}. What is their secret number?", "7", "Make a list of 2^1, 2^2, 2^3, ... on the clock of 19, until you see it."),
        ("q6", "Why doesn't that work with real numbers?\n  a) the numbers are written in another language   b) the clock has a number of hundreds of digits, so the list would never end   c) the start number is secret", "b", "The idea, part 3."),
        ("q7", "Somebody in the middle answers you and pretends to be Kim. Does Diffie-Hellman notice?\n  a) yes, always   b) no: it makes a shared secret, but doesn't prove with whom", "b", "3e: which question isn't answered, \"who are you?\""),
        ("q8", "What does HTTPS use to solve that? (2g)\n  a) a longer secret number   b) a certificate   c) a firewall", "b", "2g: what ties a name to a key?"),
    ],
    "E5_rsa_keys/answers.txt": [
        ("q1", "Which of these is a prime number?\n  a) 21   b) 23   c) 25   d) 27", "b", "Which one can only be divided by 1 and by itself?"),
        ("q2", f"Make your own key pair. Take p = {P} and q = {Q}. What is n?", str(N), "The recipe, step 2: p x q."),
        ("q3", "What is phi?", str(PHI), "The recipe, step 3: (p - 1) x (q - 1)."),
        ("q4", "You want e = 2. Does that work?\n  a) yes   b) no: 2 divides phi too", "b", "The recipe, step 4: e and phi may not share a divisor (except 1)."),
        ("q5", f"Take e = {KEY_E}. What is d?", str(D), f"The recipe, step 5: is phi + 1 in the table of {KEY_E}? If not, try 2 x phi + 1."),
        ("q6", "Check it: what is e x d mod phi?", "1", "If it isn't 1, then d isn't right yet."),
        ("q7", "Which numbers do you give to everybody?\n  a) n and e   b) n and d   c) p and q", "a", "The public key."),
        ("q8", "Which of these must stay secret?\n  a) only d   b) d, p, q and phi   c) n and e", "b", "What would somebody need to calculate d themselves?"),
        ("q9", "A website sends you its public key over an open line. Is that a problem for secrecy?\n  a) yes: now everybody can read your messages   b) no: that key only locks, it doesn't unlock", "b", "The idea, part 1: the open padlock."),
    ],
    "E6_rsa_use_and_break/answers.txt": [
        ("q1", f"Encrypt the number 7 with your public key from E5 (e = {KEY_E}, n = {N}).", str(pow(7, KEY_E, N)), f"7^{KEY_E} mod {N}."),
        ("q2", f"Somebody sends you {pow(9, KEY_E, N)}. Decrypt it with your private key (d = {D}, n = {N}). Use the spreadsheet or the workbench.", str(pow(pow(9, KEY_E, N), D, N)), power_hint(pow(9, KEY_E, N), D, N)),
        ("q3", f"Now you're the attacker. Somebody's public key is e = {BREAK_E}, n = {BREAK_N}. Which two primes make {BREAK_N}? Write the smaller one.", str(BREAK_P), "Try to divide it by 2, 3, 5, 7, 11, ..."),
        ("q4", "And the bigger one?", str(BREAK_Q), f"{BREAK_N} divided by your answer to q3."),
        ("q5", "So what is their phi?", str((BREAK_P - 1) * (BREAK_Q - 1)), "The recipe from E5, step 3."),
        ("q6", "And their private key d?", str(BREAK_D), f"The recipe from E5, step 5: go through k x phi + 1 until {BREAK_E} divides it."),
        ("q7", f"They received the secret number {pow(BREAK_M, BREAK_E, BREAK_N)}. What was the message?", str(BREAK_M), f"{pow(BREAK_M, BREAK_E, BREAK_N)} to the power d, on their clock of {BREAK_N}."),
        ("q8", "Factor 1000036000099 with the workbench. What is the smaller prime?", str(lab.smallest_factor(1000036000099)[0]), "py by_hand.py factor 1000036000099"),
        ("q9", "What keeps a real RSA key safe?\n  a) nobody knows the method   b) nobody can factor a number of 617 digits in a useful time   c) the public key is kept secret", "b", "The idea, part 3."),
        ("q10", "The message is only \"yes\" or \"no\", and it's encrypted with plain RSA, exactly as you did here. Why isn't that secret?\n  a) short words can't be encrypted   b) anybody can encrypt \"yes\" and \"no\" with the public key, and compare", "b", "The idea, part 4."),
    ],
    "E7_shuffles_and_keys/answers.txt": [
        ("q1", "Shuffle the letters of WATER with the table 5 3 1 2 4.", lab.pick("water", (5, 3, 1, 2, 4)), "The first new letter is the 5th old one."),
        ("q2", f"Your key is {KEY}. What is it after the shuffle P10?", b(KEYS["p10"]), "P10 is 3 5 2 7 4 10 1 9 8 6: the first new bit is the 3rd bit of the key."),
        ("q3", "Cut it into two halves of 5, and turn each half 1 place to the left. Write all 10 bits.", b(KEYS["turn1"]), "Turning left: the first bit of each half goes to the end of that half."),
        ("q4", "Use the shuffle P8 on that. What is the first round key, K1? (8 bits.)", b(KEYS["k1"]), "P8 is 6 3 7 4 8 5 10 9. It leaves out places 1 and 2."),
        ("q5", "Go back to your answer to q3, and turn each half 2 more places to the left. Write all 10 bits.", b(KEYS["turn2"]), "Start from q3, not from q4."),
        ("q6", "Use P8 again. What is the second round key, K2?", b(KEYS["k2"]), "P8 on your answer to q5."),
        ("q7", "Does a shuffle alone hide a message well?\n  a) yes   b) no: the same bits (or letters) are all still there", "b", "WATER: could a friend guess it from the shuffled letters?"),
        ("q8", "Why does every round get its own key?\n  a) so that the rounds don't all do the same thing   b) so that the key becomes longer and harder to guess   c) because computers like it", "a", "How many real, different keys are there still? As many as the first key has."),
    ],
    "E8_two_rounds/worksheet.txt": [
        ("ip", f"Encrypt the block {BLOCK} with your round keys from E7: K1 = {KEYS['k1']} and K2 = {KEYS['k2']}.\nFix the first wrong step first: the ones after it are built on it.\nThe block after the first shuffle IP (8 bits):", b(STEPS["ip"]), "IP is 2 6 3 1 4 8 5 7."),
        ("r1_ep", "ROUND 1. The right half (the last 4 bits of ip), stretched to 8 bits with EP:", b(ONE["ep"]), "EP is 4 1 2 3 2 3 4 1, and it uses only the right half."),
        ("r1_xor", "r1_ep XOR K1:", b(ONE["mixed"]), "1 where they differ (E3)."),
        ("r1_s0", "The first 4 bits of r1_xor through the box S0 (2 bits):", b(ONE["s0"]), "Row: bits 1 and 4. Column: bits 2 and 3."),
        ("r1_s1", "The last 4 bits of r1_xor through the box S1 (2 bits):", b(ONE["s1"]), "Row: bits 1 and 4 of these four. Column: bits 2 and 3."),
        ("r1_p4", "S0's 2 bits and S1's 2 bits next to each other, shuffled with P4:", b(ONE["p4"]), "P4 is 2 4 3 1."),
        ("r1_left", "The left half (the first 4 bits of ip) XOR r1_p4:", b(ONE["new"]), "This is the new left half. The right half doesn't change."),
        ("swap", "The halves trade places. Write all 8 bits: first the old right half, then r1_left:", b(STEPS["swapped"]), "The right half of ip goes first now."),
        ("r2_ep", "ROUND 2. The new right half (the last 4 bits of swap) through EP:", b(TWO["ep"]), "The new right half is r1_left."),
        ("r2_xor", "r2_ep XOR K2:", b(TWO["mixed"]), "This round uses K2."),
        ("r2_s0", "The first 4 bits through S0:", b(TWO["s0"]), "Row: bits 1 and 4. Column: bits 2 and 3."),
        ("r2_s1", "The last 4 bits through S1:", b(TWO["s1"]), "Row: bits 1 and 4. Column: bits 2 and 3."),
        ("r2_p4", "S0 and S1 next to each other, through P4:", b(TWO["p4"]), "P4 is 2 4 3 1."),
        ("r2_left", "The left half (the first 4 bits of swap) XOR r2_p4:", b(TWO["new"]), "The left half of swap is the old right half of ip."),
        ("out", "No trade this time. r2_left, then the right half of swap, through the last shuffle IP-1:", b(STEPS["out"]), "IP-1 is 4 1 3 5 7 2 8 6."),
        ("q1", "How do you decrypt?\n  a) with another set of boxes   b) the same steps, but K2 first and then K1   c) you can't", "b", "The idea, part 3."),
    ],
    "E9_why_des_died/answers.txt": [
        ("q1", "How many different keys does a key of 10 bits give?", str(2**10), "Every extra bit doubles it: 2, 4, 8, ... ten times."),
        ("q2", f"Try them all: {BLOCK} became {STEPS['out']}. How many keys fit? (Use sdes-break.)", str(len(FOUND)), f"py by_hand.py sdes-break {BLOCK} {STEPS['out']}"),
        ("q3", f"The same key also turned {SECOND_BLOCK} into {lab.sdes(SECOND_BLOCK, KEY)}. Which key fits both pairs?", b(KEY), "Run sdes-break on the second pair too. Which key is in both lists?"),
        ("q4", "How many bits does a DES key have?", "56", "The idea, part 2."),
        ("q5", "A key gets ONE bit longer. How much more work is it to try all keys?\n  a) a little more   b) twice as much   c) ten times as much", "b", "Every key you had, once with a 0 and once with a 1 behind it."),
        ("q6", "In which year did a machine find a DES key in less than three days?\n  a) 1977   b) 1998   c) 2016", "b", "The idea, part 2."),
        ("q7", "Which one replaced DES, and is used almost everywhere today?", "AES", "The idea, part 3: three letters."),
        ("q8", "What is the smallest key that AES can have, in bits?", "128", "128, 192 or 256."),
        ("q9", "A company writes: \"we use our own secret encryption method, much better than AES\". What do you think?\n  a) great: nobody knows how it works   b) worrying: nobody outside had a chance to find its mistakes", "b", "The idea, part 4."),
    ],
    "E10_blocks_and_patterns/answers.txt": [
        ("q1", "Run the picture command. How many different blocks does the picture have after each block was encrypted by itself?", str(different(lab.each_block_alone(PICTURE))), "The number is printed next to each picture."),
        ("q2", "And how many after each block was mixed with the one before it?", str(different(lab.chained(PICTURE))), "The number next to the third picture."),
        ("q3", "Can you still see what the second picture is, without the key?\n  a) yes   b) no", "a", "Look at the shape."),
        ("q4", "Which name belongs to \"every block by itself\"?\n  a) ECB   b) CBC   c) AES", "a", "The idea, part 1."),
        ("q5", "A form always starts with the same text. With ECB, what does somebody see who has 100 encrypted forms?\n  a) 100 different starts   b) that they all start the same   c) the text itself", "b", "The same block with the same key gives the same result."),
        ("q6", "How many people do you need in a room, before two of them probably share a birthday?\n  a) 23   b) 183   c) 365", "a", "The idea, part 3."),
        ("q7", "In CBC, two encrypted blocks turn out to be the same. What does an attacker learn?\n  a) nothing   b) the key   c) how the two original blocks differ", "c", "The idea, part 3: a collision."),
        ("q8", "3DES has a long key. Why was it still dropped after 2016?\n  a) its blocks of 64 bits are too small for so much traffic   b) its key was guessed   c) it was too fast", "a", "The idea, part 3: SWEET32."),
        ("q9", "How big is a block in AES, in bits?", "128", "The idea, part 4. It's more than 64."),
    ],
}


# ---------- the assessment ----------
def calculations(clock, start, a, b_, p, q, e, message, broken_n, broken_e, key, block, word, places, number, small_clock) -> list:
    n, phi = p * q, (p - 1) * (q - 1)
    d = lab.private_key(e, phi)[0]
    bp = lab.smallest_factor(broken_n)[0]
    bq = broken_n // bp
    bphi = (bp - 1) * (bq - 1)
    steps = lab.sdes_steps(block, key)
    keys, one = steps["keys"], steps["round1"]
    secret = pow(message, e, n)
    return [
        ("c1", f"What is {number} mod {small_clock}?", str(number % small_clock), "E1: the remainder after taking away whole clocks."),
        ("c2", f"\"{lab.shift(word, places)}\" was made by moving every letter {places} places forward. What was the word?", word, "E2: move every letter back."),
        ("c3", f"Diffie-Hellman, clock {clock}, start number {start}. Your secret is {a}. What do you send?", str(pow(start, a, clock)), "E4: the start number to the power of your secret."),
        ("c4", f"The other side sends {pow(start, b_, clock)}. What is the shared secret?", str(pow(start, a * b_, clock)), "E4: their number to the power of your secret."),
        ("c5", f"RSA with p = {p}, q = {q}, e = {e}. What is n?", str(n), "E5: the recipe, step 2."),
        ("c6", "What is phi?", str(phi), "E5: the recipe, step 3."),
        ("c7", "What is d?", str(d), "E5: the recipe, step 5."),
        ("c8", f"Encrypt the number {message} with this public key.", str(secret), "E6: the message to the power e, on the clock of n."),
        ("c9", f"Somebody else's public key is e = {broken_e}, n = {broken_n}. Break it: what is their phi?", str(bphi), "E6: find the two primes first."),
        ("c10", "And their private key d?", str(lab.private_key(broken_e, bphi)[0]), "E6: with phi, it's the recipe from E5 again."),
        ("c11", f"Simplified DES. The key is {key}. What is the first round key K1? (The tables are in tables.txt.)", b(keys["k1"]), "E7: P10, turn each half 1 place, P8."),
        ("c12", f"The block is {steps['ip']} after IP. Round 1: what comes out of EP?", b(one["ep"]), "E8: only the right half goes in."),
        ("c13", "What is that XOR K1?", b(one["mixed"]), "E3: 1 where they differ."),
        ("c14", "What do the boxes S0 and S1 give? Write the 4 bits next to each other.", b(one["s0"] + one["s1"]), "E8: row from bits 1 and 4, column from bits 2 and 3."),
        ("c15", "What is the new left half at the end of round 1?", b(one["new"]), "E8: P4 on the last answer, then XOR with the left half."),
    ]


FILES["E11_assessment/calc_a.txt"] = calculations(19, 2, 5, 8, 3, 17, 3, 7, 91, 5, "0011011010", "01010110", "planet", 6, 95, 13)
FILES["E11_assessment/calc_b.txt"] = calculations(17, 3, 6, 7, 3, 23, 3, 5, 65, 5, "0010100001", "11010101", "basket", 8, 87, 11)
FILES["E11_assessment/quiz_a.txt"] = [
    ("q1", "Which of these can be turned back by anybody, without a key?\n  a) encryption   b) a hash   c) encoding", "c", "3f: three things that look alike."),
    ("q2", "Why is a shift cipher so easy to break?\n  a) there are only 25 keys   b) the letters are too short   c) it uses numbers", "a", "E2: how many shifts are there?"),
    ("q3", "What gives a letter-swapping cipher away, even with a huge number of keys?\n  a) the spaces   b) how often each letter appears   c) capital letters", "b", "E2: what stays the same after the swap?"),
    ("q4", "You XOR a message with a key, and then again with the same key. What do you get?\n  a) the message   b) the key   c) only zeros", "a", "E3: what does XOR twice do?"),
    ("q5", "Two messages were encrypted by XOR with the same one-time pad. What is the problem?\n  a) none: it's a one-time pad   b) XOR of the two shows how the messages differ, and the key is no longer safe   c) the messages get longer", "b", "E3: why is it called ONE-time?"),
    ("q6", "What do two people have after Diffie-Hellman?\n  a) a shared secret that they never sent   b) each other's secret number   c) proof of who the other is", "a", "E4: what is it for, and what isn't it for?"),
    ("q7", "Somebody wants to send you a secret with RSA. Which key do they use?\n  a) your private key   b) your public key   c) their own private key", "b", "E5: the open padlock."),
    ("q8", "An attacker finds p and q of your key. What can they do?\n  a) nothing: d is still secret   b) calculate d, and read everything sent to you   c) only change your public key", "b", "E6: what did you do with p and q?"),
    ("q9", "In 2015, FREAK broke RSA keys of 512 bits on the web. Why did those still exist?\n  a) old rules had asked for weak keys, and nobody had switched them off   b) RSA was new   c) longer keys were impossible", "a", "E6: export keys."),
    ("q10", "What is a round key?\n  a) a second password   b) a piece made out of the main key, for one round   c) a key that's used once and thrown away", "b", "E7: where did K1 and K2 come from?"),
    ("q11", "What do the boxes (S0, S1) add that shuffles and XOR alone don't?\n  a) speed   b) a replacement that can't be undone with simple arithmetic   c) a longer block", "b", "E8: the idea, part 2."),
    ("q12", "Which one is the reason that DES isn't used any more?\n  a) somebody published how it works   b) its key of 56 bits can be found by trying them all   c) it needs special paper", "b", "E9: how long is the key?"),
    ("q13", "A key gets 10 bits longer. How much more work is it to try all keys?\n  a) 10 times   b) 20 times   c) about 1000 times", "c", "E9: double it ten times."),
    ("q14", "An encrypted picture still shows the shape of the original. What went wrong?\n  a) the key was too short   b) every block was encrypted by itself (ECB)   c) the picture was too big", "b", "E10: the padlock."),
    ("q15", "You need to protect real customer data. What do you use?\n  a) your own version of RSA with bigger primes   b) a well-known, tested library or program   c) simplified DES, twice", "b", "E9: never make your own."),
]
FILES["E11_assessment/quiz_b.txt"] = [
    ("q1", "A colleague says: \"it's safe, it's in Base64\". What do you answer?\n  a) right, nobody can read that   b) that's encoding: anybody can turn it back   c) only if the text is long", "b", "3f: which key was used?"),
    ("q2", "A shift cipher is a clock. How many hours does it have?\n  a) 12   b) 25   c) 26", "c", "E2: how many letters are there?"),
    ("q3", "In a long English text where every letter was swapped, the letter q is the most common. What is q, most likely?\n  a) q   b) e   c) z", "b", "E2: which letter is the most common in English?"),
    ("q4", "You know a letter, and its encrypted version. It was made by XOR. What can you calculate?\n  a) nothing   b) the key for that letter   c) the next letter", "b", "E3: known XOR encrypted."),
    ("q5", "Which key is right for a one-time pad?\n  a) a sentence from a famous book   b) random, as long as the message, never used before   c) a strong password, repeated", "b", "E3: the four rules."),
    ("q6", "Somebody listened to a whole Diffie-Hellman exchange with real, big numbers. What can they do?\n  a) calculate the secret in a minute   b) nothing useful: finding a secret number from what was sent takes far too long   c) read the messages after a day", "b", "E4: easy one way, very hard the other way."),
    ("q7", "Your public key is on your website. Who can read a message that was encrypted with it?\n  a) everybody who visits the website   b) only you, with your private key   c) the person who wrote the website", "b", "E5: which key unlocks?"),
    ("q8", "What is the hard problem behind RSA?\n  a) multiplying two big primes   b) finding the two primes, when you only have the product   c) keeping n secret", "b", "E6: what did you have to do to break a key?"),
    ("q9", "Why is a real RSA key at least 2048 bits long today?\n  a) to look professional   b) because shorter numbers have been factored, and computers keep getting faster   c) because of the size of a page", "b", "E6: the part about real keys."),
    ("q10", "You shuffle the bits of a block, without any key. What is it good for?\n  a) it's a safe encryption by itself   b) it spreads the bits around, so the next step mixes them better   c) nothing at all", "b", "E7: what does a shuffle do, and what doesn't it do?"),
    ("q11", "In a round, only one half changes. Why does simplified DES need at least two rounds?\n  a) otherwise one half would leave the machine unencrypted   b) to use up the time   c) because the key has two digits", "a", "E8: which half stayed the same?"),
    ("q12", "Which machine or method ended DES?\n  a) a virus   b) a computer from 1998 that simply tried all the keys   c) a stolen key", "b", "E9: Deep Crack."),
    ("q13", "Which key is the hardest to guess by trying?\n  a) 56 bits   b) 64 bits   c) 128 bits", "c", "E9: every bit doubles the work."),
    ("q14", "What does CBC do before it encrypts a block?\n  a) it mixes the block with the encrypted one before it   b) it throws away every second block   c) it asks for a new password", "a", "E10: the chain."),
    ("q15", "After a lot of traffic, two blocks of 64 bits come out the same. What is that called?\n  a) a collision   b) a certificate   c) a round", "a", "E10: the birthday problem."),
]



def mix(question: tuple, seed: str) -> tuple:
    """Put the choices in another (fixed) order, so that the right letter doesn't follow a habit of the writer."""
    key, text, answer, hint = question
    head, _, choices = text.partition("\n  a) ")
    options = re.split(r"   [b-d]\) ", choices)
    right = options[ord(answer) - ord("a")]
    random.Random(f"{seed} {key}").shuffle(options)
    line = "   ".join(f"{chr(ord('a') + n)}) {option}" for n, option in enumerate(options))
    return key, f"{head}\n  {line}", chr(ord("a") + options.index(right)), hint


for version in ("quiz_a", "quiz_b"):
    rel = f"E11_assessment/{version}.txt"
    FILES[rel] = [mix(question, version) for question in FILES[rel]]

NOTE = "# Made up for this lesson. "


def rows_of(box) -> str:
    return "\n".join(f"  row {n:02b}    " + "    ".join(f"{value:02b}" for value in row) for n, row in enumerate(box))


TABLES = f"""\
{NOTE}The tables of simplified DES. A place is counted from 1, on the left.

SHUFFLES: the new row takes the old bits at these places.

  P10    {' '.join(map(str, lab.P10))}     (10 bits in, 10 out)
  P8     {' '.join(map(str, lab.P8))}         (10 bits in, 8 out)
  IP     {' '.join(map(str, lab.IP))}          (8 in, 8 out)
  EP     {' '.join(map(str, lab.EP))}          (4 in, 8 out: every bit is used twice)
  P4     {' '.join(map(str, lab.P4))}                  (4 in, 4 out)
  IP-1   {' '.join(map(str, lab.IP_BACK))}          (8 in, 8 out: it undoes IP)

BOXES: 4 bits in, 2 bits out. Row: bits 1 and 4. Column: bits 2 and 3.

  S0        00    01    10    11
{rows_of(lab.S0)}

  S1        00    01    10    11
{rows_of(lab.S1)}
"""

SHARED = {
    "E2_caesar/note.txt": lab.shift(SHIFT_NOTE, SHIFT_BY) + "\n",
    "E2_caesar/message.txt": lab.shift(LONG_TEXT, LONG_BY),
    "E8_two_rounds/tables.txt": TABLES,
    "E11_assessment/tables.txt": TABLES,
}


def main() -> None:
    counts = sorted(lab.letter_counts(LONG_TEXT).values(), reverse=True)
    assert lab.letter_counts(LONG_TEXT)["e"] == counts[0] > counts[1], "e must be the most common letter in E2's message"
    for rel, questions in FILES.items():
        for root, is_reference in ((COURSE, False), (SOL, True)):
            write(root, f"{C}/{rel}", answers_file(rel.split("_")[0], questions, reference=is_reference))
    for rel, text in SHARED.items():
        for root in (COURSE, SOL):
            write(root, f"{C}/{rel}", text)
    print(f"wrote {len(FILES)} question files and {len(SHARED)} practice files into {COURSE} and {SOL}")


if __name__ == "__main__":
    main()
