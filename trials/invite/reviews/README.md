# The blind review of two plans

[The invitation plan](../README.md) · [The backup plan](../../backup/README.md) · [Handoff](../../../NEXT.md) · [Lead's log](../../../LOG.md)

Both plans were written before their trials exist. A blind reviewer
read them on 14 December 2026, an AI coding agent with
[this brief](brief-plans.txt) and nothing else. Its [report](plans.txt)
is saved as returned. It made 20 points. Both plans were changed to
answer them before any maintainer or builder started, so no result
existed that a change could have been fitted to. Reports are plain
text because [the handoff check](../../../AGENTS.md#keep-it-recoverable)
reads every hexadecimal word in a Markdown page as a commit.

## How the answers were made

The Lead decided what to do about each point and wrote
[the decisions](decisions.txt) down first. Then eight more AI coding
agents worked in three steps, and [what each returned](checks.txt) is
saved.

1. **Four checkers** each took a share of the reviewer's claims and
   went to the source for every one, without taking the reviewer's
   word. They also answered twelve questions the Lead needed answered
   before the plans could be made exact. Of 62 claims, 51 held as the
   reviewer wrote them and 11 held in part. None was wrong outright.
   One of the Lead's own questions came back "does not hold": the Lead
   had assumed Board's seed could supply the backup trial's people.
2. **Two revisers**, one for each plan, applied the decisions. Each
   reported what it could not apply as decided because a checker had
   shown the fact behind it to be different.
3. **Two critics**, of a different kind of agent from the revisers,
   read the revised pages against the report and the decisions. They
   named 13 places. One was this page, which did not exist yet. Of the
   other twelve, nine were new looseness the revision brought. The
   Lead fixed each by hand.

The Lead then ran the invitation plan's commands that turn an exported
copy into a repository, which the reviser had been told not to: one
commit, 80 files, a clean tree.

Nothing else about Board or Tram was built or run for any of this. Another
review was timing the app on the same machine. SQLite's behavior was
probed with Python's SQLite 3.53.1, which is not the build Board uses.
The backup plan marks every such statement as probed.

## What the Lead did with each point

| # | The reviewer's point | Answer |
| --- | --- | --- |
| 1 | Invitation: a failure in a pair that did not cross, or in a void run, was thrown away. Nothing limited reruns. No clock was named. A hundred milliseconds does not show two saves overlapped. | Accepted. A failure counts in any pair and any run. Crossing only decides whether a pass counts. Every session and run is numbered and kept. The clock is the one the quiet trial came to use, a logger under Tram's `db.Open`, so no maintainer's code changes. A pass on the limit counts only in a session that first caught the faulty copy at least once. Three changes to the program without catching it and the program is reported as unable to judge. The reviewer's "first SQL statement" was not used, because a request's first statement is its session lookup. |
| 2 | Invitation: a maintainer may read Tram's decision log, which links to this repository, where the plan and the Lead's expectation are public. | Accepted. The brief says not to open this repository and asks for every file and address read, in order. A copy whose maintainer opened it is reported apart. A checker found a second hint the brief cannot remove: Tram's log says of Board, "Their app used a single statement and avoided the problem." The plan now names it as one of the things that may have led a maintainer. |
| 3 | Backup: renaming the same four cards hides every lost save but the last. "Began" was undefined. Signal 9 cannot show what a power cut loses. Reading the file's bytes is wrong in write-ahead mode. | Accepted. Each renamer walks a pool of 600 cards and never returns to one. The file is read through SQLite after every process has stopped, with both checks. A rename that got an error is counted apart and not called a loss. The backup begins when its process sends the statement. The page says what signal 9 does not test. |
| 4 | Backup: the Board revision was not pinned. | Accepted. One build for every arm, its commit written down before the first run. |
| 5 | Backup: the third arm cannot be built as described and is not what Rails does. | Accepted, and the arm is dropped. It needs a change to how Tram or Board opens the database, and signal 9 cannot show what it risks. The page records what a checker read: an app has no way to choose a connection setting through `db.Open`. |
| 6 | Backup: the Lead expected the log file to shrink. It does not. | Accepted. The expectation is corrected. A critic then caught that the corrected text forgot the file is removed when the last connection closes, and that is fixed too. |
| 7 | Backup: a save waiting to commit also holds back new readers in every process. | Accepted, with a checker's correction: the reader waits, and is refused only if its own wait runs out. Marked as probed and not yet seen on Board. |
| 8 | Backup: copying the main file is no control with the rollback journal. | Accepted. A backup made before the run is the control in both arms. The file copy is a control in the write-ahead arm only, and it fails by missing renames, not by the integrity check. |
| 9 | Invitation: eight places where two people could score a run differently. | Accepted, each one. Seeing the places left and the reason for a migration moved to "also record". An error page is defined. Observation 5 no longer depends on whether replacing a link starts the count again. Observation 8 is now a statement about what goes into a code, read in source. The reviewer's wording for 8 could not be used as given: Board's board ids are small numbers, so a random code would often "contain" one. |
| 10 | Invitation: the Lead's expectation leaned on a sentence Board's guide does not have. | Accepted. The prediction stays. Its reason is now what a checker read in the code, and the page says Board's guide points the other way. |
| 11 | Invitation: the control on the earlier pin could not "change nothing else". One sentence in a section marked as not run had been run. | Accepted, and the control is changed. It is now a copy built against Tram at the pin with one setting taken out. A critic found that this collides with the timing build, which also replaces Tram, and the page says how the two are combined. |
| 12 | Five factual slips. | All five confirmed by a checker and fixed. The same wrong link was also in the baselines and is fixed on `pin/tram-head`. |
| 13 | The plans branch was named only on itself. A result was to "go to Tram". Two kinds of agent might mean new spending. | Accepted. `pin/tram-head` now names this branch, so `main` will. A result becomes a request in the ledger and is sent only if Drew says yes. Both kinds of agent are ones Drew told the Lead to use, so nothing new is spent, and [the log](../../../LOG.md) says so. |
| 14 | The brief gave two sentences about deployment where the plan promised one, described a Git repository the recipe does not make, and left out what a manager would be asked. | Accepted. One sentence. The plan has the commands that make the repository. The brief says how invited people come to have accounts and what "manage" means, both read in Board's code. It does not say whether replacing a link starts the count again. |
| 15 | Outcomes neither plan covered, and observations with no control. | Accepted. Both plans gained outcomes. The invitation plan gained four controls and says why observation 1 needs none. |
| 16 | Three sentences that read larger than one machine. | Accepted. Two reworded on the pages, and the log entry now says the backup trial is no capacity claim. |
| 17 | Backup: the workload could not be rebuilt from the page. | Accepted. The page now says how people, boards, cards and pins are made, what an answer is, when a request is "during the backup", and that the loop is closed. A critic found the pool too small for a long backup, the signal 9 runs untimed and the stop at the end of a run unstated. All three are fixed. |
| 18 | Backup: the budgets had no stated source. | Accepted. Both are the Lead's choice and the page says so and why. No record here times a Board process from start to first answer, so the page says that too and gives the nearest number. |
| 19 | Backup: one statement changes more than the journal. | Accepted. The page lists what it changes and how each is known. |
| 20 | Invitation: the guide tells a maintainer the relay exists and does not tell them to signal. The plan's reading of a failure is fair. | No change asked. One sentence added: the page's once-a-minute check would show the change later, and the six-second budget is what makes a missing signal fail. |

## What stayed open

* The count-then-insert window is about a millisecond, read and not
  measured. Whether a program can release two requests that close on
  this machine is not known. The plan makes the limit's pass depend
  on catching the faulty copy, so a program that cannot is found out.
* Everything marked probed in the backup plan waits to be seen on the
  SQLite build Board uses.
* The reviewer could not check whether a second kind of agent was
  available. It is.
