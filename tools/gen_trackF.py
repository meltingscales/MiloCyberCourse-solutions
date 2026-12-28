"""Write trackF-powershell's practice files into BOTH repos (the same files in each).

    python tools/gen_trackF.py ../MiloCyberCourse

The data comes from the course repo's grader/trackf_data.py (seed 0), which the grader also uses for its random variants,
so the shipped files and the tests can't drift apart. The questions of the lessons and of the assessment (F9) are below: edit them here. The .ps1 skeletons (course repo) and references (here) are written by hand.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
COURSE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parent / "MiloCyberCourse"
sys.path.insert(0, str(COURSE / "grader"))
import trackf_data as data  # noqa: E402
from gen_course01 import answers_file, write as write_text  # noqa: E402

T = "courses/trackF-powershell"

LESSON_QUIZ = {
    "F1_first_script": [
        ("q1", "You write   $pet = \"cat\"   and then   'I have a $pet'   with SINGLE quotes. What do you get?\n  a) I have a cat   b) I have a $pet   c) an error", "b", "The idea, part 2: which quotes does it name?"),
        ("q2", "$Name = \"otter\"   Which folder does   New-Item -ItemType Directory -Path \"$Name\\photos\"   make? (a relative path)", "otter\\photos | .\\otter\\photos", "The idea, part 2: put the value where the variable is."),
        ("q3", "Your script runs a second time, and its folders are there already. Which switch keeps New-Item from complaining?", "-Force | Force", "The idea, part 2: the last sentence below the code."),
        ("q4", "Your policy is RemoteSigned. You download   tidy.ps1   from a website. It has no signature. What happens when you run it?\n  a) it runs   b) PowerShell refuses   c) it's deleted", "b", "The idea, part 4: follow the arrows for a downloaded script."),
    ],
    "F2_pipeline": [
        ("q1", "Three files: a.txt (100 bytes), b.txt (900) and c.txt (500). What comes out of   Get-ChildItem | Sort-Object Length | Select-Object -First 1 ?\n  a) a.txt   b) b.txt   c) c.txt", "a", "The idea, part 2: is -Descending there?"),
        ("q2", "Which one puts the file's name into a text?\n  a) \"File: $_.Name\"   b) 'File: $($_.Name)'   c) \"File: $($_.Name)\"", "c", "The idea, part 3: look at the quotes, and at the extra sign with brackets."),
        ("q3", "You want to know which file was changed last. Which property do you sort by?\n  a) Length   b) LastWriteTime   c) Extension", "b", "The idea, part 1: the list of properties."),
        ("q4", "Four files of 10 bytes each go into   Measure-Object -Property Length -Sum   . What is .Sum ?", "40", "The idea, part 4: .Count is how many, and .Sum is something else."),
    ],
    "F3_tidy_downloads": [
        ("q1", "$n = 0   Then a loop goes through 4 files, and does   $n = $n + 2   each time. What is $n after the loop?", "8 | eight", "The idea, part 3: go through it file by file."),
        ("q2", "if ($size -gt 100) { \"big\" } elseif ($size -gt 10) { \"medium\" } else { \"small\" }\nWhat does this print when $size is 500? (big / medium / small)", "big", "The idea, part 2: how many of the branches run?"),
        ("q3", "And when $size is 10? (big / medium / small)", "small", "The idea, part 2: is 10 greater than 10?"),
        ("q4", "When is   $folder -ne \"\"   true?\n  a) when $folder is empty   b) when $folder is not empty   c) always", "b", "The idea, part 2: the last sentence below the code says what -ne means."),
    ],
    "F4_csv_filter": [
        ("q1", "A CSV has the prices 20, 100 and 3. You sort them, biggest first, WITHOUT [int]. Which one is on top?", "3", "The idea, part 3: compare only the first characters."),
        ("q2", "You want the computers that have Windows 11 AND less than 20 GB free. What goes between the two conditions?", "-and | and", "The idea, part 2: \"both\"."),
        ("q3", "people.csv has the columns name, city and phone. Inside   Where-Object { }   , how do you write the city of the current row?", "$_.city | $PSItem.city", "The idea, part 1: a column is a property."),
        ("q4", "Which cmdlet decides which columns are in the new file, and in which order?", "Select-Object | select", "The idea, part 4: it comes before Export-Csv."),
    ],
    "F5_report": [
        ("q1", "A CSV has 10 rows: 5 for IT, 2 for HR and 3 for Sales. How many piles does   Group-Object -Property team   make?", "3 | three", "The idea, part 1: one pile for each what?"),
        ("q2", "Which property of the pile for IT is 5?", "Count | .Count | $_.Count", "The idea, part 1: a pile has three properties."),
        ("q3", "What gives you the hours of one pile, added up?\n  a) $_.Count   b) $_.hours   c) ($_.Group | Measure-Object -Property hours -Sum).Sum", "c", "The idea, part 2: measure the rows in the pile."),
        ("q4", "[pscustomobject]@{ city = \"Rome\"; rooms = 4 }   What's the name of the second column?", "rooms", "The idea, part 2: you name the columns, in order."),
    ],
    "F6_logs": [
        ("q1", "The line is   2026-12-04 09:00:00 User=kim Door=lab   and   $line -match \"Door=(\\S+)\"   is true. What is $Matches[1] ?", "lab", "The idea, part 3: only the part in the brackets."),
        ("q2", "The line is   2026-12-04 Name=Kim Lee Door=lab   and   $line -match \"Name=(\\S+)\"   is true. What is $Matches[1] ?", "Kim", "The idea, part 3: where does it stop?"),
        ("q3", "Which one looks like an attack?\n  a) two failed logons for kim at 9:00, then a good one   b) 60 failed logons for admin between 3:00 and 3:04   c) one failed logon each for three people on Monday morning", "b", "The idea, part 1: how many, and how fast?"),
        ("q4", "The words kim, lee, kim, kim go into Group-Object. What is .Count of the group kim?", "3 | three", "The idea, part 4: one group for each name."),
    ],
    "F7_docx_to_text": [
        ("q1", "How can you look inside an .xlsx file without Excel?\n  a) you can't   b) rename a copy to .txt, and open it   c) rename a copy to .zip, and open it", "c", "The idea, part 1: Excel's files work the same way as Word's."),
        ("q2", "What is the .InnerText of this paragraph?   <w:p><w:r><w:t>Lock </w:t></w:r><w:r><w:t>your screen</w:t></w:r></w:p>", "Lock your screen", "The idea, part 2: it joins the pieces."),
        ("q3", "Why did Word probably cut that sentence into two pieces?\n  a) it was too long   b) the formatting changes there   c) they're two paragraphs", "b", "The idea, part 2: where does Word split?"),
        ("q4", "Which cmdlet turns   letter.docx   into its full path, starting at the drive?", "Resolve-Path", "The idea, part 3: the zip reader needs it."),
    ],
    "F8_convert_all": [
        ("q1", "function Get-Double($Number) { $Number * 2 }   What does   Get-Double 21   give?", "42", "The idea, part 1: 21 goes into $Number."),
        ("q2", "A paragraph has the style Heading2 and the text   Rules   . How does the line look in Markdown?", "## Rules", "The idea, part 3: how many signs are in front?"),
        ("q3", "The folder has 6 documents. One loop goes through the documents, and calls the function once for each. How many times does the function run?", "6 | six", "The idea, part 1: once per document."),
        ("q4", "The function reads a file wrongly. In how many places do you have to repair the script from q3?\n  a) in one   b) in six   c) in every line of the loop", "a", "The idea, part 1: where is the code written?"),
    ],
}

QUIZ = {
    "a": [
        ("q1", "What does the execution policy RemoteSigned do?\n  a) it blocks all scripts   b) your own scripts run, and downloaded ones need a signature   c) it makes attacks impossible", "b", "F1: a seatbelt, not a wall."),
        ("q2", "$city = \"Oslo\"   What does   \"Hello $city\"   give?", "Hello Oslo", "F1: a variable inside double quotes."),
        ("q3", "What does   | Out-Null   at the end of a line do?\n  a) it deletes the file   b) it throws away what the command would print   c) it stops the script", "b", "F1: to keep the output tidy."),
        ("q4", "Which property of a file has its size in bytes?", "length | .length | $_.length", "F2: the columns of a file object."),
        ("q5", "Inside   ForEach-Object { }   : what do you type for \"the object we're on now\"?", "$_ | $PSItem", "F2: a dollar sign, and one more sign."),
        ("q6", "Which cmdlet keeps only the first three objects, with   -First 3 ?", "Select-Object | select", "F2: the last station of the assembly line."),
        ("q7", "photo.JPG:   is   $file.Extension -in \".jpg\", \".png\"   true or false?", "true | $true", "F3: does -in look at capitals?"),
        ("q8", "Where does   $count = 0   belong, if you count files in a loop?\n  a) before the loop   b) inside the loop   c) after the loop", "a", "F3: what happens to the number at every round?"),
        ("q9", "In a CSV, one row has 9 and one has 100. You sort by that column without [int], biggest first. Which one is on top?", "9", "F4: text is compared sign by sign."),
        ("q10", "Which switch of Export-Csv prevents the strange first line   #TYPE ... ?", "-NoTypeInformation | NoTypeInformation | -notype", "F4: common errors."),
        ("q11", "Which cmdlet makes one pile for each team, with .Name and .Count?", "Group-Object | group", "F5: a pivot table."),
        ("q12", "After Group-Object, where are the rows of one pile? (the name of the property)", "Group | .Group | $_.Group", "F5: .Name, .Count, and a third one."),
        ("q13", "Which event number does Windows write for a FAILED logon?", "4625", "F6: one number for success, one for failure."),
        ("q14", "One account, 40 failed logons in five minutes. What is it probably?\n  a) a typo   b) a brute-force attack   c) a full disk", "b", "F6: a program that guesses."),
        ("q15", "What is a .docx really?\n  a) a picture   b) a zip file with XML in it   c) plain text", "b", "F7: rename a copy, and look."),
        ("q16", "Where do you put a function in a script?\n  a) above the first line that uses it   b) always at the end   c) in another folder", "a", "F8: PowerShell reads from top to bottom."),
        ("q17", "You type   tidy.ps1   and PowerShell says that it isn't recognized, although the file is in this folder. What do you type?", ".\\tidy.ps1 | ./tidy.ps1", "1f: \"here\" has to be written."),
        ("q18", "A script says that it can't find   loans.csv   , and the file is next to the script. What's the most likely reason?\n  a) the file is damaged   b) your terminal is in another folder   c) PowerShell can't read CSV files", "b", "1e: the current folder matters."),
    ],
    "b": [
        ("q1", "Which command allows your own scripts to run, with   -Scope CurrentUser RemoteSigned   behind it?", "Set-ExecutionPolicy", "F1: the name of the setting is in the command."),
        ("q2", "Why write a name once in a variable at the top, and not five times in the script?\n  a) it's faster   b) you change it in one place   c) PowerShell demands it", "b", "F1: what if the project gets another name?"),
        ("q3", "Which cmdlet writes a text into a file, and replaces what was there?", "Set-Content", "F1: writing text into a file."),
        ("q4", "What goes through the pipeline from   Get-ChildItem   to the next command?\n  a) plain text   b) objects with properties   c) copies of the files", "b", "F2: each file is a row, each property a column."),
        ("q5", "Which cmdlet adds up numbers, with   -Property Length -Sum ?", "Measure-Object | measure", "F2: adding up."),
        ("q6", "Which switch of Sort-Object puts the biggest one first?", "-Descending | Descending | -desc", "F2: going down."),
        ("q7", "In   if / elseif / else   : how many of the branches run?\n  a) all that fit   b) only the first one that fits   c) always two", "b", "F3: a sorting rule at a post office."),
        ("q8", "Why do you try a script that moves files on a COPY of the folder?\n  a) copies are faster   b) if it goes wrong, you still have the original   c) PowerShell can't move originals", "b", "F3: work on a copy."),
        ("q9", "Everything in a CSV is text. What do you put in front of   $_.days   to compare it as a number?", "[int]", "F4: three letters in square brackets."),
        ("q10", "Which cmdlet keeps only the rows that fit a condition?", "Where-Object | where | ?", "F4: keep the rows you want."),
        ("q11", "Which cmdlet makes a web page with a table?", "ConvertTo-Html", "F5: two outputs from the same rows."),
        ("q12", "Why the @( ) in   @($rows).Count ?\n  a) it sorts the rows   b) you also get a right number when there's one row or none   c) it makes a comment", "b", "F5: what if only one row fits?"),
        ("q13", "$line -match \"User=(\\S+)\"   was true. Where is the name now?", "$Matches[1] | Matches[1]", "F6: the part between the brackets is captured."),
        ("q14", "What does   \\S+   mean in a pattern?\n  a) the letter S   b) one or more characters that aren't spaces   c) a number", "b", "F6: all the pattern language that you need there."),
        ("q15", "In which file inside a .docx is the text?\n  a) word/document.xml   b) text.txt   c) [Content_Types].xml", "a", "F7: open the zip, and look in the folder word."),
        ("q16", "function Get-Total($Path) { ... }   What is $Path?\n  a) the result   b) what you give to the function when you call it   c) the name of the script", "b", "F8: the function's input."),
        ("q17", "A file is called   invoice.pdf.exe   What is it?\n  a) a PDF   b) a program   c) a zip file", "b", "0b: the last extension counts."),
        ("q18", "Which path is absolute?\n  a) reports\\may.csv   b) ..\\may.csv   c) C:\\reports\\may.csv", "c", "1c: it starts at the drive."),
    ],
}


def write(root: Path) -> int:
    base = root / T
    for lesson in ("F4_csv_filter", "F5_report", "F6_logs", "F7_docx_to_text", "F9_assessment"):
        (base / lesson).mkdir(parents=True, exist_ok=True)
    data.f2_files(base / "F2_pipeline/files")
    data.f3_downloads(base / "F3_tidy_downloads/sample-downloads")
    (base / "F4_csv_filter/assets.csv").write_text(data.csv_text(data.f4_assets_rows()), encoding="ascii", newline="\n")
    (base / "F5_report/tickets.csv").write_text(data.csv_text(data.f5_tickets_rows()), encoding="ascii", newline="\n")
    (base / "F6_logs/security.log").write_text(data.f6_log(), encoding="ascii", newline="\n")
    (base / "F7_docx_to_text/letter.docx").write_bytes(data.docx_bytes(data.f7_letter()))
    data.f8_inbox(base / "F8_convert_all/inbox")
    for name, make in data.F9_FILES.values():
        make(base / "F9_assessment" / (name if "." in name else f"sample-{name}"), 0)
    for lesson, questions in LESSON_QUIZ.items():
        write_text(root, f"{T}/{lesson}/quiz.txt", answers_file(lesson[:2], questions, reference=root == HERE))
    for version, questions in QUIZ.items():
        assert all(hint[2] == ":" for *_, hint in questions)
        write_text(root, f"{T}/F9_assessment/quiz_{version}.txt", answers_file("F9", questions, reference=root == HERE))
    return sum(1 for p in base.rglob("*") if p.is_file() and p.suffix != ".ps1" and p.name != "README.md")


if __name__ == "__main__":
    for root in (COURSE, HERE):
        print(f"{root}: {write(root)} practice files")
