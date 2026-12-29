# Technical appendix: Tidewater Framing

*Tidewater Framing is a made-up company. This is an exercise.*

## Scope and method

Permission signed by Nora Vance, for 16 to 27 November 2026. We read and compared the files that we were given. We did not log in anywhere, and did not test the website.

## The evidence

- 7 files fit the list of hashes (manifest.csv). accounts.csv had been changed, so we used the second copy, which does fit. router.log is still missing. One more file was not on the list, and says nothing about the case.
- Clocks, compared on the first day of the review: REMOTE01 writes UTC, but is 12 minutes slow. WEB01 and REC01 write local time, 5 hours behind UTC. All times below are in UTC.
- web-access.log has a hole between 13:40 and 16:20 (as written in the log). The server was off for some time that day.
- The earlier report is wrong in three points: S1 (passwords), S3 (old accounts) and S4 (version numbers). S5 can't be checked.

## Timeline

| Time (UTC) | What happened | Source |
|---|---|---|
| 2026-11-11 02:48:30 | first visit of 203.0.113.181 to the website | web-access.log |
| 2026-11-11 03:10:44 | scan logs in with a password, from 203.0.113.181 | remote-auth.log |
| 2026-11-11 03:14:20 | scan logs in on REC01, from 192.168.20.9 (REMOTE01) | records-app.csv |
| 2026-11-11 03:19:02 | scan exports customers.csv, 846 rows | records-app.csv |
| 2026-11-11 03:31:10 | 203.0.113.181 opens the first order (order numbers one after another) | web-access.log |
| 2026-11-11 03:38:54 | the last one: 39 different orders in all | web-access.log |
| 2026-11-11 03:47:05 | scan logs out on REMOTE01 | remote-auth.log |
| 2026-11-12 14:10:00 | a customer phones about a false bill | mail.txt |

The password was guessed slowly: 20 wrong tries, about 37 minutes apart. The limit for wrong passwords never noticed it. The address 192.0.2.45 (202 answers with 404) did get one file: orders-2025.zip.

## Findings

Rated with our guide: likelihood x impact.

1. **R1, score 25** (5 x 5): The website shows any order to anybody who changes the number in the address.
2. **R2, score 25** (5 x 5): The account of a scanner that is long gone still works. With it, the whole list of customers can be exported.
3. **R5, score 16** (4 x 4): FrameShop 3.9 has the hole EX-2026-71: control of the server. No sign that it was used here.
4. **R3, score 15** (5 x 3): orders-2025.zip, a test file with the order of ONE customer, is in the public folder of the website.
5. **R4, score 12** (3 x 4): The script of the nightly copy has a password in it, and every account on REMOTE01 can read it. It gives control of the copies.
6. **R6, score 10** (2 x 5): The nightly copy says "finished", but copies nothing. If the disk of REC01 breaks, everything about all customers is lost.
7. **R7, score 4** (2 x 2): The printer in the hall lets every visitor print the last job again. It's only price labels, and nobody has done it so far.

## Fixes and proof

- T1, The order page is repaired: you can't open other people's orders any more: **proven**
- T2, The account scan can't log in any more: **not proven**
- T3, REMOTE01 doesn't take passwords any more: **proven**
- T4, If the disk of REC01 breaks, we can put everything back: **proven**
- T5, The old file with orders is gone from the website: **failed**
- T6, FrameShop is up to date: **not proven**

"Failed" and "not proven" have to be done again before this case can be closed. The password in nightly-copy.sh isn't repeated here. It has to be changed.
