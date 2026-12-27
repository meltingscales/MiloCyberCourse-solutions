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
    "G9_fishery/1_yields.sql": (
        "The yield table: how many kilos of each species were caught in each season. The weights are text, like '1,250 kg'.\nSort by species, then season, A to Z. Tables: catches, trips, species. Columns: species name, season, kilos",
        "[[SELECT species.name, season, SUM(CAST(REPLACE(weight, ',', '') AS REAL)) AS kilos\nFROM catches\nJOIN trips ON catches.trip_id = trips.id\nJOIN species ON catches.species_id = species.id\nGROUP BY species.name, season\nORDER BY species.name, season]];"),
    "G9_fishery/2_quota.sql": (
        "How much of its quota is used up, for EVERY species, also one that nobody caught (that's 0, not NULL).\nThe highest percentage first. Tables: species, catches.\nColumns: species name, the percentage of quota_kg that was caught, rounded to 1 decimal",
        "[[SELECT species.name, ROUND(100 * COALESCE(SUM(CAST(REPLACE(weight, ',', '') AS REAL)), 0) / quota_kg, 1) AS used\nFROM species\nLEFT JOIN catches ON catches.species_id = species.id\nGROUP BY species.id\nORDER BY used DESC]];"),
    "G9_fishery/3_per_hour.sql": (
        "How many kilos each boat catches per hour at sea: all its kilos divided by all its hours, rounded to 1 decimal.\nOnly count the trips that sent in a report. The best boat first. Columns: boat name, kilos per hour\nStep 1 (the WITH part): one row per trip, with its total kilos. Step 2: join that with trips and boats.",
        "WITH per_trip AS (\n  SELECT trip_id, [[SUM(CAST(REPLACE(weight, ',', '') AS REAL))]] AS kilos\n  FROM catches\n  [[GROUP BY trip_id]]\n)\nSELECT boats.name, ROUND(SUM(kilos) / SUM([[(julianday(returned) - julianday(departed)) * 24]]), 1) AS per_hour\nFROM trips\nJOIN per_trip ON [[per_trip.trip_id = trips.id]]\nJOIN boats ON trips.boat_id = boats.id\n[[GROUP BY boats.id\nORDER BY per_hour DESC]];"),
    "G9_fishery/4_no_report.sql": (
        "The trips that didn't send in a report: they have no rows in catches. Sort by the trip's id.\nTables: trips, boats, catches. Columns: the trip's id, boat name, returned",
        "[[SELECT trips.id, boats.name, returned\nFROM trips\nJOIN boats ON trips.boat_id = boats.id\nLEFT JOIN catches ON catches.trip_id = trips.id\nWHERE catches.id IS NULL\nORDER BY trips.id]];"),
    "G10_login_audit/1_most_failed.sql": (
        "The usernames with 5 or more failed logins, the most first. Same number? Then A to Z.\nThe usernames were typed by hand, so make them lowercase first. Table: logins. Columns: username in lowercase, failed logins",
        "[[SELECT LOWER(username) AS who, COUNT(*) AS failures\nFROM logins\nWHERE result = 'failed'\nGROUP BY who\nHAVING COUNT(*) >= 5\nORDER BY failures DESC, who]];"),
    "G10_login_audit/2_guessed.sql": (
        "Did somebody guess a password? Find each successful login that had 5 or more failed logins of the same username\nin the hour before it. Table: logins, twice: once as good, once as bad.\nColumns: the good login's id, its logged_at, its source, the number of failed logins in that hour",
        "SELECT good.id, good.logged_at, good.source, COUNT(*)\nFROM logins AS good\nJOIN logins AS bad ON LOWER(bad.username) = LOWER([[good.username]])\nWHERE good.result = 'ok'\n  AND bad.result = [['failed']]\n  AND bad.logged_at < [[good.logged_at]]\n  AND (julianday(good.logged_at) - julianday([[bad.logged_at]])) * 24 < [[1]]\nGROUP BY good.id\n[[HAVING COUNT(*) >= 5]];"),
    "G10_login_audit/3_left.sql": (
        "Successful logins by people who had already left: the DAY of the login is after left_on.\nlogged_at has a time in it (2026-11-20 08:15), left_on doesn't (2026-11-20): cut off the time before you compare.\nTables: logins, accounts, staff. Columns: the person's name, logged_at, source",
        "[[SELECT staff.name, logged_at, source\nFROM logins\nJOIN accounts ON LOWER(logins.username) = accounts.username\nJOIN staff ON accounts.staff_id = staff.id\nWHERE result = 'ok' AND SUBSTR(logged_at, 1, 10) > left_on]];"),
    "G10_login_audit/4_one_source.sql": (
        "Addresses that failed to log in on 3 or more DIFFERENT usernames. Capitals don't make a username different.\nThe most usernames first. Table: logins. Columns: source, the number of different usernames",
        "[[SELECT source, COUNT(DISTINCT LOWER(username)) AS names\nFROM logins\nWHERE result = 'failed'\nGROUP BY source\nHAVING COUNT(DISTINCT LOWER(username)) >= 3\nORDER BY names DESC]];"),
    "G11_patches/1_missing.sql": (
        "Every critical patch that is missing on a computer. The capitals in severity differ: use LOWER.\nTables: computers, patches, installed. Columns: the computer's name, the patch's name",
        "SELECT computers.name, patches.name\nFROM computers\nCROSS JOIN [[patches]]\nLEFT JOIN installed ON installed.computer_id = computers.id AND [[installed.patch_id = patches.id]]\nWHERE LOWER(severity) = [['critical'\n  AND installed.patch_id IS NULL]];"),
    "G11_patches/2_overdue.sql": (
        "Critical patches have to be installed within 14 days after their release. Pretend that today is 2026-12-01.\nWhich missing ones are overdue, and by how many days? (Released 20 days ago is 6 days overdue.)\nThe longest overdue first. Same number? Then by computer, then by patch. Columns: the computer's name, the patch's name, days overdue",
        "[[SELECT computers.name, patches.name, julianday('2026-12-01') - julianday(released) - 14 AS overdue\nFROM computers\nCROSS JOIN patches\nLEFT JOIN installed ON installed.computer_id = computers.id AND installed.patch_id = patches.id\nWHERE LOWER(severity) = 'critical'\n  AND installed.patch_id IS NULL\n  AND julianday('2026-12-01') - julianday(released) > 14\nORDER BY overdue DESC, computers.name, patches.name]];"),
    "G11_patches/3_departments.sql": (
        "Which department is the most at risk? For EVERY department: its number of computers, its number of missing critical patches,\nand the missing patches per computer, rounded to 1 decimal. The highest per computer first.\nStep 1 (the WITH part) is your first query, with the computer's id. Watch out: whole number / whole number stays whole.",
        "WITH missing AS (\n  SELECT computers.id AS computer_id\n  FROM computers\n  [[CROSS JOIN patches\n  LEFT JOIN installed ON installed.computer_id = computers.id AND installed.patch_id = patches.id\n  WHERE LOWER(severity) = 'critical' AND installed.patch_id IS NULL]]\n)\nSELECT department, COUNT(DISTINCT computers.id), COUNT(missing.computer_id),\n       ROUND([[1.0 * COUNT(missing.computer_id) / COUNT(DISTINCT computers.id)]], 1) AS per_computer\nFROM computers\n[[LEFT JOIN missing ON missing.computer_id = computers.id\nGROUP BY department\nORDER BY per_computer DESC]];"),
    "G11_patches/4_nobody.sql": (
        "Computers that nobody owns AND that miss at least one critical patch: nobody will fix these by themselves.\nThe most missing patches first. Same number? Then by name. Columns: the computer's name, the number of missing critical patches",
        "[[SELECT computers.name, COUNT(*) AS missing\nFROM computers\nCROSS JOIN patches\nLEFT JOIN installed ON installed.computer_id = computers.id AND installed.patch_id = patches.id\nWHERE owner IS NULL AND LOWER(severity) = 'critical' AND installed.patch_id IS NULL\nGROUP BY computers.id\nORDER BY missing DESC, computers.name]];"),
    "G12_assessment/a1_long_books.sql": (
        "Books with more than 300 pages, the longest first. Same length? Then by title. Columns: title, pages",
        "[[SELECT title, pages\nFROM books\nWHERE pages > 300\nORDER BY pages DESC, title]];"),
    "G12_assessment/a2_big_genres.sql": (
        "The genres with more than 3 books. Columns: genre, the number of books",
        "[[SELECT genre, COUNT(*)\nFROM books\nGROUP BY genre\nHAVING COUNT(*) > 3]];"),
    "G12_assessment/a3_loans_per_genre.sql": (
        "How many times books of each genre were borrowed. Columns: genre, the number of loans",
        "[[SELECT genre, COUNT(*)\nFROM loans\nJOIN books ON loans.book_id = books.id\nGROUP BY genre]];"),
    "G12_assessment/a4_never_borrowed.sql": (
        "The members who never borrowed a book. Column: name",
        "[[SELECT name\nFROM members\nLEFT JOIN loans ON loans.member_id = members.id\nWHERE loans.id IS NULL]];"),
    "G12_assessment/a5_fines_per_member.sql": (
        "The total of each member's old fines, rounded to 2 decimals. Clean the names first: no spaces around them, all UPPERCASE.\nTable: old_fines. Columns: the clean name, the total",
        "[[SELECT UPPER(TRIM(member)) AS who, ROUND(SUM(CAST(REPLACE(REPLACE(amount, '$', ''), ',', '') AS REAL)), 2)\nFROM old_fines\nGROUP BY who]];"),
    "G12_assessment/a6_reading_time.sql": (
        "How many days books of each genre stay away on average, rounded to 1 decimal, the longest first. Only loans that came back.\nColumns: genre, the average number of days",
        "[[SELECT genre, ROUND(AVG(julianday(returned) - julianday(borrowed)), 1) AS days\nFROM loans\nJOIN books ON loans.book_id = books.id\nWHERE returned IS NOT NULL\nGROUP BY genre\nORDER BY days DESC]];"),
    "G12_assessment/b1_new_members.sql": (
        "Members who joined on 2026-01-01 or later, the newest first. Same day? Then by name. Columns: name, joined",
        "[[SELECT name, joined\nFROM members\nWHERE joined >= '2026-01-01'\nORDER BY joined DESC, name]];"),
    "G12_assessment/b2_big_cities.sql": (
        "The cities with more than 3 members. Columns: city, the number of members",
        "[[SELECT city, COUNT(*)\nFROM members\nGROUP BY city\nHAVING COUNT(*) > 3]];"),
    "G12_assessment/b3_loans_per_city.sql": (
        "How many times members from each city borrowed a book. Columns: city, the number of loans",
        "[[SELECT city, COUNT(*)\nFROM loans\nJOIN members ON loans.member_id = members.id\nGROUP BY city]];"),
    "G12_assessment/b4_dusty_books.sql": (
        "The books that nobody ever borrowed. Column: title",
        "[[SELECT title\nFROM books\nLEFT JOIN loans ON loans.book_id = books.id\nWHERE loans.id IS NULL]];"),
    "G12_assessment/b5_lost_books.sql": (
        "The total of all old fines with the word lost anywhere in the note, rounded to 2 decimals. Table: old_fines. One column: the total",
        "[[SELECT ROUND(SUM(CAST(REPLACE(REPLACE(amount, '$', ''), ',', '') AS REAL)), 2)\nFROM old_fines\nWHERE note LIKE '%lost%']];"),
    "G12_assessment/b6_long_loans.sql": (
        "The loans that took more than 21 days, the longest first. Same number of days? Then the lowest id first. Only loans that came back.\nColumns: the loan's id, the number of days",
        "[[SELECT id, julianday(returned) - julianday(borrowed) AS days\nFROM loans\nWHERE julianday(returned) - julianday(borrowed) > 21\nORDER BY days DESC, id]];"),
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
    "G12_assessment/quiz_a.txt": [
        ("q1", "Which part of a query decides which COLUMNS you get?\n  a) SELECT   b) FROM   c) WHERE   d) LIMIT", "a", "G1: SELECT picks columns, WHERE picks rows."),
        ("q2", "A shop has 5000 orders from 12 countries. How many rows does   SELECT DISTINCT country FROM orders   give?", "12 | twelve", "G1: each different value once."),
        ("q3", "Which condition finds orders that have no delivery date yet?\n  a) delivered = NULL   b) delivered IS NULL   c) delivered = 0   d) delivered = ''", "b", "G2: nothing is ever equal to NULL."),
        ("q4", "Which word after a column in ORDER BY puts the biggest first?", "desc", "G2: smallest first is the default."),
        ("q5", "300 orders, 12 countries. How many rows does   SELECT country, COUNT(*) FROM orders GROUP BY country   give?", "12 | twelve", "G3: one row per group."),
        ("q6", "\"Only countries with more than 20 orders.\" Where does that condition go?\n  a) WHERE   b) HAVING   c) ORDER BY   d) SELECT", "b", "G3: the count only exists after grouping."),
        ("q7", "What does a foreign key hold?\n  a) a password   b) the id of a row in another table   c) the name of a table   d) the number of rows", "b", "G4: it points at a row somewhere else."),
        ("q8", "orders JOIN customers gives 40 times more rows than there are orders. What is the most likely mistake?\n  a) a missing or wrong ON   b) a missing ORDER BY   c) too many columns   d) the database is broken", "a", "G4: without a good ON, every row is paired with every other row."),
        ("q9", "You want a list of ALL customers, with their orders if they have any. What do you need?\n  a) customers JOIN orders   b) customers LEFT JOIN orders   c) orders LEFT JOIN customers   d) two databases", "b", "G5: LEFT JOIN keeps every row of the first table."),
        ("q10", "Which function shows 'unknown' instead of NULL?", "coalesce | coalesce()", "G5: it gives the first value that isn't NULL."),
        ("q11", "What does   LOWER(TRIM('  Rome '))   give?", "rome", "G6: from the inside out: TRIM, then LOWER."),
        ("q12", "Which pattern finds every file name that ENDS with .exe?\n  a) LIKE '.exe%'   b) LIKE '%.exe'   c) LIKE '.exe'   d) = '%.exe'", "b", "G6: % stands for any text, and here it comes before the ending."),
        ("q13", "The column price is TEXT. Sorted from small to big, which comes first: '100' or '20'?", "100 | '100'", "G7: text is compared character by character."),
        ("q14", "What does   SELECT 9 / 2   give in SQLite?", "4", "G7: whole number divided by whole number stays whole."),
        ("q15", "WITH totals AS (SELECT ...)  What is totals after that?\n  a) a new table saved in the database   b) a name for that result, usable as a table in this query   c) a column   d) a backup", "b", "G9: WITH names a step; nothing is saved."),
        ("q16", "How do you find computers that SHOULD have a patch but don't?\n  a) COUNT the installed patches   b) make every computer + patch pair, LEFT JOIN what is installed, keep the empty ones   c) ORDER BY patch   d) you can't with SQL", "b", "G11: first list what should be there, then look for the gaps."),
        ("q17", "One address fails to log in once on each of 30 different accounts. What does that look like?\n  a) 30 people with typos   b) one person trying a common password on many accounts   c) a broken keyboard   d) a normal Monday", "b", "G10: password spraying. One failure per account stays under the radar."),
        ("q18", "What is a running program called? (one word)", "process | a process", "0d: a program is a file; when it runs, it's a process."),
        ("q19", "You're in C:\\milo\\course. Which path is relative?\n  a) C:\\milo\\notes.txt   b) ..\\notes.txt   c) C:\\   d) D:\\notes.txt", "b", "1c: a relative path starts from the current folder."),
        ("q20", "Which is the safest account for everyday work?\n  a) administrator   b) a standard user   c) a shared account   d) somebody else's", "b", "0e: use only the rights you need."),
    ],
    "G12_assessment/quiz_b.txt": [
        ("q1", "Which part of a query says which TABLE to read?\n  a) SELECT   b) FROM   c) WHERE   d) AS", "b", "G1: FROM names the table."),
        ("q2", "What does LIMIT 10 do?\n  a) only values under 10   b) at most 10 columns   c) at most 10 rows   d) it stops after 10 seconds", "c", "G1: it keeps the first rows of the result."),
        ("q3", "Which rows does   WHERE city = 'Rome' OR city = 'Oslo'   give?\n  a) rows from either city   b) no rows: a city can't be both   c) only Rome   d) every row", "a", "G2: OR needs at least one of them to be true."),
        ("q4", "color is NULL in 3 of 10 rows, and 'red' in 2. How many rows does   WHERE color = NULL   give?", "0 | zero | none", "G2: = NULL never finds anything. Use IS NULL."),
        ("q5", "Which function adds up a column?\n  a) COUNT   b) SUM   c) AVG   d) ADD", "b", "G3: COUNT counts rows, SUM adds values."),
        ("q6", "\"Count only this year's orders, per country.\" Where does 'only this year' go?\n  a) WHERE   b) HAVING   c) GROUP BY   d) LIMIT", "a", "G3: it's about single rows, before grouping."),
        ("q7", "Which column is different for every row of a table?\n  a) the foreign key   b) the primary key   c) the first text column   d) none", "b", "G4: that's what makes it a primary key."),
        ("q8", "orders has customer_id. Which ON is right for   orders JOIN customers ?\n  a) orders.id = customers.id   b) orders.customer_id = customers.id   c) orders.customer_id = customers.name   d) customers.id = 1", "b", "G4: the foreign key of one, the primary key of the other."),
        ("q9", "How do you find customers WITHOUT orders?\n  a) JOIN orders, WHERE orders.id = 0   b) LEFT JOIN orders, WHERE orders.id IS NULL   c) JOIN orders, ORDER BY orders.id   d) COUNT(*) = 0 in WHERE", "b", "G5: keep everybody, then look for the empty side."),
        ("q10", "customers LEFT JOIN orders, one row per customer. Which one gives 0 for a customer without orders?\n  a) COUNT(*)   b) COUNT(orders.id)   c) both   d) neither", "b", "G5: COUNT(column) skips NULL, COUNT(*) counts the row."),
        ("q11", "What does   REPLACE('2026/12/01', '/', '-')   give?", "2026-12-01", "G6: every / becomes a -."),
        ("q12", "What does   SUBSTR('ticket-88', INSTR('ticket-88', '-') + 1)   give?", "88", "G6: everything after the dash."),
        ("q13", "Which one turns the text '7.5' into a decimal number?\n  a) CAST('7.5' AS REAL)   b) CAST('7.5' AS TEXT)   c) ROUND('7.5')   d) REAL '7.5'", "a", "G7: CAST(value AS type)."),
        ("q14", "What does   CAST('1,500' AS REAL)   give in SQLite?\n  a) 1500.0   b) 1.0   c) an error   d) NULL", "b", "G7: it stops at the comma, without any error."),
        ("q15", "A trip of 10 hours has 3 rows in catches. You join them and take SUM(hours). What do you get for this trip?", "30 | 30 hours | 30.0", "G9: the trip is repeated once per catch, and its hours too."),
        ("q16", "logins AS good JOIN logins AS bad: why the two names?\n  a) it makes a copy on disk   b) the same table is used twice, and the names tell the two apart   c) it's faster   d) for nicer output", "b", "G10: a table joined with itself."),
        ("q17", "A query shows a login at 3 a.m. after 12 failures. What do you do first?\n  a) accuse the owner of the account   b) delete the account   c) look closer and ask: it's a reason to investigate, not proof   d) nothing", "c", "G10: a query says what happened, not who or why."),
        ("q18", "What does a file's extension tell Windows?\n  a) which program opens it   b) who made it   c) how old it is   d) that it's safe", "a", "0b: and a wrong extension can hide what a file really is."),
        ("q19", "Which command shows the folder you're in?\n  a) cd ..   b) pwd   c) ls   d) mkdir", "b", "1b: print working directory."),
        ("q20", "The terminal says a command is not recognized. What is the FIRST thing to check?\n  a) reinstall Windows   b) the spelling   c) buy a new PC   d) turn off the antivirus", "b", "0f and 1f: a typo first, then whether it's installed and on the PATH."),
    ],
}


def data_quizzes() -> dict[str, list[tuple[str, str, str, str]]]:
    """The projects' questions: their answers come from the reference queries on the shipped data."""
    sys.path.insert(0, str(COURSE / "grader"))
    import sqlrun
    import trackg_data

    def rows(folder: str, database: str, *names: str) -> list[list[tuple]]:
        db = sqlrun.open_db(trackg_data.build(database, 0))
        return [sqlrun.run(db, reference(QUERIES[f"{folder}/{name}.sql"][1]))[1] for name in names]

    waits, profits, busy, unpaid = rows("G8_auto_shop", "shop", "1_wait_times", "2_profit", "3_busiest", "4_unpaid")
    owed = sum(r[2] for r in unpaid)
    yields, quota, rates, silent = rows("G9_fishery", "fishery", "1_yields", "2_quota", "3_per_hour", "4_no_report")
    best = max(yields, key=lambda r: r[2])
    assert sum(r[2] == best[2] for r in yields) == 1
    failed, guessed, left, sprayed = rows("G10_login_audit", "logins", "1_most_failed", "2_guessed", "3_left", "4_one_source")
    assert len(guessed) == len(left) == len(sprayed) == 1
    missing, overdue, rooms, nobody = rows("G11_patches", "patches", "1_missing", "2_overdue", "3_departments", "4_nobody")
    return {
        "G8_auto_shop": [
            ("q1", "Which kind of job has the longest average wait?", waits[0][0], "The first row of 1_wait_times.sql."),
            ("q2", "How many jobs LOST money (a profit below 0)?", str(sum(r[2] < 0 for r in profits)), "Count the negative rows at the top of 2_profit.sql."),
            ("q3", "Which mechanic worked the most hours? (the full name)", busy[0][0], "The first row of 3_busiest.sql."),
            ("q4", "How much money is still owed in total? (just the number)", f"{owed:.0f} | {owed:.1f} | {owed:.2f} | ${owed:.0f}", "Add up the prices of 4_unpaid.sql, or let SUM do it."),
            ("q5", "Why does 2_profit.sql need a LEFT JOIN for the parts?\n  a) it's faster   b) a plain JOIN would leave out the jobs without parts   c) parts have no id   d) to sort the result", "b", "G5: a plain JOIN only keeps rows with a match."),
            ("q6", "The owner says: \"Fire the mechanic with the fewest hours.\" What is the best reply?\n  a) \"Right away.\"   b) \"The hours alone don't say why: maybe they work part-time or were given fewer jobs. Let's look first.\"   c) \"SQL says so.\"", "b", "A query says what happened, not why."),
        ],
        "G9_fishery": [
            ("q1", "Which species was caught the most in a single season? (its name)", best[0], "Look for the biggest number in 1_yields.sql."),
            ("q2", "How many species went OVER their quota (more than 100%)?", str(sum(r[1] > 100 for r in quota)), "The top rows of 2_quota.sql."),
            ("q3", "Which boat catches the most per hour at sea?", rates[0][0], "The first row of 3_per_hour.sql."),
            ("q4", "How many trips didn't send in a report?", str(len(silent)), "The number of rows of 4_no_report.sql."),
            ("q5", "Why does 3_per_hour.sql make one row per TRIP before it joins?\n  a) to sort the trips   b) a trip with 3 catches would appear 3 times, and its hours would be counted 3 times   c) WITH is faster   d) the weights are text", "b", "The idea, part 2: rows that repeat make sums too big."),
            ("q6", "Some trips didn't report. What does that mean for the quota percentages?\n  a) nothing   b) the real percentages may be higher than these   c) they're exactly right   d) the real ones must be lower", "b", "Fish that nobody reported isn't in the data. Missing data has consequences."),
        ],
        "G10_login_audit": [
            ("q1", "Which username has the most failed logins? (lowercase)", failed[0][0], "The first row of 1_most_failed.sql."),
            ("q2", "From which IP address did somebody log in after a lot of failures?", guessed[0][2], "The source in 2_guessed.sql."),
            ("q3", "Whose account was used after they left? (the full name)", left[0][0], "3_left.sql."),
            ("q4", "Which IP address tried many different accounts?", sprayed[0][0], "4_one_source.sql."),
            ("q5", "Trying ONE common password on MANY accounts is called password spraying. Why do attackers do that?\n  a) it's more fun   b) one failure per account doesn't lock it and hardly stands out   c) it needs no internet   d) passwords are the same everywhere", "b", "Most systems lock an account after several failures on that one account."),
            ("q6", "You're sure an account was taken over. What is the best first step?\n  a) tell whoever is responsible, block the account, and keep the logs   b) delete the logs   c) log in to it yourself to check   d) wait and see", "a", "Stop the damage, keep the evidence, and don't work alone."),
        ],
        "G11_patches": [
            ("q1", "How many computer + critical patch pairs are missing? (the number of rows)", str(len(missing)), "The row count under 1_missing.sql."),
            ("q2", "How many days is the longest overdue patch overdue?", f"{overdue[0][2]:.0f} | {overdue[0][2]:.1f} | {overdue[0][2]:.0f} days", "The first row of 2_overdue.sql."),
            ("q3", "Which department has the most missing critical patches PER COMPUTER?", rooms[0][0], "The first row of 3_departments.sql."),
            ("q4", "How many computers without an owner miss a critical patch?", str(len(nobody)), "The number of rows of 4_nobody.sql."),
            ("q5", "Why compare departments per computer, and not just by their total?\n  a) a big department has more missing patches just because it has more computers   b) totals are always wrong   c) SQL can't add   d) it looks better", "a", "A fair comparison needs the same size: per computer, per hour, per person."),
            ("q6", "Why does a missing patch have no row in the table installed?\n  a) somebody deleted it   b) the table lists what IS there, so you have to build the list of what SHOULD be there yourself   c) it's a mistake in the data   d) it's NULL", "b", "The idea, part 1: a database can't show you what was never written down."),
        ],
    }


def reference(query: str) -> str:
    return query.replace("[[", "").replace("]]", "")


def main() -> None:
    for rel, (task, query) in QUERIES.items():
        comment = "".join(f"-- {line}\n" for line in task.splitlines())
        write(COURSE, f"{T}/{rel}", comment + re.sub(r"\[\[.*?\]\]", "FILLMEIN", query, flags=re.S) + "\n")
        write(SOL, f"{T}/{rel}", comment + reference(query) + "\n")
    quizzes = QUIZZES | data_quizzes()
    for name, questions in quizzes.items():
        rel = name if name.endswith(".txt") else f"{name}/quiz.txt"
        for root, is_reference in ((COURSE, False), (SOL, True)):
            write(root, f"{T}/{rel}", answers_file(name.split("_")[0], questions, reference=is_reference))
    print(f"wrote {len(QUERIES)} queries and {len(quizzes)} quizzes into {COURSE} and {SOL}")


if __name__ == "__main__":
    main()
