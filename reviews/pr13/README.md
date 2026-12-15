# The review of pull request 13

Pull request 13 records [a second question from Drew](../../questions/operator-brief.md)
and [the Lead's reading and plan](../../questions/operator.md). It
builds nothing. Two agents reviewed its first version and a third
checked their points. Two more then read the rewritten page, and two
more held the second answers against the branch. This page answers
every point of all three rounds.

## Who read it

Three AI coding agents of the second kind, started on 14 December
2026 by [a saved script](workflow.txt). Each made its own clone from
the remote and saw the branch at `e050d60`. None saw the Lead's
conversation, and the two reviewers did not see each other.

| Return | Who | What it was given | What it came back with |
| --- | --- | --- | --- |
| [plan.txt](plan.txt) | A reviewer | The branch, the working rules, a read-only clone of public Tram, and eight things to look for | 21 points: 3 high, 8 medium, 7 low, 3 notes |
| [facts.txt](facts.txt) | A second reviewer | The same, and the job of trying to show each statement of fact false | 47 statements checked: 1 false, 5 overstated, 4 parts not checked |
| [check.txt](check.txt) | A third agent | The same, and both reports | Every point stands but two, which stand partly. Two falsehoods neither reviewer named. |

The returns are saved as they came. The script is saved with the name
of the agents' kind taken out.

## The first reviewer's points

P is the first report's numbering. Where [the second look](#the-second-look)
changed an answer again, the row names the point that did.

| Point | What it said | Answer |
| --- | --- | --- |
| P1, high | The rule "the first observation at which two people got different results from the same action" picks almost nothing, because few observations have two people doing one thing. | **Fixed.** The page no longer picks by rule. It names the case, one process on the old version beside one on the new, with Pat and Sam, three steps, and what counts as no case. |
| P2, high | "Measured against plain" could not be run as written, had no threshold and left out the Lead's own statement log. | **Fixed.** Two comparisons, each with its runs and its rule: seven calls swapped in Board's tests, and the invite link's join on a plain build, with the Lead's log off and with it on. Board's counter has no plain twin, and the page says why. The second of these still could not be run and is written again under R1. |
| P3, high | The rule for recommending a trial could not be applied to most results. | **Fixed.** Five outcomes for a case, and a table that says what follows from every pair. The pin move names no cause and is taken out of the rule. The log's wording now matches the page's. The outcomes and the rule are written again under R14 and R15. |
| P4, medium | What an operator had "at that moment" cannot be rebuilt after a run, the run was not picked by rule, and the Lead would judge its own case. | **Fixed.** [The backup plan](../../trials/backup/README.md#recorded-for-another-question-and-never-judged) now records three things during every run, with no expectation beside them. The run is picked by rule. A fresh agent explains and another checks. "Already asks" is corrected to "where a mode fails". One more baseline run was to show whether the recordings change the slowest save. R6, R8 and R9 changed that run, the pick of the second person and the corrected words. |
| P5, medium | Nothing on the trial's branch told the judging program to keep what the servers write. | **Partly, as the third agent found.** The judging author's brief on that branch asks for it and was pushed before the author started, after this pull request's first commit. The run for case 1 goes into the author's second message, saved on that branch before it is sent. The plan page on that branch gets a line when the branch next takes `main`. |
| P6, medium | Nobody was named to write the two users' words, and the judging program's record shows passes, not causes. | **Fixed.** The Lead writes them as the inheritance plan has a correction written, and saves them first. Before that, the Lead writes the cause from the run's record. Under R2 it is no longer pushed before the reader starts. |
| P7, medium | "The second arm is a Rails app" is wrong, the comparison cannot run on one process, and the claim about Rails' log had no evidence. | **Fixed.** The Rails app is arm C. Case 1 exists in arm A only and no Rails copy is compared. The claim is gone. |
| P8, medium | The three kinds overlap. | **Fixed.** They are now sorted by who wrote a thing and when, with a rule for a typed command against a written file, and the table's first row is relabelled. A6 found that row still wrong, and R18 found four things the kinds did not place. |
| P9, medium | The branch did not name itself on the handoff page. | **Fixed.** In flight names `brief/operator` and pull request 13. |
| P10, medium | Five stale or contradicting places on the handoff page. | **Fixed.** Pull request 11's paragraph says merged. The counts are 143 and 73. Step 2 names the revision last looked at and where the saved read ends. The inheritance paragraph has a dated line on where its branch stood. The page and the handoff say which kind of agent can be started. |
| P11, medium | "Change the copy so it no longer matches" left the change open. | **Fixed.** Four named changes, one at a time, each with Board's tests three times. |
| P12, low | Two of three parts named no place for their record. | **Fixed.** A table says where each goes. |
| P13, low | "Nothing here adds an assignment" was not true of the agents and runs it added. | **Fixed.** The page says it adds no trial, and a table lists every run and agent it does add. |
| P14, low | "Only one pool in one process" and "four ways" said more than Tram's comments do. | **Fixed.** The one difference is quoted, the rest are named as limits of the count, and the saved lines now hold the comment the first range cut. |
| P15, low | The search for log calls used a narrower pattern for Tram than for Board and missed three kinds of output. | **Fixed.** One pattern for both, saved with what it leaves out. The counts are restated: eight log calls in the packages a served app links, two prompts and a newline to standard error, one line when a server starts, six calls in the templates that end a program which cannot start. No line is written for every request. A3 and R11 corrected an earlier wording of that sentence. |
| P16, low | The one connection of Board's counter was not in the saved read. | **Fixed.** It is. |
| P17, low | Tram's test across two routers was listed and not read. | **Fixed.** It is read and saved. The bullets under "What is read so far" say Tram's helper counts one pool, which can serve two routers, and that each of Board's stand-ins opens a pool of its own. The row of the counters table now says the test is read. |
| P18, low | The log entry's title read as a result, and the diff carries changes the description did not name. | **Fixed.** The title says a page and two cases. The description names the entry on pull request 9's merge and the handoff rewrites. |
| P19, note | Every sentence of the brief is addressed. The case was picked by order and not by the decision it bears on. | The first rewrite gave a reason for each case and named no decision, as A7 found. Each "Why this case" now names the decision it bears on, and each outcome says what it moves. |
| P20, note | A new Lead can find the brief, the plan and what is next. | Nothing to do. |
| P21, note | The check fails in a new clone until an address is pinned, and passes as a hosted check. | As the working rules say it should. |

## The second reviewer's statements

F is the second report's numbering. Only the ones it marked false,
overstated or not checked are here. Of the other 39 it marked 38
true and one, F35, not a statement of this change.

| Statement | What it said | Answer |
| --- | --- | --- |
| F14, overstated | "Ten log calls" is the count for a pattern that leaves out `log.Fatal`. | **Fixed** with P15. |
| F18, false | "The second arm is a Rails app." | **Fixed** with P7. |
| F21, overstated | A maintainer's overlay counter also copies `db.Open`'s settings, and its copy is stale. | **Fixed.** The row says so, and the lines are in the saved read. |
| F23, overstated | "Tram's helper returns a number for one" router. The limit is one pool. | **Fixed** with P17. |
| F26, overstated | "Differs from a plain one in four ways." | **Fixed** with P14. |
| F37 and F38, parts not checked | F37: what GitHub answered about the pull request at the moment of the merge could not be checked afterwards. F38: no output of the merge of pull request 9 is saved, so three parts of the log's account could not be checked. | **A reason, and a fix of the words.** The block's output was not kept. Both rest on the Lead's account and on the comment written on that pull request eight seconds after the merge. The entry now says so. "Nobody did" is now "the Lead did not". |
| F42, overstated | The log said Board's tests name kinds of statement "on two" processes. They are two pools in one test process. | **Fixed** in the log entry. |

## What the third agent added

| What it said | Answer |
| --- | --- |
| The page said Board carries "tests with two server processes". No Board test starts a process. They stand two routers in one process. | **Fixed.** The page says tests that stand two routers on one file. |
| The second reviewer's own remark that 139 and 71 were counted against an earlier revision is wrong. | Nothing in the change rests on it. The handoff's count is now 143 and 73 at the revision the saved read names. |

## The second look

Two more AI coding agents of the second kind, started on 14 December
2026 by [a second saved script](second-workflow.txt), side by side
and without seeing each other. Each made its own clone from the
remote and saw the branch at `37f4e01`. Between them they made 64
tool calls in 285 seconds, by the tool's count.

| Return | Who | What it was given | What it came back with |
| --- | --- | --- | --- |
| [second-answers.txt](second-answers.txt) | A checker | The branch, this page, the three first reports, and the job of holding every answer against the branch | A verdict on each row, and eleven things false or newly broken |
| [second-fresh.txt](second-fresh.txt) | A fresh reader | The branch without this folder, the brief, and the job of finding what in the plan cannot be done as written | 20 points: 4 high, 12 medium, 2 low, 2 notes |

A is the checker's numbering and R the fresh reader's.

| Point | What it said | Answer |
| --- | --- | --- |
| A1 | The row labelled F37 answered F38. F37's own part had no row. | **Fixed.** One row for both, which says what each rests on. |
| A2 | Four parts were not checked, not three. The count of statements marked true was wrong. | **Fixed** in both places. With F38 now in the table, 39 are not listed: 38 true and F35. |
| A3 | "None is written for a request" is false: a failed or cancelled request gets a line. Three lines written to standard error were left out of the count. | **Fixed.** The page says no line is written for every request and counts two prompts and a newline. The row for P15 is corrected. |
| A4 | The saved search of Board prints nine lines, not five. | **Fixed.** Five about the relay, three that end a program which cannot start, one in the demo command. |
| A5 | The answer to P17 described a row that did not say it, and that row still said "read first" of a test already read. | **Fixed.** The answer points at the bullets that say it, and the row says the test is read and saved. |
| A6 | The observations table called Tram's counted session "framework". By the page's own rule a new test that calls it is "written to find out". | **Fixed.** |
| A7 | The answer to P19 claimed each case was chosen for a decision. Neither paragraph named one. | **Fixed.** Case 1 names the first decision and case 2 the second. The outcomes table has a column for what each moves. |
| A8 | The rule said it would read three cases. Its table was written for two. | **Fixed** with R15. |
| A9 | The last line of the check was not in the description, which was still the first version's. | **Fixed.** The description is written again for the final commit and carries that line. |
| A10 | This page said a fresh agent "then read" it, above a section that said not yet run. | **Fixed.** This section is that reading. |
| A11 | The second person of case 2 was picked by "nearest", which was not defined. | **Fixed** with R8. |
| R1, high | The comparison for the Lead's statement log could not be run. A plain build has no log, and the invitation trial reads a crossed pair from that log. Its judging program has no plain way. The pin was not named, and on public `main` the changed line is gone. The observation was not named. | **Fixed.** It runs at the pin the log was used at. The subject is observation 2 on copy B and on its saved control. A small program is written for it and judges nothing. All three ways are read from the client's side. "Differ" is defined, with the odds of three above three by chance and a repeat. That the line is gone on public `main` is now in the saved read and in the observations. |
| R2, high | The Lead's cause was to be pushed to a public repository before the reader started, and nothing kept the reader from opening it. | **Fixed.** The log gets the SHA-256 of the cause and of the users' words before anyone is asked. The texts are pushed after the reader returns. The reader is told not to open this repository and lists every address it opens. |
| R3, high | "No case" compared Pat's list with Sam's. They are never the same list. | **Fixed.** It compares the status of the two answers, and each person's own second pin. |
| R4, medium | Both copies' guides already say what happens in case 1, a citation of a guide was not classed, and "cannot be started", the saved state and the attempt were undefined. | **Fixed.** The page says what the Lead expects and that the case is what is left afterwards. A guide's sentence points to a cause and shows nothing about the run. The three terms are defined. |
| R5, medium | The run for case 1 was added on the Lead's word. The author's brief and the plan do not name it, it repeats observation 11, and the script that makes the author's folder would copy this page after a merge. | **Fixed in part, and a reason.** Observation 11 has one person and sends no arranging request to the old version, so this is another run, and the page says so. The author's second message will name it as a separate item that is never judged, and is saved on the trial's branch before it is sent. It was not yet there when this was written. The script on that branch now leaves out `questions` and `reviews`. The author's folder was made before either held anything of this. The plan on that branch gains its line when the branch next takes `main`. |
| R6, high | One run without the recordings against the range of three with them is outside that range by chance half the time. The mode was not named, and no backup ran in the runs compared. | **Fixed.** Twelve runs on Tram's default journal: baseline and backup, with and without, three of each. A difference counts only when baseline and backup agree. The odds of one alone are stated. |
| R7, medium | The addition changes what the builder builds and the load of the timed runs. "Every run" did not say which. The plan's status line did not mention a change after its review. | **Fixed.** The runs are named: observations 1 to 6 and not 7. The section says the times are taken with the recordings running. The status line names the section and who read it. |
| R8, medium | The second person was picked by two tests with no order between them. A save with no answer and equal times were not covered. | **Fixed.** The last request sent before the slow save by somebody else and answered with success. No answer is the slowest of all, and of two equal the first sent. |
| R9, medium | "Where a mode fails, that plan already asks" is wider than the plan. | **Fixed.** The page gives the two conditions under which the plan asks, and says that in the result the Lead expects it does not. |
| R10, medium | Case 2 has no version before and after, and the backup job's own output had no folder. | **Fixed.** The material is listed for each case. The job's output goes in the first folder as the app team's own, with the limit that another operator's job may print nothing. |
| R11, medium | "No line for a request that succeeds" is contradicted by the backup plan: Board logs a signal it could not save and still answers success. | **Fixed.** No line for every request. The page says which lines can stand beside an answer of success. |
| R12, medium | The four changes had no rule for a test that fails once or twice, did not say which tests, or whether they come before the tests are moved. "Where it can be moved" had no test. | **Fixed.** One paragraph says how Board's tests are run and counted. The changes come before the move and again after it if the counter remains. A file moves when every assertion holds unchanged. |
| R13, low | A result for each test needs `go test -json`. | **Fixed.** |
| R14, medium | The outcomes left gaps: evidence from neither folder, one thing of three that shows nothing, no run at all, and a true cause that is not the Lead's. | **Fixed.** The outcomes are stated by kind and by written or seen at the moment, which the checker says for each thing. "Rests on" and "right" are defined. "Not run" is an outcome. |
| R15, medium | With one case and one "no case" the rule gave no trial though nothing had been enough. Three cases were undefined. | **Fixed.** The rule reads live cases, however many. No live case named from what was written recommends the trial. |
| R16, medium | The brief asks for an observation that would change a decision. No outcome moved any of the three. | **Fixed.** Each outcome has what it moves, and each case names the decision it bears on. |
| R17, low | The brief's sentence about an extra assignment was not on the page, and the log's promise to ask Drew before a third case changes the order was not either. | **Fixed.** The sentence is quoted and answered, with what is added to whom. The promise is on the page. |
| R18, medium | The kinds did not place a build of the old version, a long line typed into a shell, the backup job or a copy's guide. | **Fixed.** A shell, Git and `/proc` are in the first kind and a typed line stays there however long. A guide, the backup job and a build or run of the app's own versions are the app team's own. |
| R19, note | No other contradiction found. | Nothing to do. |
| R20, note | "The second kind" is defined on other pages. | **Fixed.** Linked. |

The checker also marked two rows of this page as not holding, P19
and the one on the check's last line. Both are A7 and A9 above.

## The third look

Two more AI coding agents of the second kind, started on 14 December
2026 by [a third saved script](third-workflow.txt), saw the branch at
`f250296`. One held each answer of the second look against the
branch. The other read only the lines that commit changed and tried
to show them false. Between them they made 83 tool calls in 258
seconds, by the tool's count. Neither marked a point high.

| Return | What it came back with |
| --- | --- |
| [third-answers.txt](third-answers.txt) | Of 31 rows, 22 hold, 8 hold partly and one, on the pull request's description, it could not check. Eight corrections. |
| [third-attack.txt](third-attack.txt) | Eleven defects: 4 medium, 7 low |

C is the first report's list of corrections and K the second's
defects.

| Point | What it said | Answer |
| --- | --- | --- |
| C1 | Moving F38 into the table made "39 true of the other 40" wrong. | **Fixed.** 38 true of the other 39, and F35. |
| C2 | The row for P15 still said "none is written for a request that succeeds". | **Fixed.** |
| C3 | "Read and saved" of Tram's test across two routers: the test file itself was not in the saved read. | **Fixed.** The script now saves the lines of that test that count, and the saved read is made again. |
| C4, K4 | The page said the trial's branch "carries" the words that ask the author for the run. No branch did. | **Fixed.** The page and this one say they are saved there before they are sent, and were not yet there. |
| C5 | "It always builds with the log" is false: one control builds without it. | **Fixed.** "Its runs of record build with the log." |
| C6 | A fourth line can stand beside an answer of success: Tram's for a password reset that could not be queued. | **Fixed.** |
| C7 | A build of the old version made during the diagnosis still fitted all three kinds. | **Fixed.** The third kind names it as its one exception. |
| C8, K1 | The pick of the second person and its fallback used different tests. Equal saves in different runs had no order. | **Fixed.** First, somebody whose request was sent after the save and answered with success before the save was. Failing that, the last answered with success before the save was sent. Equal saves go by run, then by time since the run began. |
| K2 | The slowest save could come from one of the twelve runs that keep no recordings. | **Fixed.** Only the plan's backup runs of record are read. |
| K3 | Observation 11 is not "one person": its pass includes observation 2, in which Sam sends an arranging request. | **Fixed.** The page says what observation 11 does and that it does not on purpose send that request to the old version. |
| K5 | Only one of the two programs stops for want of the line. The other stops sooner, at the pin. | **Fixed** on the page and in the observations row. |
| K6 | "One time in ten" is for one number and one pair of ways. Twelve such comparisons are made. | **Fixed.** The page says so and that one by chance is to be expected, which is why a difference is run again. |
| K7 | Eighteen runs is a floor, and the four changes may be run twice. | **Fixed** in the table of what is added. |
| K8 | "In the baseline runs and in the backup runs alike" could be read as either direction. The check covers one journal mode. | **Fixed.** The same number, the same direction, both. The plan says the check says nothing of the write-ahead arm, and case 2 says so if its save comes from there. |
| K9 | "Not run" did not cover a copy whose upgrade does not finish. | **Fixed.** |
| K10 | A case that ran and that no agent was asked about fitted no outcome. | **Fixed.** A seventh outcome, "not explained", and the rule is not applied when a case has it. |
| K11 | The third "prompt" is a newline. | **Fixed.** Two prompts and a newline. |

Each of the eight rows the checker marked as holding partly is one of
its corrections: A2 is C1, A3 is C2, A5 is C3, R1 is C5, R5 is C4, R8
is C8, R11 is C6 and R18 is C7.

**What is not done.** Nobody has run any of the plan. The Lead read
the third round's fixes and no agent has. The parts that ride on the
pin move and on the backup trial are read again by those pieces of
work's own blind reviews before they run.

## The merge

The hosted checks on the final commit `b01fc41` were read first, and
five of five had succeeded. The block in [the working rules](../../AGENTS.md#how-a-change-reaches-main)
was run once on 15 December 2026 and made `f6e0837`. [Its output](merge.txt)
is saved as written, but for the two lines the tool adds to the
commit message, its attribution and its session, each of which a
note in square brackets replaces.
This section and that file were added on the branch
`trial/inheritance`, since the merge could not record itself.

## What the Lead ran afterwards

| What | Result |
| --- | --- |
| [The script](../../questions/operator-read.sh) that makes the saved read, in the same clone of Tram | It ran to the end and wrote 203 lines after the first round. The checker ran it too and got the same 203. After the second round it has one more section and writes 221, which the third round's checker also got. After the third it saves the lines of Tram's test and writes 230. |
| `python3 bin/check-handoff` | Its last line for the final commit is in the pull request's description. The hosted check on that commit runs the same program. |
