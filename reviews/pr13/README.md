# The review of pull request 13

Pull request 13 records [a second question from Drew](../../questions/operator-brief.md)
and [the Lead's reading and plan](../../questions/operator.md). It
builds nothing. Two agents reviewed its first version and a third
checked their points. This page answers every point.

## Who read it

Three AI coding agents of the second kind, started on 14 December
2026 by [a saved script](workflow.txt). Each made its own clone from
the remote and saw the branch at `e050d60`. None saw the Lead's
conversation, and the two reviewers did not see each other.

| Return | Who | What it was given | What it came back with |
| --- | --- | --- | --- |
| [plan.txt](plan.txt) | A reviewer | The branch, the working rules, a read-only clone of public Tram, and eight things to look for | 21 points: 3 high, 8 medium, 7 low, 3 notes |
| [facts.txt](facts.txt) | A second reviewer | The same, and the job of trying to show each statement of fact false | 47 statements checked: 1 false, 5 overstated, 3 parts not checked |
| [check.txt](check.txt) | A third agent | The same, and both reports | Every point stands but two, which stand partly. Two falsehoods neither reviewer named. |

The returns are saved as they came. The script is saved with the name
of the agents' kind taken out.

## The first reviewer's points

P is the first report's numbering.

| Point | What it said | Answer |
| --- | --- | --- |
| P1, high | The rule "the first observation at which two people got different results from the same action" picks almost nothing, because few observations have two people doing one thing. | **Fixed.** The page no longer picks by rule. It names the case, one process on the old version beside one on the new, with Pat and Sam, three steps, and what counts as no case. |
| P2, high | "Measured against plain" could not be run as written, had no threshold and left out the Lead's own statement log. | **Fixed.** Two comparisons, each with its runs and its rule: seven calls swapped in Board's tests, and the invite link's join on a plain build, with the Lead's log off and with it on. Board's counter has no plain twin, and the page says why. |
| P3, high | The rule for recommending a trial could not be applied to most results. | **Fixed.** Five outcomes for a case, and a table that says what follows from every pair. The pin move names no cause and is taken out of the rule. The log's wording now matches the page's. |
| P4, medium | What an operator had "at that moment" cannot be rebuilt after a run, the run was not picked by rule, and the Lead would judge its own case. | **Fixed.** [The backup plan](../../trials/backup/README.md#recorded-for-another-question-and-never-judged) now records three things during every run, with no expectation beside them. The run is picked by rule. A fresh agent explains and another checks. "Already asks" is corrected to "where a mode fails". One more baseline run shows whether the recordings change the slowest save. |
| P5, medium | Nothing on the trial's branch told the judging program to keep what the servers write. | **Partly, as the third agent found.** The judging author's brief on that branch asks for it and was pushed before the author started, after this pull request's first commit. The run for case 1 goes into the author's second message, saved on that branch before it is sent. The plan page on that branch gets a line when the branch next takes `main`. |
| P6, medium | Nobody was named to write the two users' words, and the judging program's record shows passes, not causes. | **Fixed.** The Lead writes them as the inheritance plan has a correction written, and saves them first. Before that, the Lead writes the cause from the run's record and pushes it. |
| P7, medium | "The second arm is a Rails app" is wrong, the comparison cannot run on one process, and the claim about Rails' log had no evidence. | **Fixed.** The Rails app is arm C. Case 1 exists in arm A only and no Rails copy is compared. The claim is gone. |
| P8, medium | The three kinds overlap. | **Fixed.** They are now sorted by who wrote a thing and when, with a rule for a typed command against a written file, and the table's first row is relabelled. |
| P9, medium | The branch did not name itself on the handoff page. | **Fixed.** In flight names `brief/operator` and pull request 13. |
| P10, medium | Five stale or contradicting places on the handoff page. | **Fixed.** Pull request 11's paragraph says merged. The counts are 143 and 73. Step 2 names the revision last looked at and where the saved read ends. The inheritance paragraph has a dated line on where its branch stood. The page and the handoff say which kind of agent can be started. |
| P11, medium | "Change the copy so it no longer matches" left the change open. | **Fixed.** Four named changes, one at a time, each with Board's tests three times. |
| P12, low | Two of three parts named no place for their record. | **Fixed.** A table says where each goes. |
| P13, low | "Nothing here adds an assignment" was not true of the agents and runs it added. | **Fixed.** The page says it adds no trial, and a table lists every run and agent it does add. |
| P14, low | "Only one pool in one process" and "four ways" said more than Tram's comments do. | **Fixed.** The one difference is quoted, the rest are named as limits of the count, and the saved lines now hold the comment the first range cut. |
| P15, low | The search for log calls used a narrower pattern for Tram than for Board and missed three kinds of output. | **Fixed.** One pattern for both, saved with what it leaves out. The counts are restated: eight log calls in the packages a served app links, one line when a server starts, six calls in the templates that end a program which cannot start. None is written for a request. |
| P16, low | The one connection of Board's counter was not in the saved read. | **Fixed.** It is. |
| P17, low | Tram's test across two routers was listed and not read. | **Fixed.** It is read and saved. The row now says Tram's helper counts one pool, which can serve two routers, and Board's tests open two pools. |
| P18, low | The log entry's title read as a result, and the diff carries changes the description did not name. | **Fixed.** The title says a page and two cases. The description names the entry on pull request 9's merge and the handoff rewrites. |
| P19, note | Every sentence of the brief is addressed. The case was picked by order and not by the decision it bears on. | The case is now chosen for the decision, and the page says why each. |
| P20, note | A new Lead can find the brief, the plan and what is next. | Nothing to do. |
| P21, note | The check fails in a new clone until an address is pinned, and passes as a hosted check. | As the working rules say it should. |

## The second reviewer's statements

F is the second report's numbering. Only the ones it marked false,
overstated or not checked are here. It marked the other 41 true.

| Statement | What it said | Answer |
| --- | --- | --- |
| F14, overstated | "Ten log calls" is the count for a pattern that leaves out `log.Fatal`. | **Fixed** with P15. |
| F18, false | "The second arm is a Rails app." | **Fixed** with P7. |
| F21, overstated | A maintainer's overlay counter also copies `db.Open`'s settings, and its copy is stale. | **Fixed.** The row says so, and the lines are in the saved read. |
| F23, overstated | "Tram's helper returns a number for one" router. The limit is one pool. | **Fixed** with P17. |
| F26, overstated | "Differs from a plain one in four ways." | **Fixed** with P14. |
| F37, part not checked | No output of the merge of pull request 9 is saved, so three parts of the log's account could not be checked. | **A reason, and a fix of the words.** The block's output was not kept. The entry now says that the account is the Lead's and points to the comment written on that pull request at the time. "Nobody did" is now "the Lead did not". |
| F42, overstated | The log said Board's tests name kinds of statement "on two" processes. They are two pools in one test process. | **Fixed** in the log entry. |

## What the third agent added

| What it said | Answer |
| --- | --- |
| The page said Board carries "tests with two server processes". No Board test starts a process. They stand two routers in one process. | **Fixed.** The page says tests that stand two routers on one file. |
| The second reviewer's own remark that 139 and 71 were counted against an earlier revision is wrong. | Nothing in the change rests on it. The handoff's count is now 143 and 73 at the revision the saved read names. |

## What the Lead ran afterwards

| What | Result |
| --- | --- |
| [The script](../../questions/operator-read.sh) that makes the saved read, in the same clone of Tram | It ran to the end and wrote 203 lines |
| `python3 bin/check-handoff` | Its last line is in the pull request's description, for the commit that carries this page |

A fresh agent then read the rewritten page against these answers.
[What it found](#the-second-look) is below.

## The second look

Not yet run when this page was first committed.
