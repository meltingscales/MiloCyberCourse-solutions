# Technical appendix: Juniper Vets

*Juniper Vets is a made-up company. This is an exercise.*

## Scope and method

Permission signed by Dana Whitlock, for 9 to 20 March 2026. We read and compared the files that we were given. We did not log in anywhere, and did not test the website.

## The evidence

- 7 files fit the list of hashes (manifest.csv). accounts.csv had been changed, so we used the second copy, which does fit. firewall.log is still missing. One more file was not on the list, and says nothing about the case.
- Clocks, compared on the first day of the review: REMOTE01 is 67 minutes ahead of UTC (local time, and 7 minutes fast), REC01 one hour (local time). WEB01 writes UTC. All times below are in UTC.
- web-access.log has a hole between 13:45 and 16:55 (as written in the log). The server was off for some time that day.
- The earlier report is wrong in three points: S1 (passwords), S3 (old accounts) and S4 (version numbers). S5 can't be checked.

## Timeline

| Time (UTC) | What happened | Source |
|---|---|---|
| 2026-03-03 22:41:07 | first visit of 192.0.2.214 to the website | web-access.log |
| 2026-03-03 23:02:38 | kstone logs in with a password, from 192.0.2.214 | remote-auth.log |
| 2026-03-03 23:06:12 | kstone logs in on REC01, from 192.168.20.9 (REMOTE01) | records-app.csv |
| 2026-03-03 23:11:45 | kstone exports clients.csv, 1912 rows | records-app.csv |
| 2026-03-03 23:20:03 | 192.0.2.214 opens the first invoice (invoice numbers one after another) | web-access.log |
| 2026-03-03 23:30:22 | the last one: 55 different invoices in all | web-access.log |
| 2026-03-03 23:33:20 | kstone logs out on REMOTE01 | remote-auth.log |
| 2026-03-04 07:35:00 | a client phones about a strange call | mail.txt |

The password was right the first time, so it was known, and not guessed. We don't know from where. The address 203.0.113.66 (510 answers with 404) got 2 public pages, and nothing else.

## Findings

Rated with our guide: likelihood x impact.

1. **R1, score 25** (5 x 5): The website shows any invoice to anybody who changes the number in the address.
2. **R2, score 25** (5 x 5): The account of somebody who left still works. With it, the whole list of clients can be exported.
3. **R6, score 20** (4 x 5): old-invoices.zip, with invoices of 300 clients, is in the public folder of the website.
4. **R3, score 16** (4 x 4): REMOTE01 takes passwords, so strangers can guess them all day. A right guess gives control of a server.
5. **R5, score 12** (3 x 4): The script of the nightly copy has a password in it, and every account on REMOTE01 can read it. It gives control of the copies.
6. **R7, score 12** (4 x 3): PageForge 2.8.4 has the hole EX-2026-32: a visitor can see what ONE other client typed in.
7. **R4, score 10** (2 x 5): The nightly copy fails. If the disk of REC01 breaks, the records of all clients are lost.
8. **R8, score 4** (2 x 2): The PC at the front desk doesn't lock by itself, so a visitor could type in it. Only the calendar is open there, and nobody has done it so far.

## Fixes and proof

- T1, The invoice page is repaired: you can't open other people's invoices any more: **failed**
- T2, kstone can't log in any more: **proven**
- T3, REMOTE01 doesn't take passwords any more: **failed**
- T4, If the disk of REC01 breaks, we can put everything back: **not proven**
- T5, The old file with invoices is gone from the website: **proven**
- T6, PageForge is up to date: **proven**

"Failed" and "not proven" have to be done again before this case can be closed. The password in nightly-copy.sh isn't repeated here. It has to be changed.
