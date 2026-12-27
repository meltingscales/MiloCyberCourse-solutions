"""Generate trackG-sql's query files and quizzes into BOTH repos (deterministic).

    python tools/gen_trackG.py ../MiloCyberCourse

QUERIES holds each task and its reference query; the parts between [[ ]] are what the learner fills in. QUIZZES has the questions,
in the format of gen_course01.py. The practice databases come from the course repo: `python3 grader/trackg_data.py` there.
Re-running it overwrites these files, so run it only on upstream, never on a learner's fork.
"""
import re
import sys
from pathlib import Path

from gen_course01 import SOL, answers_file, write

COURSE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else SOL.parent / "MiloCyberCourse"
T = "courses/trackG-sql"

QUERIES = {
    "G1_select/1_people.sql": ("The name and team of every person. Table: people. Columns, in this order: name, team",
                               "SELECT name, [[team]]\nFROM people;"),
    "G1_select/2_first_computers.sql": ("The first 5 computers. Table: computers. Columns: name, os",
                                        "SELECT [[name, os]]\nFROM computers\nLIMIT [[5]];"),
    "G1_select/3_teams.sql": ("Every team once, without repeats. Table: people. Column: team",
                              "SELECT [[DISTINCT team]]\nFROM [[people]];"),
    "G2_where_order/1_low_disk.sql": ("Computers with less than 20 GB free. Table: computers. Columns: name, disk_free_gb",
                                      "SELECT name, disk_free_gb\nFROM computers\nWHERE [[disk_free_gb < 20]];"),
    "G2_where_order/2_high_priority.sql": (
        "High-priority tickets, the one that took the most hours first. Same hours? Then the lowest id first.\nTable: tickets. Columns: id, hours",
        "SELECT id, hours\nFROM tickets\nWHERE [[priority = 'high']]\nORDER BY [[hours DESC, id]];"),
    "G2_where_order/3_no_owner.sql": ("Computers that nobody owns. Table: computers. Column: name\nWrite the whole query yourself.",
                                      "[[SELECT name\nFROM computers\nWHERE owner_id IS NULL]];"),
    "G3_group/1_totals.sql": ("One row about all tickets together: how many there are, their total hours, and their average hours.\nTable: tickets",
                              "SELECT COUNT(*), [[SUM(hours)]], [[AVG(hours)]]\nFROM tickets;"),
    "G3_group/2_per_category.sql": (
        "How many tickets each category has, the biggest number first. Same number? Then by category, A to Z.\nTable: tickets. Columns: category, the number of tickets",
        "SELECT category, COUNT(*) AS how_many\nFROM tickets\nGROUP BY [[category]]\nORDER BY [[how_many DESC, category]];"),
    "G3_group/3_time_eaters.sql": (
        "The categories that took MORE than 10 hours in total. Table: tickets. Columns: category, total hours\nWrite the whole query yourself.",
        "[[SELECT category, SUM(hours) AS total\nFROM tickets\nGROUP BY category\nHAVING SUM(hours) > 10]];"),
    "G4_join/1_owners.sql": ("Each computer that has an owner, with the owner's name. Columns: the computer's name, the person's name",
                             "SELECT computers.name, people.name\nFROM computers\nJOIN people ON [[computers.owner_id = people.id]];"),
    "G4_join/2_ticket_computers.sql": (
        "The high-priority tickets, with the name of the computer. Columns: the ticket's id, the computer's name, category",
        "SELECT tickets.id, [[computers.name]], category\nFROM tickets\nJOIN [[computers ON tickets.computer_id = computers.id]]\nWHERE priority = 'high';"),
    "G4_join/3_team_hours.sql": (
        "The total ticket hours of each team: the team of the person who owns the ticket's computer.\nColumns: team, total hours. You need all three tables: tickets, computers, people.",
        "SELECT team, SUM(hours)\nFROM tickets\n[[JOIN computers ON tickets.computer_id = computers.id\nJOIN people ON computers.owner_id = people.id\nGROUP BY team]];"),
    "G5_left_join/1_all_computers.sql": (
        "EVERY computer with its owner's name, or 'nobody' if it has no owner. Columns: the computer's name, the owner",
        "SELECT computers.name, COALESCE([[people.name, 'nobody']])\nFROM computers\n[[LEFT JOIN]] people ON computers.owner_id = people.id;"),
    "G5_left_join/2_no_computer.sql": ("The people who don't have a computer. Column: the person's name",
                                       "SELECT people.name\nFROM people\nLEFT JOIN computers ON computers.owner_id = people.id\nWHERE [[computers.id IS NULL]];"),
    "G5_left_join/3_tickets_per_computer.sql": (
        "EVERY computer with its number of tickets, including the computers with 0.\nColumns: the computer's name, the number of tickets. Write the whole query yourself.",
        "[[SELECT computers.name, COUNT(tickets.id)\nFROM computers\nLEFT JOIN tickets ON tickets.computer_id = computers.id\nGROUP BY computers.id]];"),
    "G6_text/1_clean_teams.sql": (
        "The number of old tickets per team. The team names are messy: remove the spaces around them and make them UPPERCASE first.\nTable: old_tickets. Columns: the clean team, the number of tickets",
        "SELECT [[UPPER(TRIM(team))]] AS clean_team, COUNT(*)\nFROM old_tickets\nGROUP BY clean_team;"),
    "G6_text/2_password_tickets.sql": (
        "The old tickets with the word password anywhere in the note. Table: old_tickets. Columns: id, note",
        "SELECT id, note\nFROM old_tickets\nWHERE note LIKE [['%password%']];"),
    "G6_text/3_domains.sql": (
        "How many old tickets came from each email domain (the part after the @), in lowercase.\nTable: old_tickets. Columns: the domain, the number of tickets",
        "SELECT LOWER([[SUBSTR(email, INSTR(email, '@') + 1)]]) AS domain, COUNT(*)\nFROM old_tickets\n[[GROUP BY domain]];"),
    "G7_casts/1_longest_first.sql": (
        "The old tickets, most hours first, sorted as NUMBERS. Same hours? Then the lowest id first.\nTable: old_tickets. Columns: id, the hours as a number",
        "SELECT id, CAST([[hours AS REAL]]) AS hours_number\nFROM old_tickets\nORDER BY [[hours_number DESC, id]];"),
    "G7_casts/2_total_cost.sql": (
        "The total cost of all old tickets. The costs look like $1,250.00: remove the $ and the comma, then turn them into numbers.\nTable: old_tickets. One column: the total, rounded to 2 decimals",
        "SELECT ROUND(SUM(CAST([[REPLACE(REPLACE(cost, '$', ''), ',', '') AS REAL]])), 2) AS total\nFROM old_tickets;"),
    "G7_casts/3_hours_open.sql": (
        "How many hours each old ticket was open, from opened to closed, rounded to 1 decimal. Table: old_tickets.\nColumns: id, the hours it was open. Write the whole query yourself.",
        "[[SELECT id, ROUND((julianday(closed) - julianday(opened)) * 24, 1) AS hours_open\nFROM old_tickets]];"),
    "G8_auto_shop/1_wait_times.sql": (
        "Customers complain about waiting. For each kind of job: the average number of hours from drop-off to pick-up,\nrounded to 1 decimal, the longest wait first. Leave out cars that are still in the shop.\nTable: jobs. Columns: kind, average wait",
        "[[SELECT kind, ROUND(AVG((julianday(picked_up) - julianday(dropped_off)) * 24), 1) AS wait\nFROM jobs\nWHERE picked_up IS NOT NULL\nGROUP BY kind\nORDER BY wait DESC]];"),
    "G8_auto_shop/2_profit.sql": (
        "Does each job make money? Profit = the price, minus the hours times the mechanic's hourly_cost, minus the cost of all its parts.\nThe worst job first. Some jobs use no parts: they must be in the list too.\nTables: jobs, mechanics, parts. Columns: the job's id, kind, profit",
        "SELECT jobs.id, kind,\n       price - [[jobs.hours * hourly_cost]] - COALESCE(SUM([[parts.cost]]), 0) AS profit\nFROM jobs\n[[JOIN mechanics ON jobs.mechanic_id = mechanics.id\nLEFT JOIN parts ON parts.job_id = jobs.id\nGROUP BY jobs.id\nORDER BY profit]];"),
    "G8_auto_shop/3_busiest.sql": (
        "Who does the most work? Each mechanic's name, number of jobs and total hours, the most hours first.\nTables: jobs, mechanics. Columns: name, number of jobs, total hours",
        "[[SELECT name, COUNT(*), SUM(hours) AS total\nFROM jobs\nJOIN mechanics ON jobs.mechanic_id = mechanics.id\nGROUP BY mechanics.id\nORDER BY total DESC]];"),
    "G8_auto_shop/4_unpaid.sql": (
        "Who still has to pay? Cars that were picked up but not paid for, the highest price first.\nTables: jobs, cars, customers. Columns: the customer's name, plate, price",
        "[[SELECT customers.name, plate, price\nFROM jobs\nJOIN cars ON jobs.car_id = cars.id\nJOIN customers ON cars.customer_id = customers.id\nWHERE picked_up IS NOT NULL AND paid_on IS NULL\nORDER BY price DESC]];"),
}

QUIZZES = {
    "G1_select": [
        ("q1", "In a table about cars, what is ONE car?\n  a) a column   b) a row   c) a database   d) a query", "b", "The idea, part 1: a row is one thing, a column is one fact about every thing."),
        ("q2", "Which word says which TABLE to read from?", "from", "The idea, part 2."),
        ("q3", "What does the * mean in   SELECT * FROM cars ?\n  a) multiply   b) every column   c) only the first row   d) the best cars", "b", "The idea, part 2: it stands for all the columns."),
        ("q4", "A table has 1000 orders from 40 different cities. How many rows does   SELECT DISTINCT city FROM orders   give?", "40 | forty", "The idea, part 3: DISTINCT shows each different value once."),
    ],
    "G2_where_order": [
        ("q1", "Which part of a query decides which ROWS you get?\n  a) SELECT   b) FROM   c) WHERE   d) ORDER BY", "c", "The idea, part 1."),
        ("q2", "Which one finds the cars with an unknown color?\n  a) WHERE color = NULL   b) WHERE color IS NULL   c) WHERE color = 'NULL'   d) WHERE color = ''", "b", "The idea, part 3: nothing is ever equal to NULL."),
        ("q3", "You want the most expensive car first. What comes after ORDER BY price?", "desc", "The idea, part 2: the default is smallest first."),
        ("q4", "Which rows does   WHERE color = 'red' AND doors = 5   give?\n  a) all red cars and all cars with 5 doors   b) only red cars that have 5 doors   c) every car   d) none, ever", "b", "The idea, part 1: AND means both must be true."),
    ],
    "G3_group": [
        ("q1", "A table has 200 sales in 8 shops. How many rows does   SELECT shop, SUM(price) FROM sales GROUP BY shop   give?", "8 | eight", "The idea, part 2: one row per group."),
        ("q2", "Which function counts rows?\n  a) SUM   b) COUNT   c) AVG   d) MAX", "b", "The idea, part 1."),
        ("q3", "You only want shops that sold more than 1000 in total. Where does that condition go?\n  a) WHERE   b) HAVING   c) ORDER BY   d) SELECT", "b", "The idea, part 3: the total only exists after grouping."),
        ("q4", "You only want to count sales from November, per shop. Where does that condition go?\n  a) WHERE   b) HAVING   c) LIMIT   d) GROUP BY", "a", "The idea, part 3: it's about single rows, before grouping."),
    ],
    "G4_join": [
        ("q1", "What is a primary key?\n  a) the password of the database   b) a column that is different for every row, so it points at exactly one   c) the first row   d) the biggest number", "b", "The idea, part 1."),
        ("q2", "A pet has owner_id 7. Which owner is that?\n  a) the 7th pet   b) the owner whose id is 7   c) an owner with 7 pets   d) nobody", "b", "The idea, part 1: a foreign key holds another table's id."),
        ("q3", "Which word says how the rows of two tables match?", "on", "The idea, part 2: JOIN ... ON ..."),
        ("q4", "Both tables have a column called name. How do you ask for the one in owners?", "owners.name | select owners.name", "The idea, part 2: table, dot, column."),
        ("q5", "A pet has no owner (owner_id is NULL). Is it in the result of   pets JOIN owners ON pets.owner_id = owners.id ?\n  a) yes   b) no", "b", "The idea, part 3: a plain JOIN only keeps rows with a match."),
    ],
    "G5_left_join": [
        ("q1", "What does LEFT JOIN do that JOIN doesn't?\n  a) it's faster   b) it keeps every row of the first table, even without a match   c) it sorts the rows   d) it removes repeats", "b", "The idea, part 1."),
        ("q2", "A pet without an owner is in a LEFT JOIN result. What is in its owners.name column?", "null", "The idea, part 1: the empty side is filled with it."),
        ("q3", "What does   COALESCE(NULL, 'unknown')   give?", "unknown", "The idea, part 3: the first value that isn't NULL."),
        ("q4", "Owners LEFT JOIN pets, one row per owner. An owner has no pets. What does COUNT(pets.id) give for them?", "0 | zero", "The idea, part 4: COUNT(column) skips NULL."),
        ("q5", "And what would COUNT(*) give for that same owner?", "1 | one", "The idea, part 4: COUNT(*) counts the row itself, even when it's half empty."),
    ],
    "G6_text": [
        ("q1", "What does   UPPER(TRIM('  it '))   give?", "it", "The idea, part 1: work from the inside out. TRIM first, then UPPER."),
        ("q2", "Which one finds every name that STARTS with Ma?\n  a) LIKE 'Ma'   b) LIKE '%Ma'   c) LIKE 'Ma%'   d) = 'Ma%'", "c", "The idea, part 2: % stands for any text, also none."),
        ("q3", "What does   'PC-' || '7'   give?", "pc-7", "The idea, part 1: || glues texts together."),
        ("q4", "What does   SUBSTR('router-12', 8)   give?", "12", "The idea, part 3: from the 8th character to the end."),
        ("q5", "Why clean up text before you GROUP BY it?\n  a) it's prettier   b) ' IT' and 'it' would count as two different groups   c) SQL refuses spaces   d) to save disk space", "b", "The idea, part 1."),
    ],
    "G7_casts": [
        ("q1", "Sorted as TEXT, smallest first: which comes first, '9' or '10'?", "10 | '10'", "The idea, part 1: text is compared character by character, and 1 comes before 9."),
        ("q2", "Which one turns the text '42' into a whole number?\n  a) NUMBER('42')   b) CAST('42' AS INTEGER)   c) '42' + INTEGER   d) ROUND('42')", "b", "The idea, part 1."),
        ("q3", "What does   SELECT 7 / 2   give in SQLite?", "3", "The idea, part 3: whole number divided by whole number stays whole."),
        ("q4", "What does   CAST('$50' AS REAL)   give in SQLite?\n  a) 50.0   b) 0.0   c) an error   d) NULL", "b", "The idea, part 2: it stops at the first character that isn't part of a number."),
        ("q5", "julianday(b) - julianday(a) is 0.5. How many hours are between a and b?", "12 | 12 hours | twelve", "The idea, part 4: the difference is in days."),
    ],
    "G8_auto_shop": None,  # filled in below: its answers come from the data
}


def shop_quiz() -> list[tuple[str, str, str, str]]:
    sys.path.insert(0, str(COURSE / "grader"))
    import sqlrun
    import trackg_data
    db = sqlrun.open_db(trackg_data.build("shop", 0))

    def rows(name: str) -> list[tuple]:
        return sqlrun.run(db, reference(QUERIES[f"G8_auto_shop/{name}.sql"][1]))[1]

    waits, profits, busy, unpaid = rows("1_wait_times"), rows("2_profit"), rows("3_busiest"), rows("4_unpaid")
    owed = sum(r[2] for r in unpaid)
    return [
        ("q1", "Which kind of job has the longest average wait?", waits[0][0], "The first row of 1_wait_times.sql."),
        ("q2", "How many jobs LOST money (a profit below 0)?", str(sum(r[2] < 0 for r in profits)), "Count the negative rows at the top of 2_profit.sql."),
        ("q3", "Which mechanic worked the most hours? (the full name)", busy[0][0], "The first row of 3_busiest.sql."),
        ("q4", "How much money is still owed in total? (just the number)", f"{owed:.0f} | {owed:.1f} | {owed:.2f} | ${owed:.0f}", "Add up the prices of 4_unpaid.sql, or let SUM do it."),
        ("q5", "Why does 2_profit.sql need a LEFT JOIN for the parts?\n  a) it's faster   b) a plain JOIN would leave out the jobs without parts   c) parts have no id   d) to sort the result", "b", "G5: a plain JOIN only keeps rows with a match."),
        ("q6", "The owner says: \"Fire the mechanic with the fewest hours.\" What is the best reply?\n  a) \"Right away.\"   b) \"The hours alone don't say why: maybe they work part-time or were given fewer jobs. Let's look first.\"   c) \"SQL says so.\"", "b", "A query says what happened, not why."),
    ]


def reference(query: str) -> str:
    return query.replace("[[", "").replace("]]", "")


def main() -> None:
    for rel, (task, query) in QUERIES.items():
        comment = "".join(f"-- {line}\n" for line in task.splitlines())
        write(COURSE, f"{T}/{rel}", comment + re.sub(r"\[\[.*?\]\]", "FILLMEIN", query, flags=re.S) + "\n")
        write(SOL, f"{T}/{rel}", comment + reference(query) + "\n")
    for folder, questions in QUIZZES.items():
        questions = questions or shop_quiz()
        write(COURSE, f"{T}/{folder}/quiz.txt", answers_file(folder.split("_")[0], questions, reference=False))
        write(SOL, f"{T}/{folder}/quiz.txt", answers_file(folder.split("_")[0], questions, reference=True))
    print(f"wrote {len(QUERIES)} queries and {len(QUIZZES)} quizzes into {COURSE} and {SOL}")


if __name__ == "__main__":
    main()
