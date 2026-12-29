"""Generate trackD-webSecurity's question files: the quick quizzes, the triage of the shop (D10), and the assessment (D11) in two versions.

    python tools/gen_trackD.py ../MiloCyberCourse        # writes the learner copies there, and the references here

The apps, attacks and repaired versions are written by hand. Answers that can be calculated are checked below (check_facts), with the
course's own web_lab.py. In an accepted answer, | separates alternatives.
"""
import html
import sys
from pathlib import Path
from urllib.parse import parse_qsl, urlsplit

HERE = Path(__file__).resolve().parents[1]
COURSE = Path(sys.argv[1]).resolve()
T = "courses/trackD-webSecurity"
sys.path[:0] = [str(HERE / "tools"), str(COURSE / T)]
from gen_course01 import answers_file, write  # noqa: E402
import web_lab  # noqa: E402

QUIZ = {
    "D1_first_app": [
        ("q1", "Somebody opens   http://localhost:8080/book?title=dune   . Which key of ROUTES does the app look for? (like   GET /something)", "GET /book", "The idea, part 1: the method and the path, without what comes after the ?"),
        ("q2", "And what does   request[\"query\"].get(\"title\", \"\")   give there?", "dune", "The idea, part 2: name and value."),
        ("q3", "Now somebody opens   /book   , without a title. What does   request[\"query\"].get(\"title\", \"\")   give?\n  a) an error   b) an empty text   c) the text title", "b", "The idea, part 2: what is the second value of .get() for?"),
        ("q4", "The address asks for a book that isn't there. Which status code fits?\n  a) 200   b) 404   c) 500", "b", "The idea, part 3: the table with the numbers."),
        ("q5", "Where does your Python function run?\n  a) in the visitor's browser   b) on the server   c) on both", "b", "The idea, part 1: follow the arrows of the picture."),
    ],
    "D2_forms": [
        ("q1", "A form has   <input type=\"number\" min=\"1\" max=\"10\">   . Which number can reach the server?\n  a) only 1 to 10   b) any number, but always a number   c) anything, also text", "c", "The idea, part 2: who checks min and max?"),
        ("q2", "A form with method=\"post\" has   <input name=\"city\">   . In which dictionary of the request is the text? (request[\"...\"])", "form | request[\"form\"] | \"form\"", "The idea, part 1: the table with GET and POST."),
        ("q3", "Who can change a field with type=\"hidden\"?\n  a) nobody   b) the visitor   c) only the owner of the website", "b", "The idea, part 2: hidden from the eyes, but where is it?"),
        ("q4", "An online shop calculates the price again on the server. The browser already showed the total. Why does the server do it?\n  a) the browser is too slow   b) the visitor can change what the browser sends   c) to save it in the log", "b", "The idea, part 3: what may the server believe?"),
        ("q5", "A visitor may choose S, M or L. Which check is best?\n  a) if size in (\"S\", \"M\", \"L\")   b) if size != \"XL\"   c) if size != \"\"", "a", "The idea, part 3: name what's allowed."),
    ],
    "D3_sessions": [
        ("q1", "Which header does the SERVER use to give a cookie to the browser?", "Set-Cookie", "The idea, part 1: the first answer in the picture."),
        ("q2", "What is in a good session cookie?\n  a) the name and the role   b) the password   c) a long random id", "c", "The idea, part 2: what does the wristband say?"),
        ("q3", "Which module of Python makes ids that nobody can guess? (random or secrets)", "secrets", "The idea, part 3: one of the two is only good for games."),
        ("q4", "Somebody copied your session cookie. Then you log out. When does the copy stop working?\n  a) as soon as your browser forgets the cookie   b) when the server forgets the session   c) never", "b", "The idea, part 4: who decides if an id is valid?"),
        ("q5", "Which word in a cookie keeps scripts of the page away from it?", "HttpOnly", "The idea, part 4: the table."),
        ("q6", "An id from   secrets.token_hex(16)   has 32 characters, and each one is one of 16. How many different ids are there?\n  a) 16 x 32   b) 32 to the power of 16   c) 16 to the power of 32", "c", "The idea, part 3: with 2 characters it would be 16 x 16."),
    ],
    "D4_access": [
        ("q1", "Your app knows for sure that Zoe is logged in. Does that mean she may open every page? (yes or no)", "no", "The idea, part 1: two different questions."),
        ("q2", "You open   /invoice?id=77   , which is yours. Then you type 78, and see the invoice of a stranger. What did the app forget to ask?\n  a) who are you?   b) is this one yours?   c) does it exist?", "b", "The idea, part 2: the second lock."),
        ("q3", "Where should the app read a visitor's role from?\n  a) a hidden field   b) a cookie called role   c) its own data, by the name in the session", "c", "The idea, part 4: which of them can the visitor change?"),
        ("q4", "Only administrators see the button Delete. Somebody else sends the POST request by hand. What must happen?\n  a) the server checks the role again and refuses   b) nothing, they can't know the address   c) the button must be hidden better", "a", "The idea, part 3: a page without a link is still a page."),
        ("q5", "Somebody is logged in, but may not see this page. Which status code?", "403", "The idea, part 1: compare 401 and the other one."),
    ],
    "D5_sql_injection": [
        ("q1", "The app makes   ... WHERE city = '{city}'   . Which single character in the input ends the text too early?", "' | a single quote | single quote | quote | a quote", "The idea, part 1: where does the text end for the database?"),
        ("q2", "What does   --   do in SQL?\n  a) it subtracts   b) the rest of the line is a comment   c) it ends the text", "b", "The idea, part 2: what happens to the rest of the command?"),
        ("q3", "query(DB, \"SELECT * FROM trips WHERE city = ?\", [city])   Somebody types   ' OR 'x' = 'x   . What does the database do?\n  a) it shows all trips   b) it gives an error   c) it looks for a city with that strange name", "c", "The idea, part 3: is the text ever a part of the command?"),
        ("q4", "A programmer removes the word OR from every input. Why isn't that enough?\n  a) there are many other ways to write it   b) SQL doesn't know OR   c) it's too slow", "a", "The idea, part 4: lists of what's forbidden."),
        ("q5", "You look for a word anywhere in a title, with   title LIKE ?   . Which value do you give for the word   sun   ?\n  a) sun   b) %sun%   c) '%sun%'", "b", "The idea, part 3: the % belongs to the text. And who takes care of quotes?"),
        ("q6", "A visitor chooses the column to sort by. A ? can't stand for the name of a column. What do you do?\n  a) glue it in anyway   b) compare it with a list of columns that you allow   c) put quotes around it", "b", "The idea, part 4: the last paragraph."),
    ],
    "D6_scripts": [
        ("q1", "Which text does   html.escape(\"<i>\")   give?", "&lt;i&gt;", "The idea, part 3: one row of the table for each sign."),
        ("q2", "Somebody writes a script into a comment, and you open the page. Where does the script run?\n  a) on the server   b) in your browser   c) on the computer of whoever wrote it", "b", "The idea, part 2: who reads the page?"),
        ("q3", "An app removes every   <script>   from comments. Is it safe now? (yes or no)", "no", "The idea, part 4: are there other ways to start a script?"),
        ("q4", "Where do you escape?\n  a) where the text goes into a page   b) in the visitor's browser   c) nowhere, if the visitor is logged in", "a", "The idea, part 3: the sentence in bold."),
        ("q5", "The header   Content-Security-Policy: default-src 'self'   is there, and one escape was forgotten. What happens to the script in the page?\n  a) it runs   b) the browser refuses to run it   c) the server deletes it", "b", "The idea, part 4: the second layer."),
    ],
    "D7_csrf": [
        ("q1", "You're logged in at your bank. Another website sends a form to the bank, from your browser, and the bank's cookie says SameSite=None. Does the cookie go along? (yes or no)", "yes", "The idea, part 1: what does the browser look at?"),
        ("q2", "Which of these may be a GET request?\n  a) delete a photo   b) show a photo   c) change the password", "b", "The idea, part 2: which one changes nothing?"),
        ("q3", "The bank puts a secret random token into its own forms. Why can't the other website send it too?\n  a) it can't read the bank's page   b) tokens are too long   c) it isn't allowed by law", "a", "The idea, part 3: where does the token stand?"),
        ("q4", "Which value of SameSite keeps the cookie at home when another site sends a POST form, but still lets normal links work? (None, Lax or Strict)", "Lax", "The idea, part 4: the table."),
        ("q5", "The app checks   if form_token == session_token   . Neither of them exists, so both are None. What happens?\n  a) the request is refused   b) the request is accepted   c) the app stops", "b", "The idea, part 3: the warning. What is None == None?"),
    ],
    "D8_files": [
        ("q1", "The app opens   files/ + name   . The folder files is in the folder app. The name is   ../notes.txt   . Which folder is the file in?", "app | app/", "The idea, part 1: what does .. mean?"),
        ("q2", "An app removes every   ../   from the name, once. What is left of   ....//notes.txt   ?", "../notes.txt", "The idea, part 2: cross out the three characters in the middle, and read what's left."),
        ("q3", "What is the right order?\n  a) check the name, then find out where the path leads   b) find out where the path really leads, then check it", "b", "The idea, part 2: the two steps."),
        ("q4", "A file is called   holiday.jpg.exe   . Which ending counts for Windows? (with the dot)", ".exe | exe", "The idea, part 3: 0b said it too."),
        ("q5", "Why does an uploaded file get a new, random name?\n  a) it's shorter   b) the visitor's name can overwrite a file, or lead to another folder   c) random names are faster", "b", "The idea, part 3: the last row of the table."),
    ],
    "D9_secrets_and_errors": [
        ("q1", "Your app crashes for a visitor. Where do the details go?\n  a) on the page   b) into the log   c) nowhere", "b", "The idea, part 1: who should read them?"),
        ("q2", "A password for the database stood in the program, and the program is on GitHub. You delete the line and push. Is the password safe again? (yes or no)", "no", "The idea, part 2: what does Git keep?"),
        ("q3", "Two members have the same password. Their stored hashes are different. What makes the difference?", "salt | the salt | their salts | the salts | a salt", "The idea, part 3: what is new for every person?"),
        ("q4", "Why is scrypt better for passwords than SHA-256?\n  a) its hashes are longer   b) it can be turned back   c) each guess costs an attacker much more time", "c", "The idea, part 3: slow on purpose."),
        ("q5", "Which of these belongs in a log?\n  a) login failed: 'ada'   b) login failed: 'ada' with password 'sunshine'   c) password of 'ada' changed to 'moonlight'", "a", "The idea, part 4: what must never be in there?"),
        ("q6", "Which answer to a failed login tells an attacker the least?\n  a) No such member   b) Wrong password   c) Wrong name or password", "c", "The idea, part 4: what does each one give away?"),
    ],
}

# The letters a to h are explained in the README of D10.
TRIAGE = [
    ("home", "home(), the page   / . Which letter?", "h", "Which of the texts on this page come from a visitor? And whose orders does it show?"),
    ("login", "login(), the page   POST /login . Which letter?", "h", "Follow the name and the password: do they get into a command, or into a page?"),
    ("search", "search(), the page   /search . Which letter?", "c", "D5: look at the line with sql. How does the text get into it?"),
    ("product", "product(), the page   /product   . Look at what it shows. Which letter?", "d", "D6: which of the texts in the loop goes into the page as it is?"),
    ("buy", "buy(), the page   POST /buy   . What does a customer pay? Which letter?", "a", "D2: where does the total come from?"),
    ("order", "order(), the page   /order . Which letter?", "b", "D4: which question is asked in cancel(), but not here?"),
    ("cancel", "cancel(), the page   /cancel . Which letter?", "e", "D7: how does the request get there, in ROUTES? And what does it change?"),
    ("manual", "manual(), the page   /manual . Which letter?", "f", "D8: where can the file name lead?"),
    ("staff", "staff(), the page   /staff . Which letter?", "g", "D4: who decides here what somebody's role is?"),
]

ASSESSMENT = {
    "a": [
        ("q1", "Somebody opens   /film?id=8&lang=en   . What does   request[\"query\"].get(\"lang\", \"\")   give?", "en", "D1: name and value, with & between the pairs."),
        ("q2", "Which status code says: something in the server's own program went wrong?\n  a) 404   b) 303   c) 500", "c", "D1: the table with the numbers."),
        ("q3", "A form lets you choose from 1 to 4 tickets, with max=\"4\". A request with 400 tickets arrives. How?\n  a) that's impossible   b) somebody sent it without the form   c) the browser made a mistake", "b", "D2: who checks max?"),
        ("q4", "Which of these must the server work out by itself, and never take from the form?\n  a) the visitor's address   b) the message   c) the discount", "c", "D2: which one would you like to change, as a buyer?"),
        ("q5", "HTTP forgets you after every answer. What does the browser send along each time, so that the server knows you?", "cookie | the cookie | a cookie | cookies | session cookie | the session cookie", "D3: the wristband."),
        ("q6", "Session ids are 5001, 5002, 5003. What can an attacker do?\n  a) nothing, they don't know the password   b) write another number into their own cookie   c) only see how many people are logged in", "b", "D3: what's wrong with counting?"),
        ("q7", "/medical?id=12   shows your letter. You type 13. Which answer is right, if 13 belongs to somebody else and you're logged in?\n  a) 200 and the letter   b) 401   c) 403", "c", "D4: they know who you are."),
        ("q8", "A page for managers has no link anywhere. Is that enough? (yes or no)", "no", "D4: hidden isn't locked."),
        ("q9", "SELECT * FROM cats WHERE name = '{name}'   Somebody types   ' OR 'a' = 'a   . Which cats does the app show?\n  a) none   b) all   c) the cat called a", "b", "D5: write the whole command on paper, with the text in it."),
        ("q10", "What takes the place of the text in a safe SQL command?", "? | a ? | question mark | a question mark", "D5: the text travels separately."),
        ("q11", "Which text stands in the page, so that the visitor sees   <   ?", "&lt;", "D6: the table of html.escape()."),
        ("q12", "A comment has a script in it, and the app doesn't escape. Who gets into trouble?\n  a) everybody who opens the page   b) only the one who wrote it   c) the database", "a", "D6: where does the script run?"),
        ("q13", "Which attack makes YOUR browser send a request that you didn't want, to a site where you're logged in?\n  a) SQL injection   b) CSRF   c) path traversal", "b", "D7: a click you didn't mean."),
        ("q14", "What does a form need, so that the server knows that it comes from its own page?\n  a) a token that belongs to the session   b) the name of the visitor   c) method=\"get\"", "a", "D7: what can the other website not know?"),
        ("q15", "uploads/../config.txt   Which folder is config.txt in?\n  a) in uploads   b) in the folder above uploads   c) in a folder called ..", "b", "D8: .. goes one up."),
        ("q16", "Which two checks tell more about a picture than its name does?\n  a) its size, and its first bytes   b) its date and its color   c) its folder and its owner", "a", "D8: the table with the checks."),
        ("q17", "An error page shows the lines of the program. For whom is that useful, besides the programmer?\n  a) for nobody   b) for an attacker   c) for the search engine", "b", "D9: what does it tell?"),
        ("q18", "Passwords are stored as a hash. What makes the same password look different for each person?", "salt | the salt | a salt", "D9: random, and new for each one."),
        ("q19", "A friend's website looks as if it had one of these holes. You want to try. What do you need first?\n  a) a good tool   b) the friend's permission, in writing   c) nothing, it's a friend", "b", "3l: whose computer is it?"),
    ],
    "b": [
        ("q1", "Somebody opens   http://localhost:8080/menu?day=friday   . What is the path?", "/menu", "D1: without the name of the computer, and without the query."),
        ("q2", "ROUTES has   \"GET /news\"   , and somebody asks for   /old   . Which status code comes back?", "404", "D1: there's no function for it."),
        ("q3", "Why does a shop still use max=\"5\" in its form, if anybody can get around it?\n  a) it helps honest visitors   b) it protects the server   c) the law wants it", "a", "D2: for whom is that check?"),
        ("q4", "A form has   <input type=\"hidden\" name=\"price\" value=\"40\">   . What should the server do with the price that arrives?\n  a) use it, it's hidden   b) check that it's a number   c) ignore it, and look the price up", "c", "D2: whose number is it?"),
        ("q5", "Where are the name and the rights of a visitor kept, when the app uses sessions?\n  a) in the cookie   b) on the server   c) in the address", "b", "D3: the wristband only has a number."),
        ("q6", "Which one makes a good session id?\n  a) random.randint(1, 1000000)   b) the time in seconds   c) secrets.token_hex(16)", "c", "D3: which one can't be calculated?"),
        ("q7", "\"Who are you?\" is authentication. What is the word for \"May you do this?\"", "authorization | authorisation", "D4: the two questions."),
        ("q8", "Kim adds the cookie   role=admin   by hand. When does that help Kim?\n  a) always   b) if the app reads the role from the cookie   c) never", "b", "D4: which data can a visitor change?"),
        ("q9", "The app glues the name into the command:   name = '{name}' AND pin = '{pin}'   . Somebody logs in as   zoe' --   . Which check disappears?\n  a) the name   b) the pin   c) both", "b", "D5: what stands behind the -- ?"),
        ("q10", "Why does   WHERE name = ?   also work for the name   O'Brien   ?\n  a) the database ignores quotes   b) the name is never a part of the command   c) Python removes the quote", "b", "D5: two things travel separately."),
        ("q11", "What does the visitor see, if the page has   &amp;lt;   in it by mistake, because somebody escaped twice?\n  a) <   b) &lt;   c) nothing", "b", "D6: turn it back once, and only once."),
        ("q12", "Which one can start a script without the word script?\n  a) <img src=x onerror=...>   b) <b>...</b>   c) <p>...</p>", "a", "D6: why removing words isn't enough."),
        ("q13", "/account/close   closes your account, with a GET request. What can an attacker do?\n  a) nothing without your password   b) put the address into a link or a picture   c) read your account", "b", "D7: what may GET never do?"),
        ("q14", "An app uses the same token for all its visitors. Why is that a problem?\n  a) an attacker gets it by logging in as themselves   b) it's too short   c) it isn't a problem", "a", "D7: to whom does the token belong?"),
        ("q15", "The folder is   /srv/docs   . An app allows every path that starts with this text. Which one gets through, but isn't in the folder?\n  a) /srv/docs/a.txt   b) /srv/docs-old/a.txt   c) /etc/a.txt", "b", "D8: a text that starts the same isn't a folder."),
        ("q16", "Somebody uploads   ../index.html   as a picture. What protects the app best?\n  a) a new name, made by the app   b) a message that asks people to be nice   c) a bigger disk", "a", "D8: the visitor's name isn't needed at all."),
        ("q17", "Where does a secret code belong?\n  a) in the program, as a constant   b) in a comment   c) outside the program, for example in an environment variable", "c", "D9: who can read the program?"),
        ("q18", "One guess takes 0.0005 milliseconds with SHA-256, and 50 milliseconds with a slow hash. How many times longer does an attacker need?", "100000 | 100,000 | 100 000", "D9: divide the two times."),
        ("q19", "You found a hole in a real website by accident. What do you do?\n  a) look what else you can get   b) stop, and tell the owner   c) post it, so that everybody knows", "b", "3l: responsible disclosure."),
    ],
}


def check_facts() -> None:
    """Answers that a program can check."""
    def answer(questions, key):
        return next(q[2] for q in questions if q[0] == key).split(" | ")[0]
    parts = urlsplit("http://localhost:8080/book?title=dune")
    assert answer(QUIZ["D1_first_app"], "q1") == f"GET {parts.path}"
    assert answer(QUIZ["D1_first_app"], "q2") == dict(parse_qsl(parts.query))["title"]
    assert answer(QUIZ["D6_scripts"], "q1") == html.escape("<i>")
    assert answer(QUIZ["D8_files"], "q2") == "....//notes.txt".replace("../", "")
    assert answer(ASSESSMENT["a"], "q1") == dict(parse_qsl("id=8&lang=en"))["lang"]
    assert answer(ASSESSMENT["a"], "q11") == html.escape("<")
    assert html.unescape("&amp;lt;") == "&lt;"
    assert round(50 / 0.0005) == int(answer(ASSESSMENT["b"], "q18"))
    assert "/srv/docs-old/a.txt".startswith("/srv/docs") and not Path("/srv/docs-old/a.txt").is_relative_to("/srv/docs")
    db = web_lab.open_database("CREATE TABLE cats (name TEXT, pin TEXT); INSERT INTO cats VALUES ('zoe', '1'), ('tom', '2'), ('O''Brien', '3');")
    assert len(web_lab.query(db, "SELECT * FROM cats WHERE name = '{name}'".format(name="' OR 'a' = 'a"))) == 3
    assert len(web_lab.query(db, "SELECT * FROM cats WHERE name = '{}' AND pin = '{}'".format("zoe' --", "wrong"))) == 1
    assert web_lab.query(db, "SELECT * FROM cats WHERE name = ?", ["' OR 1=1 --"]) == []
    assert len(web_lab.query(db, "SELECT * FROM cats WHERE name = ?", ["O'Brien"])) == 1


def main() -> None:
    check_facts()
    for root, reference in ((COURSE, False), (HERE, True)):
        for folder, questions in QUIZ.items():
            write(root, f"{T}/{folder}/quiz.txt", answers_file(folder.split("_")[0], questions, reference))
        write(root, f"{T}/D10_shop/triage.txt", answers_file("D10", TRIAGE, reference))
        for version, questions in ASSESSMENT.items():
            assert all(": " in hint[:5] for *_, hint in questions)
            write(root, f"{T}/D11_assessment/quiz_{version}.txt", answers_file("D11", questions, reference))
    print(f"wrote {len(QUIZ)} quizzes, the triage and {len(ASSESSMENT)} versions of the assessment into {COURSE} and {HERE}")


if __name__ == "__main__":
    main()
