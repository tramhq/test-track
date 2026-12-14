# The review of pull request 7

[The trial](../../README.md) · [What it observed](../../observations.md) · [Finding 004](../../../../findings/004-invite-link.md) · [Handoff](../../../../NEXT.md)

Every point of the review has an answer below. Three agents who did
not see the answers made then checked them, and [what they found](#the-check-of-the-answers)
is answered too. None of it was marked as blocking the merge. Two
more agents then checked those last corrections and ran the rebuild
page, and [what they found](#the-last-check) is answered as well. The
returns and the answers are also in comments on pull request 7.

## Who reviewed and what each was given

Three AI coding agents, started by the Lead on 14 December 2026 from
an empty folder, each with a brief and a fresh clone from the remote.
[The script that started them](workflow.txt) has every brief.

| Return | Who | Read |
| --- | --- | --- |
| [report.txt](report.txt) | A blind reviewer of the first kind | The branch at `8fc0326`, eleven pages and what they cite |
| [numbers.txt](numbers.txt) | A checker of numbers of the second kind | The branch at `8fc0326`, each number against the saved output |
| [rebuild.txt](rebuild.txt) | An agent of the second kind | The branch at `426f8b2`. It followed [the rebuild page](../../rebuild.md) and made one measurement again |

The reviewer marked three points as blocking the merge: 1.1, 2.1 and
3.2. All three were right.

## How the answers were made

The Lead decided how each point is answered and wrote eight decisions
down. Four more agents, two of each kind, then corrected the pages,
each in files of its own, checking the reviewer's evidence before
changing a sentence. Each returned the old sentence, the new one and
what it read: [the finding](fix-finding.txt), [the observations](fix-observations.txt),
[the ledger for Tram](fix-ledger.txt), [the rebuild page, the handoff
and the baselines](fix-handoff.txt). [The script that started them](fix-workflow.txt)
has the eight decisions, D1 to D8, and each brief. Two of the
decisions end in text the script was given when it was started, and
the top of that file has both texts. The Lead read
every changed line and corrected most of what those returns listed as
still wrong. [The check of the answers](#the-check-of-the-answers)
found four such items left, and they are answered there. [The log](../../../../LOG.md)
has the decisions and what was rejected.

One reviewer of the second kind ran [a control beyond the plan](control.txt),
because point 1.2 could not be answered from what was saved. [The
script that started it](control-workflow.txt) has its brief.

The agent correcting the finding found three of the passages the Lead
had written for it wrong against the saved files, and did not write
them as given. Its return lists them first.

## What the Lead did with each point

The numbers are the reviewer's. BLOCKS, FIX and NOTE are its weights.

| Point | Weight | Answer |
| --- | --- | --- |
| 1.1 | BLOCKS | Right. The finding now says Tram has no general way to carry a message across a redirect, that its generated password reset does it for one notice with a cookie, that Board has that code, and that copies A and B each set a cookie of their own for a signed-out visitor. The second plan keeps its sentence, because it is the plan as written, and its banner says the sentence was false. |
| 1.2 | FIX | Right, and it needed a run. A reviewer ran copy B without Tram's setting with one place left, sessions 94 to 96. The limit held in 90 pairs of 90 and the one who did not join saw an error page in 87. The finding's title and first paragraph, the section on Tram's change, row U4 and the baselines now say that Tram's change protects the join and not the limit, and give the limit for the 120 pairs where it was at stake. The handoff gives the control's 90 pairs. The front page gives no count. This answer first named those two pages among the ones that give the 120 pairs, which the check of the answers caught. |
| 1.3 | FIX | Right. The advice in bold no longer names one design. It says the page a person lands on after joining must not depend on the link still working. The case recorded apart, where copies A and B tell a long-standing member the link does not work, is under the second round's table. |
| 1.4 | FIX | Right. No page says the report "is answered". The heading and the table's first row say what was measured, on a link replaced after the change, and the address in the manager's own report is said beside the table. |
| 1.5 | FIX | Right. The row says where each test ran: four of copy C's on copy C with its change taken out, two of them on the code handed over, and three of copy D's on the code handed over, with a fourth on the case recorded apart. |
| 1.6 | FIX | Right. Each such sentence now says it is the maintainers' own list or report. |
| 1.7 | FIX | Right. The finding and the observations say observation 9 ran the quiet minute alone on all four copies. |
| 1.8 | NOTE | Right. The finding quotes both sentences and no longer says one repeats the other. The handoff no longer says `go doc` led the maintainer to it. |
| 1.9 | NOTE | Right, and better than marking it. The statement logs were still on the machine and are [saved now](../../out/second/waits-logs). The trial's script run on them prints the saved output, and every one of the 240 times lies in the reviewer's three narrow ranges. |
| 1.10 | NOTE | Right. Controls are given for observations 2 to 8, observation 1's is Board as handed over, 9 and 10 have none. The count of pairs includes the checkers' 23 and 25. "Five of six" says for at least one copy. |
| 2.1 | BLOCKS | Right. Every place that gives copy C's verdict now says it rests on the Lead's reading of one sentence, or links to where that is said: the finding's first paragraph and table, the observations in five places, the handoff, the baselines. A new log entry corrects the false sentence. The front page's row was missed: it said of both changed copies that the person was told they were in, with no mark. The check of the answers caught that, and the row now says that counting one of the two as a pass is our judgement. |
| 2.2 | FIX | Right. The observations say the program prints R1's rule without its second sentence, that sessions 80 and 92 print headings only, and which saved run shows the sentence on the page. The program was not changed. |
| 2.3 | FIX | Right. The observations name the three of copy A's tests that fail on each copy and say that counting them as no breakage is the Lead's judgement. |
| 2.4 | NOTE | Taken. The put-back builds of copy D and their counts are in the observations. |
| 2.5 | NOTE | Right. The observations give five restored and three fresh, as the saved output has it, and say the return says six. |
| 3.1 | NOTE | Right. Row U11 says only what each report says. |
| 3.2 | BLOCKS | Right in all three parts. Request U12 is withdrawn before it was sent and its row says why. What is left is row F12, friction with no request. The finding, the observations and the handoff no longer call it a request, say none found the helper or give 20 and 13 as the trial's. |
| 3.3 | FIX | Right. Row F9 says what Tram logs, read and not run, and that one report quotes `no such table` without saying where it was read. |
| 3.4 | FIX | Right. Row F10 has the two maintainers who report a refused sign-in, one in each round, each as its report gives it, and what copy C's report says in its place. It says the missing command for a manager is Board's gap. The row first said three met it, which the check of the answers caught. |
| 3.5 | FIX | Right. Row F8 gives each report's own word. |
| 3.6 | FIX | Right. Row F11 and the first round's table have the three messages that were left out. |
| 3.7 | NOTE | Checked again by the agent correcting the ledger. Nothing in row I5 was false. |
| 3.8 | NOTE | Answered with 1.2. |
| 3.9 | NOTE | Not changed. Those rows gained their sentences earlier on this branch, when Tram moved, and a second agent checked those sentences against Tram's source then, [once for rows U3, U4, U8, U9, U10 and I4](../../../../findings/upstream-tram-eac4f7b-check.txt) and [once for U2, U5 and U6](../../../../findings/upstream-tram-f43e7fb-check.txt). The first of those also checks row I3's sentences on Tram's decision D165, without naming the row. They cite revisions of Tram this review could not read. |
| 4.1 | NOTE | Nothing to answer. The reviewer ran the next step's block and it passed. |
| 4.2 | FIX | Right. The rebuild page builds the reviewers' folder from `8a0a057`, the commit that merged the plans, where the reviewers' clone stood. The first answer cloned the whole repository and checked that commit out, which left every later commit in the folder. The check of the answers caught that, and the block now fetches the one commit. |
| 4.3 | FIX | Right. Each sentence on what the Lead ran says which state of the block it ran. The page says an agent followed it and what that agent found. |
| 4.4 | FIX | Right. The block fetches first and the text says to commit. One fact in the Lead's instruction was wrong: the two commit messages are not in the report, and the handoff says they are not saved. |
| 4.5 | NOTE | Taken. The rebuild page lists what exists only on the machine. |
| 4.6 | NOTE | Right. The baselines say what sessions 5 and 35 were. |
| 4.7 | NOTE | Nothing to answer. |
| 5.1 to 5.4 | NOTE | Nothing found that must not be public. The machine paths in saved output stay as printed. They are of a container that is thrown away and name nothing private. |
| 6 | | All checks passed for the reviewer. |
| 7.1 | FIX | Gone. `main` gave the front page one row per finding while the review ran. The row says neither that a join has to read first nor that a limit held in 240 pairs. |
| 7.2 | FIX | Right. The log weighs the member's case and still gives Board copy B. It is open question 11 in the handoff. |
| 7.3 | FIX | Answered with 1.5. |
| 7.4 | NOTE | Right. Answered with 3.6. |
| 7.5 | NOTE | Taken. The finding's first paragraph ends with one machine, one day, SQLite, two processes and no person repeating a run. |
| 7.6 | NOTE | Taken. The first paragraph says arranged pairs of joins. |

## The checker of numbers

Every entry it marked as not holding is corrected or was already
corrected at `426f8b2`. The entries it could not check now say whose
word they rest on, with three exceptions that became checkable or
stay open.

* **The waits.** Checkable now, as under 1.9.
* **The cost table.** Copies A and B are counted by the rule used
  for copies C and D. Copy A has 651 lines of tests and 543 generated,
  copy B 307 and 395. The generated counts include `db/schema.json`,
  which the pages did not say until the second check of numbers.
* **Fizzy's figures and what Tram's later revisions say.** Still
  cannot be checked from this repository. The pages say so.

The agent correcting the observations found that this return cites
lines 80 to 104 of copy D's report, which has 50. The matching line
for its row on the migrate message is line 30.

## The agent who followed the rebuild page

It built all five copies file for file the same as the reviewers' and
made session 80's measurement again as session 93, with the same
result. It found that the blocks left out four of the program's
files. Both blocks now copy every program file, each block sets its
Go version, and the clone is the plans' commit, as under 4.2.

## What the fixes turned up that no reviewer asked for

* **The ledger's rule for friction did not match its rows.** It said
  to promote a row at a second independent case, and four rows had
  three or more. The rule now says what was practised and rows F9 and
  F12 say why they stay.
* **A 500 leaves only its route in the log.** Each of the control's
  87 error pages left one line, by Tram's decision D103. It is a
  sighting in row U10 and no new request. [The log](../../../../LOG.md)
  says why.
* **The waits fall in three groups**, near 3.3 ms, 1.2 ms and 0.02
  ms. The observations give the Lead's guess at why and say nobody
  checked it.

## The check of the answers

Three more agents, started by the Lead from an empty folder on 14
December 2026, each with a brief and a fresh clone of the branch at
`453891f`. None had seen the answers made. [The script that started
them](check-workflow.txt) has every brief.

| Return | Who | What it did |
| --- | --- | --- |
| [check-answers.txt](check-answers.txt) | An agent of the first kind | Held each answer above against the files, looked for new faults in the added lines and ran the rebuild page's blocks |
| [check-numbers.txt](check-numbers.txt) | An agent of the second kind | Recomputed every number and checked every quotation in the lines the answers added |
| [check-rebuild.txt](check-rebuild.txt) | An agent of the second kind | Ran the rebuild page's three blocks as written and made session 92's measurement again |

None marked anything as blocking the merge. Of the answers to the
reviewer's 42 points, 38 held and four held in part: 1.2, 2.1, 3.4
and 4.2. Those four rows are corrected above and say what was caught.
The Lead made every correction in this section itself.

The first return's own numbers, B1 to B17:

| Found | Weight | Answer |
| --- | --- | --- |
| B1. Row F10 said three maintainers met the refused sign-in. Copy C's report has none | FIX | Right. Two report it. The row and the answer to 3.4 say so, and the finding already did. |
| B2. The front page's row gave copy C's verdict unmarked | FIX | Right. The row now says that counting one changed copy as a pass is our judgement, and that the links were replaced after each change. |
| B3. The reviewers' folder was a whole clone, so the reports the briefs keep from a reviewer were one `git show` away | FIX | Right. The block now starts an empty repository and fetches the plans' commit alone. The folder holds 92 commits, no later one and no remote. By the Lead's count the reviewers' own folder held the same 92. The page also says what the agent who ran it saw: the block copies every session's output in, so the folder is for repeating a measurement and not for a reviewer who must not know how a copy fared. |
| B4. The log said no expectation was written before the control ran. The program's entry and the brief both expected an error page | FIX | Right. The log cannot be changed, so [a new entry](../../../../LOG.md) corrects it: an error page was the expected failure, the brief gave 29 or 30 pairs of 30 as what the other control had shown, and nothing was written about the limit. |
| B5. Row F9 said each maintainer wrote in the guide to migrate first. Copy A's did. Copies C and D were handed that sentence | FIX | Right. The row now says so, as the observations did. |
| B6. The briefs of the four correcting agents and of the control, and the eight decisions, were not saved | FIX | Right at `453891f`. They were saved one commit later, as [fix-workflow.txt](fix-workflow.txt) and [control-workflow.txt](control-workflow.txt), and this page now links them. |
| B7. The answer to 1.2 named two pages that do not say what it said | NOTE | Right. Corrected in that row. |
| B8. Four items the correcting agents listed as not fixed were left | NOTE | Two are B1 and B15. The third is a sentence in the handoff on Tram's decisions D166 and D167. The Lead read both decisions again in Tram at `eac4f7b90da0`: each measures page reads on SQLite while a write waits, with one connection, on Tram's blog. The sentence stands. The fourth is that the blocks do not copy the first reviewers' briefs. The rebuild page now says which briefs it copies and where the others are. |
| B9. The log's "the entry above this one" named the wrong entry | NOTE | Right. `main`'s entry on the front page had come between. The new entry names the right one. |
| B10. An older log entry still says "five of six" expectations were wrong, without "for at least one copy" | NOTE | Right. The new entry corrects it. |
| B11. Row U10 and the log give the cause of the control's 87 error pages as a database the other process held. Nothing saved shows the cause | NOTE | Right. The row now says that is the Lead's reading, that no log and no saved output gives the cause, and what the sessions print of the statements: a rollback after the write, in the twelve pairs they print. The log's two entries on the check say the same, the second with the count of twelve. |
| B12. The saved file for copy C's race test on copy A's code does not print the failing line the pages quote | NOTE | Right. The observations say so and cite this agent's own ten runs, which showed the line in each of the 7 that failed. |
| B13. "With one line changed" left out three variables the first follower set | NOTE | Right. The rebuild page and the observations name them. |
| B14. The answer to 3.9 linked one of the two checks it rests on | NOTE | Right. It links both. |
| B15. The first round's table said copies A and B both wrote the refused `migrate` into the guide, and row F8 that none changed anything | NOTE | Right. The guide each was handed already said so of an earlier migration. The maintainers of copies B, C and D each added a sentence for their own migration, and copy A's did not. Both tables of the observations and row F8 say that now. |
| B16. The log promised an entry on how this check went, and none followed | NOTE | The new entry is that one. |
| B17. No line of the log was changed or removed | | Nothing to answer. |

The check of numbers held 42 groups of sentences against the saved
files. Three did not hold. Two are B4 and the line count under [the
checker of numbers](#the-checker-of-numbers), 50 and not 49. The
third: the generated lines in both cost tables include
`db/schema.json`, which carries no mark that it is generated. The
finding and the observations now say that it is counted, why, and how
many lines it is. Two more rested on the Lead's count or left
something out, and are B1 and B13. What it could not check: Fizzy's
figures, Tram's later revisions, what the Lead says it ran, the
agents' kinds, that the earlier checkers compared every row, and
their word that hashes are unchanged. It ran no session and no Go
test.

The agent who ran the rebuild page: every block exited 0 as written,
all five folders came out file for file the same as the reviewers',
and session 92's measurement, made again as [session 97](../../out/session-097-d-measure-answered.txt),
gave the same result. One line differs after the session's number,
paths, ports, codes and times are set aside, the program's own hash,
which changed when the control was added. The session and its two ledger rows are saved. It
listed seven sentences of the page as false, unclear or incomplete.
Five are corrected: that nobody had run the blocks, "four copies"
where five folders are built, that the second block also copies the
program, that the folder holds later results, and that the program
needs Chrome. The sixth, that `5ffaaf2` was the last commit to touch
`board/` when the trial began, now comes with the command that prints
it. The seventh, the Lead's own earlier runs, stays the Lead's word.

## The last check

The corrections above changed a block of the rebuild page, and the
Lead had made them alone. So two more agents were started the same
way, each with a clone of the branch at `7fd0010`. [The script that
started them](last-workflow.txt) has both briefs. The first brief
asked for a list of sentences shown false and a list of smaller
things, and said the pull request would merge unless the first list
had an entry.

| Return | Who | What it did |
| --- | --- | --- |
| [last-answers.txt](last-answers.txt) | An agent of the first kind | Held each correction and each sentence the corrections added against the files, and ran the changed block and the one after it |
| [last-rebuild.txt](last-rebuild.txt) | An agent of the second kind | Ran the rebuild page's three blocks as written and looked at the folder they build |

The blocks ran as written for both, each with exit 0. For both, the
folder the changed block builds holds 92 commits, no later one and no
remote, the five folders are file for file the same as the
reviewers', and the 93 unit tests pass in it. Of the answers to B1 to
B17 the first agent found 14 true and three true in part, B8, B13 and
B15. It found the answers to the check of numbers and to the seven
sentences of the rebuild page true.

It showed three sentences false. None is about a result.

| Shown false | Answer |
| --- | --- |
| 1. The rebuild page said two reviewers fixed the program. One did | Right. Corrected. The paragraph now lists what the block copies and what it leaves. |
| 2. This page said all four corrected rows say what was caught. Row 1.2 did not | Right. Row 1.2 says it now. |
| 3. The second round's table said the maintainers of copies C and D did nothing about the refused `migrate`. Each added a sentence on it to the guide | Right, and older than the review. That table, the first round's and row F8 now say that the maintainers of copies B, C and D each added a sentence for their own migration and copy A's did not. |

Its sixteen smaller things, S1 to S16:

| Found | Answer |
| --- | --- |
| S1. This page said the answers were in a comment on the pull request before they were | They are posted with the commit that holds this row. |
| S2. Row F8 named one of the three maintainers who added a sentence | With 3 above. |
| S3. "Predicted" is the control reviewer's word. The brief gives 29 or 30 pairs of 30 as what the other control had shown | Right. The answer to B4 is reworded, and a later log entry corrects the log's sentence. |
| S4. The saved output shows the write followed by a rollback for 12 of the 87 error pages, the four pairs each session prints | Right. Row U10 and the answer to B11 say twelve, and the log entry does. |
| S5. That the reviewers' own folder held 92 commits rests on the Lead's word | Right. The rebuild page and the answer to B3 say it is the Lead's count. |
| S6. Two of the eight decisions end in text the script was given, which the saved script did not hold | Right. The top of [fix-workflow.txt](fix-workflow.txt) now has both texts, from the Lead's own record of the call. |
| S7. The list of what the second check of numbers could not check left four things out | Right. The paragraph has them. |
| S8. The observations said "three variables" and did not name them | Right. Named. |
| S9. Sessions 92 and 97 also differ in the session's number | Right. Said in the three places. |
| S10. The log entry says it corrects four sentences, and the fourth is a promise kept | Right. A later entry says so. |
| S11. The folder has no remote, but `.git/FETCH_HEAD` keeps the address | Right. The rebuild page says so. |
| S12. Point 3.9 also lists row I3 | Right. The answer to 3.9 says which check covers its sentences. |
| S13. The front page's row broke no rule, but said "replaced" before the page says a link can be, "a pass" with nothing named to pass, and ran to eight sentences | Taken. The row has six sentences, says a manager swaps the link and names the rule written beforehand. |
| S14. Two sentences said nobody else had run the changed block | Corrected with these two runs. |
| S15. A saved return of the quiet trial, on `main` before this branch, has a folder path that carries a product's name | Left as it is. A return is saved as it came back, and the path says nothing of who built or checked. It is under what stayed open. |
| S16. The pull request's title still said the report "is answered" | The title changes with the description. |

The second agent listed seven sentences of the rebuild page as false,
doubtful or unclear. Five are reworded: which reviewer left the
program as it is copied, which folder the Python goes in, what each
of the two blocks copies beside the briefs, and what "start it from
an empty folder" means. The other two are S11 and S14.

Nobody but the Lead has checked the corrections in this last section.
Each changes a sentence or two, and the Lead held each against the
lines the agent cited. [The log](../../../../LOG.md) says why the
checking stops here.

## What stayed open

* No person has repeated a run.
* The address in the manager's own report was not run on copy C or D.
* What the second writer waits for in those milliseconds.
* Whether Board answers a member at a replaced address, open question
  11 in the handoff.
* What gave the control's 87 error pages. The pages give the Lead's
  reading and say nothing saved shows it.
* What the Lead says it ran itself rests on its word.
* Whether the session link at the end of commit messages opens for
  anyone else. Nobody checked.
* A folder path that carries a product's name, in [a return of the
  quiet trial](../../../quiet/reports/a-first.txt) that `main` already
  had. Left, because a return is saved as it came back.
