"""Generate course3-securityFoundations' question files and practice files into BOTH repos (deterministic).

    python tools/gen_course3.py ../MiloCyberCourse

Same format as gen_course01.py. Every company, person, log and message in here is made up: names end in .example, and the public
addresses are from the ranges reserved for documentation. The codes and hashes come from the course's own crypto_lab.py.
Re-running it overwrites these files, so run it only on upstream, never on a learner's fork.
"""
import importlib.util
import sys
from pathlib import Path

from gen_course01 import SOL, answers_file, write

COURSE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else SOL.parent / "MiloCyberCourse"
C = "courses/course3-securityFoundations"
LAB = COURSE / C / "crypto_lab.py"
spec = importlib.util.spec_from_file_location("crypto_lab", LAB)
lab = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(lab)

CIA = "  a) confidentiality   b) integrity   c) availability"
VERDICT = "  a) looks fine   b) phishing"
PHASE = "  a) prepare   b) detect   c) contain   d) remove the cause   e) recover   f) learn"
WHO = "(criminals / insider / activists / state / bored)"
JOB = "  a) prevents   b) detects   c) helps you recover"

FILES = {
    "3a_what_we_protect/answers.txt": [
        ("q1", f"A customer list is posted on a public forum. Which part of CIA is broken?\n{CIA}", "a", "The idea, part 2: who could read it?"),
        ("q2", f"A webshop is flooded with requests, and no customer can open it. Which part?\n{CIA}", "c", "The idea, part 2: can the people who need it use it?"),
        ("q3", f"Somebody changes the bank account number on an invoice before it's paid. Which part?\n{CIA}", "b", "The idea, part 2: is the data still right?"),
        ("q4", f"A water pipe breaks above the server room, and the file server is off for two days. Which part?\n{CIA}", "c", "The idea, part 2. It doesn't have to be an attack."),
        ("q5", "Ransomware locks all files, and the attacker also threatens to publish them. Which TWO parts of CIA suffer most?\n  a) confidentiality and availability   b) only integrity   c) only availability", "a", "Two harms: you can't use your files, and strangers can read them."),
        ("q6", "Which one is an asset?\n  a) a burglar   b) an unlocked window   c) the list of customers   d) the chance of rain", "c", "The idea, part 1: something worth protecting."),
        ("q7", "For which of these does availability matter most?\n  a) an old holiday photo   b) the emergency phone line of a hospital   c) a public press release from 2015", "b", "Ask for each one: what if it's gone for an hour?"),
    ],
    "3b_risk/answers.txt": [
        ("q1", "\"A thief who steals laptops from cars.\" What is that?\n  a) an asset   b) a threat   c) a vulnerability   d) a risk", "b", "The idea, part 1: who or what could cause harm?"),
        ("q2", "\"The laptop's disk isn't encrypted.\" What is that?\n  a) an asset   b) a threat   c) a vulnerability   d) an exploit", "c", "The idea, part 1: a weak spot."),
        ("q3", "A small program that uses a known hole in an old web server to get in. What is that?\n  a) an exploit   b) an asset   c) a control   d) a risk", "a", "The idea, part 1: the tool or trick that uses the weak spot."),
        ("q4", "Open risks.csv. Which risk has the highest score (likelihood x impact)? Write its id, like r1.", "r4", "Multiply the two numbers in each row, then compare. The Try it section shows how to do that in Excel."),
        ("q5", "And which one comes second? Write its id.", "r2", "Sort the scores from high to low."),
        ("q6", "Risk r5 has the biggest impact of all. Why isn't it at the top?\n  a) impact doesn't count   b) it's a mistake in the file   c) it's very unlikely", "c", "The idea, part 2: a risk needs both."),
        ("q7", "The office moves its backups to another city, because of the fire risk. The chance of a fire stays the same. What gets smaller?\n  a) the impact   b) the likelihood   c) nothing", "a", "What would a fire cost them now?"),
        ("q8", "A company buys insurance against theft. What did it do with the risk?\n  a) reduced it   b) transferred it   c) accepted it   d) avoided it", "b", "The idea, part 3: somebody else carries (part of) the cost."),
    ],
    "3o_who_attacks/answers.txt": [
        ("q1", f"Read cases.txt. Who was it in case 1, most likely?\n  {WHO}", "criminals | criminal", "The idea, part 1: what did they want?"),
        ("q2", f"And in case 2?\n  {WHO}", "activists | activist", "The idea, part 1: what did they want?"),
        ("q3", f"And in case 3?\n  {WHO}", "state | states | a state", "The idea, part 1: look at the patience, and at what they did NOT do."),
        ("q4", f"And in case 4?\n  {WHO}", "bored | bored person | bored people", "The idea, part 1: who made the tool, and why was it used?"),
        ("q5", f"And in case 5?\n  {WHO}", "insider | insiders | an insider", "The idea, part 4: the first question. Did it use access that somebody had?"),
        ("q6", "Case 6 was an insider too. On purpose or by mistake? (purpose or mistake)", "mistake | by mistake", "The idea, part 1: there are two rows for insiders."),
        ("q7", "Why didn't the firewall stop case 5?\n  a) it was too old   b) Lena was already inside, with rights of her own   c) firewalls don't work at night", "b", "The idea, part 1: look at the picture. On which side is each of them?"),
        ("q8", "A shop with four employees has money for one thing this year. What stops the most attacks?\n  a) equipment that finds spies of a foreign state   b) updates, a different password for each account, and a tested backup   c) taking the shop's name off the building", "b", "The idea, part 3: most attacks are on everybody, and look for something easy."),
        ("q9", "After a break-in your boss wants to write: \"Country X attacked us.\" You only know the address that the login came from. What do you say?\n  a) fine, the address proves it   b) let's write what we saw, and that we don't know who it was   c) let's write nothing at all", "b", "The idea, part 4: what can be false or borrowed?"),
    ],
    "3c_controls/answers.txt": [
        ("q1", f"A lock on the door. Its main job:\n{JOB}", "a", "The idea, part 1: before, during or after?"),
        ("q2", f"An alarm that goes off when a door opens at night. Its main job:\n{JOB}", "b", "The idea, part 1: it doesn't stop anybody. What does it do?"),
        ("q3", f"A copy of all files on another disk. Its main job:\n{JOB}", "c", "The idea, part 1: when is it useful?"),
        ("q4", f"A list of all logins that somebody checks every morning. Its main job:\n{JOB}", "b", "The idea, part 1: it shows what happened."),
        ("q5", "Read office.txt. Which port is open to the whole internet, although only the staff use it? Write the number.", "3389", "Look for the line that says who uses it, and compare it with who can reach it."),
        ("q6", "Still in office.txt: which program should be removed, because nobody uses it anymore? Write its name.", "old photo gallery | photo gallery | the old photo gallery", "Look at the last column."),
        ("q7", "What does removing it do?\n  a) it makes the attack surface smaller   b) it makes the backups better   c) nothing, since nobody used it", "a", "The idea, part 2: nobody uses it, but an attacker still can."),
        ("q8", "An old machine can't be updated anymore, and the factory can't do without it. What is a good mitigation?\n  a) ignore it   b) put it on its own network, where hardly anything can reach it   c) write its password on it", "b", "You can't remove the weak spot, so make it harder to reach (2c)."),
    ],
    "3d_layers/answers.txt": [
        ("q1", "Read access.txt. Who has admin rights without needing them for the job? Write the first name.", "leo", "Compare the column 'can do' with the column 'job'."),
        ("q2", "Whose account should have been switched off? Write the first name.", "sara", "Read the notes."),
        ("q3", "Which program has more rights than it needs? Write its name.", "newsletter tool | the newsletter tool | newsletter", "Programs have accounts too. What does each one do, and what can it do?"),
        ("q4", "Malware runs on the PC of someone with a normal account. What can it do?\n  a) everything on the network   b) nothing at all   c) what that person can do", "c", "0e: a program gets the rights of whoever starts it."),
        ("q5", "\"Defense in depth\" means:\n  a) one very strong lock   b) several different layers, so that one failure isn't a disaster   c) a server in the basement", "b", "The idea, part 2."),
        ("q6", "A bad attachment gets past the mail filter. Which layer could still stop it?\n  a) none: it's too late   b) only a new mail filter   c) the person who doesn't open it, or a normal account that can't install it", "c", "The idea, part 2: look at the next layers in the picture."),
        ("q7", "Two locks on one door, and both open with the same key. Is that good defense in depth?\n  a) no: one stolen key opens both   b) yes: two is more than one", "a", "Layers should fail for different reasons."),
    ],
    "3e_who_are_you/answers.txt": [
        ("q1", "You type your password to open your laptop. Authentication or authorization?", "authentication", "The idea, part 1: does it ask who you are, or what you may do?"),
        ("q2", "You're logged in, but you can't open the folder Salaries. Authentication or authorization?", "authorization", "The idea, part 1: the computer knows who you are already."),
        ("q3", "At the airport: which one is showing your passport?\n  a) authentication   b) authorization", "a", "It proves who you are."),
        ("q4", "And which one is the boarding pass, which lets you onto one flight?\n  a) authentication   b) authorization", "b", "It says what you may do."),
        ("q5", "Which HTTP status code fits \"I know who you are, but you may not see this\"?\n  a) 401   b) 403   c) 404   d) 500", "b", "The idea, part 2: 401 is about who, 403 is about may."),
        ("q6", "Read roles.txt. May Kim change an invoice? (yes or no)", "no", "First find Kim's role, then what that role may do."),
        ("q7", "Still in roles.txt: Omar moves from Sales to Finance. What is the right change?\n  a) give Omar the role Finance as well   b) give Omar a new account   c) give Omar the role Finance, and take Sales away", "c", "Least privilege (3d): only what the job needs now."),
        ("q8", "On a website you see your order at  /order/1001 . You change the address to  /order/1002  and see somebody else's order. What did the website forget?\n  a) authentication   b) encryption   c) authorization", "c", "It knows who you are. What didn't it check?"),
    ],
    "3f_encode_hash_encrypt/answers.txt": [
        ("q1", "Decode the first code in codes.txt. What is the code word?", "lighthouse", "py crypto_lab.py decode, then the code. Copy it with the = at the end."),
        ("q2", "Decrypt the second code in codes.txt. The key is  harbor . What is the code word?", "sandcastle", "py crypto_lab.py decrypt, then the code, then the key."),
        ("q3", "One of the three reports was changed after it was published. Compare their hashes with published.txt. Which one was changed? (a, b or c)", "c", "Get-FileHash for each file. Compare the first few characters; capitals don't matter."),
        ("q4", "Which one needs a key to read it again?\n  a) encoding   b) hashing   c) encryption", "c", "The idea: the table."),
        ("q5", "Which one can't be turned back, not even by the person who made it?\n  a) encoding   b) hashing   c) encryption", "b", "The idea, part 2."),
        ("q6", "\"Our passwords are safe: we store them in Base64.\" What do you say?\n  a) not safe: anybody can decode it, no key needed   b) safe, nobody can read that   c) safe, if the text is long", "a", "The idea, part 1: encoding isn't a secret."),
        ("q7", "You change one letter in a large file. What happens to its hash?\n  a) nothing   b) one character changes   c) it becomes completely different", "c", "Try it: hash hello and hash Hello."),
        ("q8", "You want to send a contract, and nobody else may read it. What do you use?\n  a) encoding   b) hashing   c) encryption", "c", "Confidentiality, and the other person has to read it."),
        ("q9", "Which part of CIA does comparing a hash check?\n" + CIA, "b", "3a: is it still the right data?"),
    ],
    "3g_passwords/answers.txt": [
        ("q1", "Run  py crypto_lab.py guess . How many of the five passwords are found?", "4 | four", "Count the lines with a password."),
        ("q2", "Whose password isn't found? Write the name.", "ines", "The line that says: not found."),
        ("q3", "Two people have the same hash in stolen.txt. What does that tell a thief?\n  a) nothing   b) they have the same password   c) one of the hashes is broken", "b", "The same text always gives the same hash (3f)."),
        ("q4", "What makes those two hashes different, even with the same password?\n  a) a salt   b) a longer username   c) Base64", "a", "The idea, part 1."),
        ("q5", "Why should hashing a password be slow?\n  a) it isn't: that's a mistake   b) so that the server can rest   c) you notice nothing, but someone who tries billions of guesses does", "c", "The idea, part 1."),
        ("q6", "Which of these is MFA (two different kinds of proof)?\n  a) a password and a PIN   b) a password and a code from an app on your phone   c) two passwords", "b", "The idea, part 3: know, have, are."),
        ("q7", "Your phone suddenly asks \"Do you want to log in?\", and you aren't logging in. What do you do?\n  a) approve it, so it stops   b) ignore it and forget it   c) deny it, change that password, and report it", "c", "Somebody already has your password."),
        ("q8", "What is the best way to have a different, long password for every site?\n  a) a password manager   b) one good password with the site's name after it   c) a note on the desk", "a", "The idea, part 2."),
        ("q9", "A website emails you your own old password when you click \"forgot password\". What does that prove?\n  a) it stores passwords so that they can be read back   b) it's very helpful   c) it uses a salt", "a", "A hash can't be turned back. So how did they do it?"),
    ],
    "3h_phishing/answers.txt": [
        ("m1", f"Read inbox.txt. Message 1:\n{VERDICT}", "b", "Read the domain from the right (2d)."),
        ("m2", f"Message 2:\n{VERDICT}", "a", "Does it ask for anything? Does the domain fit?"),
        ("m3", f"Message 3:\n{VERDICT}", "b", "Who is it really from, and what is it in a hurry for?"),
        ("m4", f"Message 4:\n{VERDICT}", "b", "Look at the full name of the attachment (0b)."),
        ("m5", f"Message 5:\n{VERDICT}", "a", "Which domain sent it, and where does the link go?"),
        ("q6", "In message 1, which domain does the link really go to? Write only the registered name (like example.org).", "secure-login.example", "2d: the last two parts before the first single slash."),
        ("q7", "Which trick does message 3 use most?\n  a) a prize   b) authority and hurry: the boss needs it now   c) a broken attachment", "b", "The idea, part 1."),
        ("q8", "What is the best way to check message 3?\n  a) reply to it and ask   b) call the boss on the number you already know   c) call the number in the message", "b", "Use a way that the sender of the message doesn't control."),
        ("q9", "You clicked, and typed your password. What do you do FIRST?\n  a) tell nobody and hope   b) wait to see if something happens   c) report it right away, and change the password", "c", "Every minute counts, and nobody should be punished for reporting."),
    ],
    "3i_patches_and_backups/answers.txt": [
        ("q1", "Read updates.txt. Which update goes first? Write its letter.", "c", "Which hole is being used by attackers right now, on a machine they can reach?"),
        ("q2", "Which one can wait the longest? Write its letter.", "d", "Does it fix a security hole at all?"),
        ("q3", "Why do many attacks come right AFTER an update is published?\n  a) the update shows attackers where the hole is, and many people wait   b) updates contain viruses   c) that's a coincidence", "a", "The idea, part 1."),
        ("q4", "The 3-2-1 rule: how many copies should be somewhere else (another building, or the cloud)?", "1 | one | at least 1 | at least one", "3 copies, 2 kinds of storage, and ..."),
        ("q5", "The backup disk is always plugged in. Ransomware hits the PC. What happens to the backup?\n  a) nothing: it's a backup   b) it will probably be encrypted too   c) it becomes faster", "b", "The PC can write to it, so the malware can too."),
        ("q6", "You delete a photo by accident. Your folder syncs to the cloud right away. Is the synced copy a real backup?\n  a) yes, always   b) no: the deletion is synced too, unless the service keeps old versions", "b", "The idea, part 2."),
        ("q7", "How do you know that a backup works?\n  a) the program says 100%   b) the disk is nearly full   c) you restore a file from it, and open it", "c", "The idea, part 2: test it before you need it."),
        ("q8", f"Which part of CIA does a backup protect most?\n{CIA}", "c", "3a: can you still use your files after something went wrong?"),
    ],
    "3j_logs/answers.txt": [
        ("q1", "Read log.txt. At 08:03 a login fails. Is that suspicious?\n  a) yes: call the police   b) not by itself: a few seconds later it works, from the same office PC", "b", "What happens right after it, and from which address?"),
        ("q2", "Which address outside the office tries to log in at night?", "203.0.113.77", "Office addresses start with 10.20.5 in this log."),
        ("q3", "How many logins from that address fail before one works?", "6 | six", "Count the lines with 'login failed' and that address."),
        ("q4", "Whose account did the attacker get into?", "tom", "The first 'login ok' from that address."),
        ("q5", "Which new account did the attacker make, to be able to come back?", "support2", "Look for 'user added'."),
        ("q6", "Which file did they open? Write its name.", "customers.xlsx", "Look for 'file read' at night."),
        ("q7", "What did the attacker do last, and why?\n  a) logged out, to be polite   b) cleared the log, to hide the traces   c) made a backup", "b", "Read the last line."),
        ("q8", "How could you still have the log after that?\n  a) you can't   b) print it every year   c) every line is also sent to another computer right away", "c", "The idea, part 3."),
        ("q9", "Which of these should NOT be in a log?\n  a) the time   b) the password that somebody typed   c) the address it came from", "b", "Who can read the log?"),
    ],
    "3k_incident_response/answers.txt": [
        ("q1", f"Disconnecting an infected laptop from the network. Which step?\n{PHASE}", "c", "The idea, part 1: stop it from spreading."),
        ("q2", f"Writing a list of phone numbers, before anything happens. Which step?\n{PHASE}", "a", "The idea, part 1."),
        ("q3", f"Putting clean files back from the backup. Which step?\n{PHASE}", "e", "The idea, part 1: back to work."),
        ("q4", f"Deleting the attacker's extra account, and installing the missing update. Which step?\n{PHASE}", "d", "The idea, part 1: how did they get in, and how would they come back?"),
        ("q5", f"A meeting two weeks later: what do we change? Which step?\n{PHASE}", "f", "The idea, part 1."),
        ("q6", "Read incident.txt. At what time did Mia report it? (like 09:30)", "09:14 | 9:14", "Look for the line where Mia calls."),
        ("q7", "When was the laptop taken off the network? (like 09:30)", "09:21 | 9:21", "Look for the containment."),
        ("q8", "How many minutes were between the click and the report?", "8 | 8 minutes | eight", "Subtract the two times."),
        ("q9", "Somebody wants to wipe and reinstall the laptop at 09:25. Why is it better to wait?\n  a) it's too much work   b) wiping destroys the traces that show what happened   c) laptops don't like it", "b", "The idea, part 2: evidence."),
        ("q10", "In a timeline you write \"09:06 Mia opened the link\". Why not \"Mia stupidly opened the link\"?\n  a) it's too long   b) a report has facts, and people who get blamed stop reporting", "b", "The idea, part 2."),
    ],
    "3l_law_and_ethics/answers.txt": [
        ("q1", "You see that a shop's website has an old, weak version. May you test whether you can get in, to help them?\n  a) yes, if you mean well   b) yes, if you don't break anything   c) no: not without their written permission", "c", "The idea, part 1: good intentions aren't permission."),
        ("q2", "Read scope.txt. May you test  shop.harborbikes.example ? (yes or no)", "yes", "Look at the list 'in scope'."),
        ("q3", "May you test  mail.harborbikes.example ? (yes or no)", "no", "Another company runs it. Look at 'out of scope'."),
        ("q4", "It's Saturday 14:00. May you test now? (yes or no)", "no", "Look at the hours."),
        ("q5", "During the test you find a file with customers' addresses. What do you do?\n  a) stop there, don't copy it, and tell the contact person   b) download it as proof   c) show it to a friend", "a", "The scope says what to do with personal data."),
        ("q6", "You find a hole in a website by accident, as a normal visitor. What is the right thing to do?\n  a) post it online   b) tell the owner privately, and give them time to fix it   c) ask money first", "b", "The idea, part 3: responsible disclosure."),
        ("q7", "As an administrator you *can* read everybody's email. May you?\n  a) yes: you have the rights   b) only on Fridays   c) only when the job and the rules call for it", "c", "Can isn't may."),
        ("q8", "Where may you practice attacks?\n  a) on your neighbor's Wi-Fi   b) on your own machines, or labs made for it   c) on any site without a password", "b", "The idea, part 2."),
    ],
    "3m_security_review/answers.txt": [
        ("p1", "Read company.txt. Which port should be closed to the internet first? Write the number.", "3389", "3c: who uses it, and who can reach it?"),
        ("p2", "Everybody at the shop is administrator. Which idea does that break?\n  a) integrity   b) least privilege   c) encoding", "b", "3d, part 1."),
        ("p3", "All twelve people log in as \"shop\". What can the log not tell you?\n  a) what time it was   b) which file was opened   c) who did it", "c", "3j: who, what, when, from where."),
        ("p4", "Ransomware hits the webshop computer. What happens to the backup?\n  a) it's safe   b) it's probably lost as well   c) it updates itself", "b", "3i: where is the backup disk?"),
        ("p5", "What is missing in how the shop stores its customers' passwords?\n  a) a salt and slow hashing   b) Base64   c) a longer file name", "a", "3g, part 1."),
        ("p6", "Calculate the scores in company.txt. Which risk is the highest? Write its id, like r1.", "r3", "3b: likelihood x impact."),
        ("p7", "The shop has money for one thing this month. Which one makes the highest risk smaller?\n  a) a new logo   b) a second camera at the front door   c) a new computer with a system that still gets updates", "c", "Look at what the highest risk is about."),
        ("p8", "Read incident-log.txt. At what time did the attacker get in? (like 21:05)", "23:41", "3j: the first login that works, after the failed ones."),
        ("p9", "From which address?", "198.51.100.23", "The same line."),
        ("p10", "It's 23:50, and you're the first to see this log. What do you do FIRST?\n  a) reinstall the computer   b) take the computer off the network, and call the owner   c) wait until Monday   d) write the report", "b", "3k: contain first."),
        ("p11", f"Which part of CIA is broken when the attacker reads customers.csv?\n{CIA}", "a", "3a."),
        ("p12", "Would MFA have stopped this attack?\n  a) no: MFA only helps against viruses   b) most likely: a guessed password alone wouldn't be enough", "b", "3g, part 3."),
    ],
    "3n_assessment/quiz_a.txt": [
        ("q1", f"A colleague can read everybody's salary by mistake. Which part of CIA is broken?\n{CIA}", "a", "3a: who can read it?"),
        ("q2", f"A disk breaks, and there's no copy. Which part?\n{CIA}", "c", "3a: can you still use it?"),
        ("q3", "A web server with a known hole that nobody fixed. The hole is:\n  a) a threat   b) an asset   c) a vulnerability   d) a control", "c", "3b: a weak spot."),
        ("q4", "Risk A: likelihood 2, impact 5. Risk B: likelihood 4, impact 3. Which is higher? (a or b)", "b", "3b: multiply the two numbers."),
        ("q5", f"A smoke detector:\n{JOB}", "b", "3c: it doesn't stop a fire. What does it do?"),
        ("q6", "Which one makes the attack surface smaller?\n  a) removing a program that nobody uses   b) a louder alarm   c) a bigger disk", "a", "3c: fewer ways in."),
        ("q7", "The printer's account can read all documents in the company. What is wrong?\n  a) nothing   b) it has more access than it needs   c) the printer is too old", "b", "3d: least privilege is for programs and devices too."),
        ("q8", "A fingerprint opens your phone. Authentication or authorization?", "authentication", "3e: it proves who you are."),
        ("q9", "c2VjcmV0  is Base64 for \"secret\". Who can read it?\n  a) only the person with the key   b) nobody   c) everybody", "c", "3f: encoding has no key."),
        ("q10", "A download page shows a SHA-256 hash. What is it for?\n  a) to check that your file is exactly the published one   b) to make the download faster   c) to encrypt your file", "a", "3f: a fingerprint of the file."),
        ("q11", "What does a salt do?\n  a) it encrypts the password   b) the same password gets a different hash for each person   c) it makes the password longer to type", "b", "3g: think of the two equal hashes."),
        ("q12", "Which two together are MFA?\n  a) a password and the name of your pet   b) a PIN and a password   c) a password and a security key that you plug in", "c", "3g: two different kinds: know, have, are."),
        ("q13", "\"Your parcel is waiting! Pay 1.99 within 2 hours:  post.example.delivery-fee.example \". Who owns that link?\n  a) post.example   b) delivery-fee.example", "b", "3h: read it from the right."),
        ("q14", "Which backup survives ransomware best?\n  a) a disk that isn't connected   b) a second folder on the same PC   c) a USB disk that's always plugged in", "a", "3i: the PC can't write to it."),
        ("q15", "Forty accounts have one failed login each, all from one address, within a minute. What is it most likely?\n  a) forty people who made a typo   b) one attacker trying one password on many accounts   c) a broken keyboard", "b", "3j: look at the pattern, not at one line."),
        ("q16", "What comes first when a PC is infected?\n  a) the meeting about what we learned   b) restoring files   c) taking it off the network", "c", "3k: contain, then the rest."),
        ("q17", "A friend asks you to \"test\" the Wi-Fi of the café. What do you need first?\n  a) written permission from the café   b) a faster laptop   c) your friend's permission", "a", "3l: only the owner can give permission."),
        ("q18", "nslookup turns a name into ...? (two words)", "ip address | an ip address | the ip address | an address | ip addresses", "2d: what does DNS give you?"),
        ("q19", "A file is called  photo.jpg.exe . What is it?\n  a) a photo   b) a program   c) a folder", "b", "0b: the last extension counts."),
    ],
    "3n_assessment/quiz_b.txt": [
        ("q1", f"A student changes a grade in the school's system. Which part of CIA is broken?\n{CIA}", "b", "3a: is the data still right?"),
        ("q2", f"A website is down on the busiest day of the year. Which part?\n{CIA}", "c", "3a: can people use it?"),
        ("q3", "A group that steals card numbers from webshops is:\n  a) a threat   b) a vulnerability   c) an asset   d) a control", "a", "3b: who could cause harm?"),
        ("q4", "Risk A: likelihood 5, impact 2. Risk B: likelihood 3, impact 3. Which is higher? (a or b)", "a", "3b: multiply the two numbers."),
        ("q5", f"A spare laptop in the cupboard, ready to use:\n{JOB}", "c", "3c: when is it useful?"),
        ("q6", "A server listens on five ports, and only one is needed. What do you do?\n  a) open five more   b) nothing: more is better   c) close the other four", "c", "3c: a smaller attack surface."),
        ("q7", "The firewall fails, but the malware still can't install itself, because the user isn't administrator. What is that called?\n  a) defense in depth   b) phishing   c) availability", "a", "3d: another layer catches it."),
        ("q8", "Your badge opens the front door, but not the server room. Authentication or authorization?", "authorization", "3e: what may you do?"),
        ("q9", "Which one needs the right key to get the text back?\n  a) hashing   b) encryption   c) encoding", "b", "3f: the table."),
        ("q10", "Two files have the same SHA-256 hash. What do you know?\n  a) they have the same name   b) their contents are the same   c) they're both safe", "b", "3f: it says the same, not safe."),
        ("q11", "A shop's stolen password table has slow, salted hashes. Your password there was  summer2026 . Are you safe?\n  a) yes, it's hashed   b) no: a common password is still guessed, only slower   c) yes, because of the salt", "b", "3g: guessing starts with the common ones."),
        ("q12", "What helps most when a password was stolen on another site?\n  a) you used a different one here   b) you used capitals   c) you changed your username", "a", "3g: attackers try stolen passwords everywhere."),
        ("q13", "Your \"bank\" calls and asks for the code on your phone. What do you do?\n  a) read it out   b) hang up, and call the number on your bank card   c) give half of it", "b", "3h: use a way that the caller doesn't control."),
        ("q14", "Which update do you install first?\n  a) new emoji in the chat program   b) a hole in the web server that attackers already use   c) a faster start screen", "b", "3i: is it being used, and can they reach it?"),
        ("q15", "Why do computers in a company need the same, right time?\n  a) to put the lines of different logs in the right order   b) it looks better   c) for the lunch break", "a", "3j: a timeline needs one clock."),
        ("q16", "After an incident, the attacker's extra account still exists. Which step was forgotten?\n  a) prepare   b) detect   c) remove the cause", "c", "3k: they can simply come back."),
        ("q17", "You have written permission to test server A. You notice that server B looks weak too. What do you do?\n  a) test it as well   b) leave it alone, and mention it to your contact person   c) test it, but carefully", "b", "3l: stay in scope."),
        ("q18", "Which port does HTTPS normally use?", "443 | port 443", "2e: 80 for HTTP, and ..."),
        ("q19", "A program starts when you double-click it. What gives it its rights?\n  a) its size   b) the folder it's in   c) the account that started it", "c", "0e: it runs as you."),
    ],
    "3n_assessment/case_a.txt": [
        ("c1", "Read story-a.txt. Whose account did the attacker use?", "nora", "3j: the first login that works, from the strange address."),
        ("c2", "From which address?", "203.0.113.140", "3j: which address isn't in the office?"),
        ("c3", "How did the attacker get the password?\n  a) by guessing it many times   b) with a phishing message   c) from the backup", "b", "3h: what happened at 10:12? And how many logins failed?"),
        ("c4", f"The attacker read payroll.xlsx. Which part of CIA is broken?\n{CIA}", "a", "3a: a stranger could read it."),
        ("c5", "What would most likely have stopped the login?\n  a) a bigger screen   b) MFA   c) a longer log", "b", "3g: the password alone wouldn't be enough."),
        ("c6", "It's 10:45. What is the first thing to do?\n  a) switch off Nora's account for now, and end its sessions   b) write the final report   c) buy new laptops", "a", "3k: contain first."),
    ],
    "3n_assessment/case_b.txt": [
        ("c1", "Read story-b.txt. Which computer was encrypted first? Write its name.", "pc-07", "3j: the first line that says so."),
        ("c2", "Which missing thing did the malware use?\n  a) an update that was available for 60 days   b) a stolen badge   c) a guessed password", "a", "3i: look at what the notes say about that computer."),
        ("c3", f"Nobody can open the files anymore. Which part of CIA is broken?\n{CIA}", "c", "3a: they can't be used."),
        ("c4", "Which backup can they use?\n  a) the disk that was plugged in to FS01   b) the one in the cloud, from Sunday   c) none", "b", "3i: which one couldn't the malware reach?"),
        ("c5", "What stopped it from reaching the machines in the workshop?\n  a) luck   b) they are on their own network   c) the antivirus", "b", "3d: a layer did its job (2c)."),
        ("c6", "They restore the files, but don't install the update. What happens?\n  a) nothing: it's over   b) the same thing can happen again   c) the files get faster", "b", "3k: remove the cause, then recover."),
    ],
}

NOTE = "(Made up for this course: no real people, companies or messages.)\n\n"
PUBLISHED = {n: f"Quarterly report {n.upper()}. Total sales: {total}. Checked and approved." for n, total in (("a", "48,210"), ("b", "51,975"), ("c", "39,400"))}
STOLEN = [("adam", "123456"), ("bea", "sunshine"), ("carl", "football"), ("dina", "sunshine"), ("ines", "copper-Violin-41-raincoat")]
COMMON = """123456 123456789 password qwerty 12345678 111111 abc123 iloveyou password1 sunshine princess football monkey
dragon letmein welcome shadow master superman baseball michael jennifer hello charlie freedom whatever trustno1 starwars computer summer
flower cheese chocolate liverpool pokemon secret internet love""".split()


def log(day: str, *lines: tuple[str, str]) -> str:
    return "".join(f"{day} {time}  {event}\n" for time, event in lines)


def tries(user: str, address: str, *times: str) -> list[tuple[str, str]]:
    return [(t, f"login failed  user={user:<6} from={address}") for t in times]


SHARED = {
    "3o_who_attacks/cases.txt": NOTE + """Six cases. Who was it, most likely?

case 1  On Saturday night, all files of a garage were locked. A text file says: "Pay within 5 days. Our helpdesk is happy to
        answer your questions." The same text turned up at a bookshop and a dentist that week.

case 2  The website of a company that wants to cut down a forest shows a photo of the forest, and the words "Leave it alone".
        A group writes about it on social media the same morning, with its own name under it. Nothing was stolen.

case 3  Somebody read the mail of four engineers at a company that builds parts for satellites. It had been going on for
        sixteen months. Nothing was broken, and nobody ever asked for money. The tool had never been seen before.

case 4  A school's website was very slow for an hour. In a chat about games, somebody writes: "lol that was me, found a program
        for it in a video". He picked the school because it was the first one in the list.

case 5  Lena works in sales, and starts at a competitor on Monday. On Thursday night she copies the list of all customers to a
        USB stick, with her own account.

case 6  Omar wants to send the list of salaries to his boss. His mail program fills in the address of a customer with the same
        first name, and he presses Send.
""",
    "3b_risk/risks.csv": "id,risk,likelihood,impact\nr1,Laptop stolen from a car,2,3\nr2,Someone falls for a phishing mail,5,3\nr3,Coffee spilled on a keyboard,4,1\n"
        "r4,Webshop hacked through an old plugin,4,5\nr5,Fire in the office,1,5\n",
    "3c_controls/office.txt": NOTE + """What runs in a small office, and who can reach it

what                     port   who can reach it       who uses it
----------------------   ----   --------------------   -------------------------------
website                  443    the whole internet     customers, all day
remote desktop           3389   the whole internet     two people on the staff
shared folders           445    the office only        everybody in the office
printer                  9100   the office only        everybody in the office
old photo gallery        8081   the whole internet     nobody, since 2019
""",
    "3d_layers/access.txt": NOTE + """Accounts of a small company, and what they can do

account           job                               can do                                  notes
---------------   -------------------------------   -------------------------------------   ----------------------------
ruth              looks after all computers         administrator on all computers          uses a second, normal account
                                                                                            for email
leo               makes the social media posts      administrator on all computers          "was easier at the time"
sara              sales                             read and change customers               left the company in March
yusuf             sales                             read and change customers
backup program    copies all files every night      read all files, write to the backups
newsletter tool   sends one email a month           read and delete all customers
""",
    "3e_who_are_you/roles.txt": NOTE + """What each role may do with invoices

role       read   change   delete
--------   ----   ------   ------
Sales      yes    no       no
Finance    yes    yes      no
Admin      yes    yes      yes

Who has which role

Kim     Sales
Omar    Sales
Pia     Finance
Ruth    Admin
""",
    "3f_encode_hash_encrypt/codes.txt": f"""1. Encoded (Base64):

{lab.encode("The code word is lighthouse.")}

2. Encrypted. The key is   harbor

{lab.encrypt("The code word is sandcastle.", "harbor")}
""",
    # One line without an end-of-line character, so that the hash is the same on every computer.
    **{f"3f_encode_hash_encrypt/report-{n}.txt": text.replace("39,400", "93,400") for n, text in PUBLISHED.items()},
    "3f_encode_hash_encrypt/published.txt": "The SHA-256 hashes, as published on the company's website:\n\n"
        + "".join(f"report-{n}.txt   {lab.fingerprint(text).upper()}\n" for n, text in PUBLISHED.items()),
    "3g_passwords/stolen.txt": "# Made up. A careless website stored its passwords as plain SHA-256 hashes, without a salt.\n"
        + "".join(f"{name} {lab.fingerprint(password)}\n" for name, password in STOLEN),
    "3g_passwords/common.txt": "# Some of the passwords that people pick most often. Attackers always try these first.\n" + "\n".join(COMMON) + "\n",
    "3h_phishing/inbox.txt": NOTE + """You work at Harbor Bikes. The company's own domain is harborbikes.example, and it uses the bank Coastbank (coastbank.example).

=== Message 1 ===
From:     Coastbank Security <alert@coastbank.example.secure-login.example>
Subject:  Your account will be CLOSED today
We noticed a strange login. Confirm your password within 2 hours, or your account will be closed.
Link:     https://coastbank.example.secure-login.example/confirm

=== Message 2 ===
From:     Pia (Finance) <pia@harborbikes.example>
Subject:  Lunch on Thursday
Hi! We're having lunch with the team on Thursday at 12:30, in the kitchen. Tell me if you don't eat something.

=== Message 3 ===
From:     Ruth Harbor, Director <ruth.harbor.director@freemail.example>
Subject:  Quick favor, confidential
I'm in a meeting and can't talk. I need five gift cards of 100 for a client, right now. Send me photos of the codes.
Don't tell anyone, it's a surprise. My new number: 555-0147

=== Message 4 ===
From:     Parts & Pedals <orders@parts-pedals.example>
Subject:  Unpaid invoice 88213
Dear customer, the invoice is attached. Please pay today to avoid extra costs.
Attachment:  invoice_88213.pdf.exe

=== Message 5 ===
From:     Coastbank <news@coastbank.example>
Subject:  Your monthly statement is ready
Your statement for October is ready. Log in as you always do to read it. We never ask for your password by email.
Link:     https://www.coastbank.example/
""",
    "3i_patches_and_backups/updates.txt": NOTE + """Five updates are waiting. You can install one at a time.

    for                      what it fixes                                   used by attackers?   who can reach the machine?
--  -----------------------  ----------------------------------------------  -------------------  --------------------------
a   the office printer       a serious security hole                         not seen yet         the office only
b   the text editor          a small security hole                           not seen yet         one PC
c   the web server           a serious security hole                         yes, since Tuesday   the whole internet
d   the music player         new colors                                      no security fix      one PC
e   the laptops (Windows)    several security holes                          not seen yet         they go everywhere
""",
    "3j_logs/log.txt": NOTE + "The log of the file server FS01. Office computers have addresses that start with 10.20.5.\n\n" + log("2026-11-03",
        ("08:01:12", "login ok      user=mia    from=10.20.5.31"),
        *tries("tom", "10.20.5.32", "08:03:40"),
        ("08:03:52", "login ok      user=tom    from=10.20.5.32"),
        ("08:15:09", "file read     user=mia    file=invoices-october.xlsx"),
        ("12:31:47", "file changed  user=tom    file=price-list.xlsx"),
        ("17:02:20", "logout        user=mia"),
        ("17:10:05", "logout        user=tom"),
        *tries("admin", "203.0.113.77", "22:47:03", "22:47:05"),
        *tries("tom", "203.0.113.77", "22:47:31", "22:47:33", "22:47:36", "22:47:38"),
        ("22:47:41", "login ok      user=tom    from=203.0.113.77"),
        ("22:51:02", "user added    user=tom    new=support2"),
        ("22:53:44", "file read     user=tom    file=customers.xlsx"),
        ("22:58:20", "log cleared   user=tom")),
    "3k_incident_response/incident.txt": NOTE + """Notes from Tuesday morning, in the order they happened

09:06  Mia opens a link in an email, and types her password on the page behind it
09:11  Mia's mailbox sends the same email to 40 colleagues, by itself
09:14  Mia calls the helpdesk: "I think I did something wrong"
09:17  The helpdesk switches off Mia's account, and ends all its sessions
09:21  Mia's laptop is taken off the network. It stays on
09:30  A message to all staff: don't open the email "Shared document", and report it if you did
10:05  Two more people report that they typed their password. Their accounts are switched off too
11:40  All three have a new password, and MFA. A forwarding rule that the attacker made in Mia's mailbox is removed
13:00  Everybody is back at work
""",
    "3l_law_and_ethics/scope.txt": NOTE + """PERMISSION FOR A SECURITY TEST (short version)

Harbor Bikes gives permission to: you
Signed by the owner:              Ruth Harbor, 2 November 2026

In scope (you may test):          shop.harborbikes.example
Out of scope (do not touch):      mail.harborbikes.example  (another company runs it)
                                  everything that isn't on this list
When:                             Monday to Friday, 18:00 to 22:00, from 9 to 20 November 2026
Not allowed:                      making the shop unavailable, changing or deleting data, tricking the staff
If you find personal data:        stop, don't copy it, and call the contact person
Contact person:                   Ruth Harbor, 555-0112
""",
    "3m_security_review/company.txt": NOTE + """HARBOR BIKES: what you found on your visit (with the owner's written permission)

A bicycle shop with 12 people and a small webshop.

The webshop computer
* stands in the back room. The door has a lock, and it's used.
* its operating system got its last update in 2023, and there won't be any more.
* can be reached from the whole internet on port 443 (the webshop) and port 3389 (remote desktop, used by the owner now and then).
* its log goes back two days.

People and accounts
* everybody logs in with the same account, "shop", and the same password. That account is administrator.
* someone who left in June still knows the password.
* there is no MFA.

Data
* customers.csv has the name, address and order history of 6,000 customers.
* the customers' passwords are stored as plain SHA-256 hashes, without a salt.
* there's one backup, on a USB disk. It's always plugged in to the webshop computer. Nobody has ever tried to restore it.

Your first list of risks

id   risk                                                   likelihood (1-5)   impact (1-5)
r1   the former employee logs in and looks around           2                  4
r2   a burglar steals the webshop computer                  1                  4
r3   the old, open webshop computer is hacked               5                  5
r4   someone deletes files by accident, and there's no      3                  4
     working backup
""",
    "3m_security_review/incident-log.txt": NOTE + "Two weeks later. The log of the webshop computer. The shop's own address is 192.0.2.10.\n\n" + log("2026-11-20",
        ("17:55:10", "login ok      user=shop   from=192.0.2.10"),
        ("18:04:41", "logout        user=shop"),
        *tries("admin", "198.51.100.23", "23:38:02", "23:38:04"),
        *tries("shop", "198.51.100.23", "23:39:15", "23:39:17", "23:40:20", "23:40:58"),
        ("23:41:07", "login ok      user=shop   from=198.51.100.23"),
        ("23:44:30", "file read     user=shop   file=customers.csv"),
        ("23:47:12", "user added    user=shop   new=helpdesk1")),
    "3n_assessment/story-a.txt": NOTE + "An ordinary Wednesday. Office computers have addresses that start with 10.30.1.\n\n" + log("2026-11-25",
        ("08:32:15", "login ok      user=nora   from=10.30.1.12"),
        ("09:02:40", "login ok      user=ben    from=10.30.1.15"),
        ("10:12:08", "mail opened   user=nora   subject=\"Your mailbox is full, log in to keep it\""),
        ("10:12:51", "web page      user=nora   https://mailbox-login.example/"),
        ("10:31:19", "login ok      user=nora   from=203.0.113.140"),
        ("10:33:02", "file read     user=nora   file=payroll.xlsx"),
        ("10:36:55", "file read     user=ben    file=stock.xlsx")),
    "3n_assessment/story-b.txt": NOTE + """Notes about the computers
* PC-07 (reception): an important security update has been waiting for 60 days
* FS01 (file server): up to date. A backup disk is always plugged in. Every Sunday, a second backup goes to the cloud, where old versions can't be changed
* the machines in the workshop: old, on their own network, which the office network can't reach

""" + log("2026-11-26",
        ("13:02:11", "PC-07   a program that came in through the missing update starts"),
        ("13:04:38", "PC-07   all files encrypted"),
        ("13:09:20", "PC-07   connects to the shared folders on FS01"),
        ("13:15:47", "FS01    shared folders encrypted, and the backup disk too"),
        ("13:20:05", "PC-07   tries to connect to the workshop: no answer")),
}


def main() -> None:
    for rel, questions in FILES.items():
        for root, is_reference in ((COURSE, False), (SOL, True)):
            write(root, f"{C}/{rel}", answers_file(rel.split("_")[0], questions, reference=is_reference))
    for rel, text in SHARED.items():
        for root in (COURSE, SOL):
            write(root, f"{C}/{rel}", text)
    print(f"wrote {len(FILES)} question files and {len(SHARED)} practice files into {COURSE} and {SOL}")


if __name__ == "__main__":
    main()
