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
   other twelve, eight were new looseness the revision brought. This
   page first said nine. It had counted one that a critic marked new
   while saying its text was older than the revision. The Lead fixed
   each by hand.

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

* The count-then-insert window is short. The Lead guesses a
  millisecond to a few. It was first called "read in source", and no
  source gives it. Nobody has measured it. Whether a program can
  release two requests that close on this machine is not known. The
  plan makes the limit's pass depend on catching the faulty copy, so a
  program that cannot is found out.
* Everything marked probed in the backup plan waits to be seen on the
  SQLite build Board uses.
* The reviewer could not check whether a second kind of agent was
  available. It is.

## A second check, by an agent with no memory

The blind reviewer read the plans as a critic. Nobody had yet tried to
follow them. So after the branch took `main` and became pull request
5, one more AI coding agent, of the second kind, got a clean clone
made from the remote at `819c76d` and [this brief](brief-fresh-lead.txt):
arrive as a Lead with no memory, do what the handoff says, and list
every place where the person who runs the invitation trial would have
to guess. It ran the arrival steps, the export recipe and the plan's
commands. All of them worked as written. [Its report](fresh-lead.txt)
is saved as returned and names ten gaps. No maintainer had started, so
every change below was made before any attempt existed.

| # | The gap | Answer |
| --- | --- | --- |
| 1 | The handoff's notes for the reviewer still said to count only the pairs that crossed. The plan says a failure counts in any pair. | Fixed at the second try. The first wording gave a rule for single pairs, which the plan does not have. The handoff now gives the plan's rule for a run and links to it. |
| 2 | The handoff still described a control on the earlier pin. The blind review had replaced it. | Fixed. The handoff now names the control the plan has and links to the list. |
| 3 | The brief has two places to fill in and no page said with what. | Fixed. [The plan](../README.md#give-the-maintainer-less-than-this-page) says what each is, with an example. |
| 4 | No page said which second kind of agent to use, how copies are labelled, or where Drew said it. | Answered in part, and it stays that way. The plan says copy A goes to the kind the Lead's session runs as and copy B to a second kind that session can start, and what to do if there is one kind only. [AGENTS.md](../../../AGENTS.md#who-decides-what) now says Drew named a second kind and why the message is not quoted. No page names a product, so no page can say which kinds these are or how to start one. A later Lead learns that from its own session and cannot tell whether it is the same kind as this one. |
| 5 | "Nine brought by the revision" should be eight. | Confirmed in [the critics' returns](checks.txt) and corrected above. The log's entry is corrected by a new entry. |
| 6 | The handoff said a maintainer gets the app, its guide, the request and one sentence. The brief also gives a manager's two answers. | Fixed in the handoff. |
| 7 | The log said its entries are in the order they reached `main`. On this branch two entries about the plans sit before one that reached `main` first. | True, and of two entries that reached `main` first, not one. The entries stay where they are, because the log is only added to. Two new entries say so, the second because the first named only one. |
| 8 | The baselines named Board's commits up to `672d8da` and said a command names the latest. The command names `5ffaaf2`. | Fixed. The row names that commit and says it reworded three lines of the guide and no code. |
| 9 | Eight places where the runner would have to guess. | Each is answered in the plan. How to make the second copy: commands added, and the Lead ran them as written. Who makes the data, and what the seeded database is: a paragraph under the table. Which attempt a control is built from: the copy it is held against, and a session now belongs to one copy. How often observations 4 and 6 run: twenty double submissions and five returns. How a log line is tied to a request: each process writes its own log and a pair sends one request to each. The window "read in source": it was a guess and now says so. Back: linked to the program that checks it. The Go version: the handoff says which is for the export and which for the runs. |
| 10 | The handoff said to give the brief and then export the app. | Fixed. Export first. |

Three of these change what the plan asks and not only how it reads: a
session belongs to one copy with a control built from that copy,
observation 4 runs twenty times and observation 6 five. They make a
pass harder to get, not easier.

The checker could not see the pull request or the hosted checks. It
did not open the Fizzy or Rails sources and ran nothing in the backup
plan.

One more agent of the second kind then read these changes against the
report, in a fresh clone from the remote at `6410e52`.
[What it returned](fresh-lead-recheck.txt) is saved. It ran the recipe
and both blocks of commands again, which worked, and found the count
of eight right. It named seven things.

| # | What the recheck found | Answer |
| --- | --- | --- |
| 1 | The page linked to its return before the return existed. | The file held one line saying so. It now holds the return. |
| 2 | The handoff's new rule spoke of single pairs. The plan's rule is for a run. | Fixed, and row 1 above now says so. |
| 3 | A later Lead still cannot learn which second kind, or how to start it. "The kind every maintainer so far was" holds only for a Lead of the same kind. | The plan now says what it cannot say and why. Row 4 above no longer claims a fix. |
| 4 | AGENTS.md said product names are kept out of the repository. The last lines of the commit that added the sentence name one. | True of every commit this Lead makes. The sentence now says pages and saved reports, and says what those last lines are. |
| 5 | The new log entry named one entry that reached `main` before the plans' entries. There are two. | A further entry corrects it. |
| 6 | "A fresh file made the same way" for every observation contradicted observations 9 and 10, which make their files differently. "One fresh file" contradicted both. | Fixed. The rule now covers the control and observations 1 to 8, and points to the paragraph that covers 9 and 10. |
| 7 | No page said who makes `trial/invite`, or when. | The handoff now says the Lead makes it from `main` after the merge and pushes it before the export. |

Nobody read the answers to the recheck but the Lead and the hosted
checks.
