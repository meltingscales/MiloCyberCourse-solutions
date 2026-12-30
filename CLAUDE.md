# MiloCyberCourse-solutions: notes for AI agents

`AGENTS.md` is a symlink to this file. Edit `CLAUDE.md` only.

Reference solutions for https://github.com/meltingscales/MiloCyberCourse (local: `~/Git/MiloCyberCourse`).
Read that repo's `CLAUDE.md` first: it explains the grader, the `FILLMEIN` convention, and how to add an item.

* `courses/` mirrors the course repo path for path, fully solved. **No `FILLMEIN` may appear here.**
  Course READMEs live only in the course repo.
* The course repo's CI checks this repo out to `.solutions/` and compares learner results with these.
  Every function has type hints, the same as in the skeleton (rules: "Type hints everywhere" in the course repo's `CLAUDE.md`).
  Learner-visible output formats are defined by these files, so changing output here changes what learners must print.
* `.github/workflows/verify.yml` checks out the course repo and asserts that (1) every test passes here with
  `MILO_STRICT=1`, (2) untouched skeletons grade as TODO and never FAIL, and (3) the missing-file hints work.
  After changing either repo, re-run this workflow (it also listens for a `course-updated` repository_dispatch).
* Run locally from the course repo: `MILO_ROOT=../MiloCyberCourse-solutions MILO_STRICT=1 pytest`
* `courses/course6-git/6k_ssh_keys/my_key.pub` is a public key from github.com/meltingscales.keys, so the GitHub check passes.
* `tools/gen_circuits.py` generates trackA-architecture's Logisim circuits: references here (wired with Tunnels from a netlist)
  and pin-only skeletons in the course repo (`python tools/gen_circuits.py ../MiloCyberCourse`). Gate port offsets
  are documented in the script; check them with `java -jar logisim.jar --tty table file.circ`.
* `tools/gen_trackA.py` generates trackA-architecture's quizzes and the questions of its assessment (`python tools/gen_trackA.py ../MiloCyberCourse`). The `.asm` references are written by hand.
* `tools/gen_trackB.py` generates trackB-C's quizzes and the questions of its assessment (`python tools/gen_trackB.py ../MiloCyberCourse`). The `.c` and `.py` references are written by hand.
* `tools/gen_trackC.py` generates trackC's quizzes and the questions of its assessment. `tools/prove_trackC.py <course repo>` runs 79 wrong solutions through the grader, and each has to be caught.
* `tools/gen_course01.py` generates course0's and course1's `answers.txt` files (learner copy with placeholders in the course repo,
  reference with answers and `#hint` lines here) and their practice files, into both repos
  (`python tools/gen_course01.py ../MiloCyberCourse`). The questions live in that script. 1d's finished tree exists only here.
* `tools/gen_course2.py` does the same for course2-networks: questions, saved command output, and the assessment's versions A and B.
* `tools/gen_course3.py` does it for course3-securityFoundations. It needs the course repo's path, because it uses that course's `crypto_lab.py` for the codes and hashes.
* `tools/gen_course01.py` also writes the assessments of course0 and course1 (0g, 1h), with the practice PC and the two offices.
* `tools/gen_course6.py` does it for course6-git. It builds the course's practice repositories in a temporary folder and reads the commit ids from there.
* `tools/gen_course8.py` does it for course8-linux, and counts the answers in the logs that the course's `linux_lab.py` makes.
* `tools/gen_course7.py` does it for course7-practicalSecurity. It makes the logs too, and counts the answers in them.
* `tools/gen_course4.py`, `tools/gen_course5a.py` (5a–5k), `tools/gen_course5b.py` (5l–5x) and `tools/gen_course9.py` do it for course4, course5 and course9. They run the programs and snippets to get the answers.
* `tools/gen_course10.py` makes the capstone's two cases with their evidence, questions and model reports. The model reports exist only here.
* `tools/gen_trackE_python.py` does it for trackE's Python part (E12–E21).
* `tools/gen_trackD.py` does it for trackD-webSecurity: quizzes, the triage of D10 and the assessment. The apps are written by hand; `vulnerable.py` is the same in both repos.
* trackL-gamesAndGraphics: `tools/gen_trackL_games.py` (L1–L7) and `tools/gen_trackL_graphics.py` (L8–L15) make the quizzes, `tools/gen_trackL_pictures.py` and `tools/gen_trackL_textures.py` the pictures and textures.
  `tools/prove_trackL_games.py <course repo>` and `tools/prove_trackL_graphics.py <course repo>` run 79 and 109 wrong solutions through the grader, and each has to be caught.
  L16 (MiloCraft): `tools/gen_trackL_milocraft.py` and `tools/prove_trackL_milocraft.py` (114). L17 (assessment): `tools/gen_trackL_assessment.py` and `tools/prove_trackL_assessment.py` (83).
  L18, L21, L22: `tools/gen_trackL_bridge_a.py` and `tools/prove_trackL_bridge_a.py` (82). L19, L20: `tools/gen_trackL_bridge_b.py` and `tools/prove_trackL_bridge_b.py` (64).
* `tools/gen_trackE.py` does it for trackE-crypto. It needs the course repo's path too: every answer is calculated with that track's `by_hand.py`.
* `tools/gen_trackF.py` writes trackF-powershell's practice files (CSV, log, `.docx`) into both repos from the course repo's
  `grader/trackf_data.py` (`python tools/gen_trackF.py ../MiloCyberCourse`). It also holds the questions of the lessons and of the assessment (F9). The `.ps1` references here are written by hand.
* `tools/gen_trackG.py` generates trackG-sql's query files and `quiz.txt` files into both repos (`python tools/gen_trackG.py ../MiloCyberCourse`).
  The parts of a reference query between `[[ ]]` become the learner's placeholders. The databases themselves come from the course repo's `grader/trackg_data.py`.
* `tools/gen_course9_data.py` generates course9-dataAutomation's datasets (logs, CSVs) deterministically into both repos
  (`python tools/gen_course9_data.py ../MiloCyberCourse`). Planted answers (attackers, the fraudster) live in that script.
