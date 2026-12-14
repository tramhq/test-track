# The review of pull request 7

[The trial](../../README.md) · [What it observed](../../observations.md) · [Finding 004](../../../../findings/004-invite-link.md) · [Handoff](../../../../NEXT.md)

**Not finished.** Every point below has an answer. Nobody who did not
make the answers has checked them yet, and the rebuild page has not
been run as it now stands. Until this paragraph goes, pull request 7
is not ready to merge. A Lead who arrives here with no memory has the
answers checked by agents who have not seen them made, answers what
they find, posts the returns and the answers on the pull request and
merges.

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
and the baselines](fix-handoff.txt). The Lead read every changed line
and corrected what those returns listed as still wrong. [The log](../../../../LOG.md)
has the decisions and what was rejected.

One reviewer of the second kind ran [a control beyond the plan](control.txt),
because point 1.2 could not be answered from what was saved.

The agent correcting the finding found three of the passages the Lead
had written for it wrong against the saved files, and did not write
them as given. Its return lists them first.

## What the Lead did with each point

The numbers are the reviewer's. BLOCKS, FIX and NOTE are its weights.

| Point | Weight | Answer |
| --- | --- | --- |
| 1.1 | BLOCKS | Right. The finding now says Tram has no general way to carry a message across a redirect, that its generated password reset does it for one notice with a cookie, that Board has that code, and that copies A and B each set a cookie of their own for a signed-out visitor. The second plan keeps its sentence, because it is the plan as written, and its banner says the sentence was false. |
| 1.2 | FIX | Right, and it needed a run. A reviewer ran copy B without Tram's setting with one place left, sessions 94 to 96. The limit held in 90 pairs of 90 and the one who did not join saw an error page in 87. The finding's title and first paragraph, the section on Tram's change, row U4, the baselines, the handoff and the front page now say that Tram's change protects the join and not the limit, and give the limit for the 120 pairs where it was at stake. |
| 1.3 | FIX | Right. The advice in bold no longer names one design. It says the page a person lands on after joining must not depend on the link still working. The case recorded apart, where copies A and B tell a long-standing member the link does not work, is under the second round's table. |
| 1.4 | FIX | Right. No page says the report "is answered". The heading and the table's first row say what was measured, on a link replaced after the change, and the address in the manager's own report is said beside the table. |
| 1.5 | FIX | Right. The row says where each test ran: four of copy C's on copy C with its change taken out, two of them on the code handed over, and three of copy D's on the code handed over, with a fourth on the case recorded apart. |
| 1.6 | FIX | Right. Each such sentence now says it is the maintainers' own list or report. |
| 1.7 | FIX | Right. The finding and the observations say observation 9 ran the quiet minute alone on all four copies. |
| 1.8 | NOTE | Right. The finding quotes both sentences and no longer says one repeats the other. The handoff no longer says `go doc` led the maintainer to it. |
| 1.9 | NOTE | Right, and better than marking it. The statement logs were still on the machine and are [saved now](../../out/second/waits-logs). The trial's script run on them prints the saved output, and every one of the 240 times lies in the reviewer's three narrow ranges. |
| 1.10 | NOTE | Right. Controls are given for observations 2 to 8, observation 1's is Board as handed over, 9 and 10 have none. The count of pairs includes the checkers' 23 and 25. "Five of six" says for at least one copy. |
| 2.1 | BLOCKS | Right. Every place that gives copy C's verdict now says it rests on the Lead's reading of one sentence, or links to where that is said: the finding's first paragraph and table, the observations in five places, the handoff, the baselines. The front page's row gives no verdict. A new log entry corrects the false sentence. |
| 2.2 | FIX | Right. The observations say the program prints R1's rule without its second sentence, that sessions 80 and 92 print headings only, and which saved run shows the sentence on the page. The program was not changed. |
| 2.3 | FIX | Right. The observations name the three of copy A's tests that fail on each copy and say that counting them as no breakage is the Lead's judgement. |
| 2.4 | NOTE | Taken. The put-back builds of copy D and their counts are in the observations. |
| 2.5 | NOTE | Right. The observations give five restored and three fresh, as the saved output has it, and say the return says six. |
| 3.1 | NOTE | Right. Row U11 says only what each report says. |
| 3.2 | BLOCKS | Right in all three parts. Request U12 is withdrawn before it was sent and its row says why. What is left is row F12, friction with no request. The finding, the observations and the handoff no longer call it a request, say none found the helper or give 20 and 13 as the trial's. |
| 3.3 | FIX | Right. Row F9 says what Tram logs, read and not run, and that one report quotes `no such table` without saying where it was read. |
| 3.4 | FIX | Right. Row F10 has three maintainers, one in the first round, each as its report gives it, and says the missing command for a manager is Board's gap. |
| 3.5 | FIX | Right. Row F8 gives each report's own word. |
| 3.6 | FIX | Right. Row F11 and the first round's table have the three messages that were left out. |
| 3.7 | NOTE | Checked again by the agent correcting the ledger. Nothing in row I5 was false. |
| 3.8 | NOTE | Answered with 1.2. |
| 3.9 | NOTE | Not changed. Those rows gained their sentences earlier on this branch, when Tram moved, and [a second agent checked those sentences against Tram's source then](../../../../findings/upstream-tram-eac4f7b-check.txt). They cite revisions of Tram this review could not read. |
| 4.1 | NOTE | Nothing to answer. The reviewer ran the next step's block and it passed. |
| 4.2 | FIX | Right. The rebuild page checks the reviewers' clone out at `8a0a057`, the commit that merged the plans, where the reviewers' clone stood. |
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
  copy B 307 and 395.
* **Fizzy's figures and what Tram's later revisions say.** Still
  cannot be checked from this repository. The pages say so.

The agent correcting the observations found that this return cites
lines 80 to 104 of copy D's report, which has 49. The matching line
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

## What stayed open

* No person has repeated a run.
* The address in the manager's own report was not run on copy C or D.
* What the second writer waits for in those milliseconds.
* Whether Board answers a member at a replaced address, open question
  11 in the handoff.
