# Lead's log

Append-only, oldest first. Dates are UTC, so `git log` can show the day
before. Add one dated entry for each decision, handoff or correction. Say what was decided, why, what was rejected and what
would reopen it. [NEXT.md](NEXT.md) holds the current state. This file
holds how we got there. Fix an earlier entry by adding a new one.

## 2026-12-13 · A new Lead inherits from the repository alone

**Who.** A fresh Lead session. The previous Lead's session was lost and
none of its conversation was available. Everything here came from this
repository, PR #1 and public Tram.

**What the repository showed.**

* `main` at `9c0b02c` held only the starting setup. Its handoff still
  described the first session with an open verdict. All research was on
  `trial/personal-pins` at `3cee869`, 34 commits ahead, as open PR #1.
  Its three hosted checks passed on that head. GitHub recorded no review,
  no comment and no issue.
* A default clone of this repository fetched `main` alone. Read without
  outside help, that handoff says to start the pins trial from nothing.
  Drew's pointer to PR #1 prevented a rerun of finished work. This is
  the first inheritance failure of Test Track itself.
* The branch handoff names one open question, the quiet list, with a
  runnable start and reviewer budgets.
* Nothing recorded what the Lead may publish or merge, why earlier
  choices were made, which questions were set aside or whether either
  recommendation for Tram's guide had reached Tram. The first handoff
  listed four later directions. The second handoff dropped them.
* Tram moved 16 merges past our pin within the same day. The pin is
  `48de5321250d`. Public `main` was `8851fe55dd89` when read.

**Read in Tram's source, not yet run.** Tram's decision D66 says private
streams and delivery across processes need separate evidence. At the pin,
`Context.Broadcast` signals subscribers held in one router's memory and
is a method on a request's context. Fizzy sends its pin updates from a
job. Whether a Tram job or a second process can reach an open page is
what the quiet trial can measure.

**Decided.** Verify `3cee869` from a clean checkout before integrating
it. Then make `main` carry the real state, add the conventions a fresh
Lead needs and a check that fails when they rot. Resume with the quiet
list. It is the right next question. It is where Tram's own log asks for
outside evidence.

**Would reopen this.** A verification failure at `3cee869` that the
hosted checks missed.

## 2026-12-13 · History before this log, reconstructed

Nobody wrote these down as decisions. The inheriting Lead read them out
of commits and findings. Treat each as the record's best account, not
as the earlier Lead's reasoning.

| Decision | Reason the record gives | Where |
| --- | --- | --- |
| Start with Fizzy's personal pins after a board move. | A small change in access tests whether a team can keep rules correct as a feature evolves. | `3262e30` |
| Keep one app, Board, with its migrations and history. | The vision asks for one substantial application so later changes have consequences. | `57d16c7` |
| Pin public Tram `48de5321250d` and try newer revisions only in disposable copies. | A comparison needs a fixed dependency. Five upgrades were tried and none moved the pin. | [Baselines](BASELINES.md#pins) |
| Record the retention question before the first build. | Two apps could show the same nine lists and keep different pins. | `e697411` |
| Hide a pin while access is gone and keep the row. | It costs one row and no cleanup job. Fizzy's two cleanup jobs gave four outcomes by timing alone. | [Finding 001](findings/001-personal-pins.md) |
| Clear and refresh a page that Back restores. | Chromium restored a stale private page without a request. | `5a639c1` |
| Send a notice with no title and read the list again under the current login. | A sender that chose its recipients early leaked a title to a removed reader while both screens looked right. | [Finding 002](findings/002-delayed-titles.md) |
| Check for changes every three seconds instead of using Tram's stream. | The maintainer read Tram's stream contract as public snapshots on one router. A personal list has per-session forms. | [Titles observations](trials/titles/observations.md#what-changed-hands) |
| Work on idle reads before asking for delivery across processes. | The edit arrived in all three two-process runs. The quiet minute cost 19 list reads. | `74e9caa`, `9c35622` |
| Ask Tram for two guide examples and no API. | Ordinary app code passed both trials. | [For Tram](findings/upstream.md#requests) |

**Not in the record.** Who the maintainers and reviewers were, their
own reports, whether Drew reviewed PR #1 and whether anything was sent
to Tram.

## 2026-12-13 · The inherited results hold on a second machine

**Done.** From a clean checkout at `cb6ad51` the inheriting Lead repeated
every check the machine could run. [Baselines](BASELINES.md#results-we-rely-on)
lists each one. All held on Go 1.26.12 and Chrome for Testing 158, two
major versions past the first runs. Board also took the documented
upgrade to Tram `8851fe55dd89` with no edit.

**Not repeated.** The Rails runs need Ruby 4.0.10. Firefox, WebKit,
Go 1.27.5 and PostgreSQL 17.12 were not installed. Those rows stay
first-run only.

**What slowed the inheritor.** A clone with one branch. A stale handoff
on the default branch. A prose count of four evaluator controls where
five now run. Reviewers named in findings with nothing to say who they
were. None of it was in the code. All of it was in how the work was
left.

**This is a self-check.** The Lead who repeated these results is the
Lead who will build on them. A second machine and newer tools count
for something. A second mind did not look.

## 2026-12-13 · Conventions for surviving a lost session

**Decided.** `main` is the handoff and always names unfinished work.
[NEXT.md](NEXT.md) has five fixed sections. This log records why.
[BASELINES.md](BASELINES.md) holds pins, numbers and every outside
revision we cite. [findings/upstream.md](findings/upstream.md) tracks
what we ask of Tram. [bin/check-handoff](bin/check-handoff) fails in
hosted checks when a page, link, cited commit or pin goes wrong.
[AGENTS.md](AGENTS.md#arriving-with-no-memory) tells a newcomer what to
run first and records the Lead's brief in Drew's words.

**Why a check.** The pull request asked whoever integrated it to keep
the individual commits. A squash would have broken 24 cited revisions
and every `git archive` recipe without any test noticing. A request in
prose is a wish. Now a stranded commit fails the build.

**Rejected.** A decision log as large as Tram's. It has 2,218 lines and
a new Lead needs the last few decisions first. GitHub issues as the
backlog. They are missing from a clone and a session may lack the
credentials to read them, as happened with Tram's tracker today. Notes
kept outside the repository. The next Lead may be a different kind of
session with no access to them.

**Would reopen this.** A fresh Lead who still starts in the wrong place.
Try it. Hand a new session this repository with no prompt beyond
"continue" and record its first wrong turn.

## 2026-12-13 · The quiet trial counts at the database and uses two maintainers

**Decided.** Keep the inherited question and its two budgets. Add eight
more observations in [the plan](trials/quiet/README.md). Count SQL
statements in each process with a measuring build kept outside Board.
Run eight tabs and no tabs beside one tab. Try a write that is not a
request. Give the same handoff to two maintainers separately and tell
neither about the second process.

**Why.** The inherited run counted browser requests and inferred the
reads from source. A design that pushes over a socket would score zero
on that count whatever its server did. Fizzy's source shows a third cost
model. Rails pays a small read per process ten times a second and
nothing per tab. Board pays per tab. One tab cannot tell those apart.

**Why two maintainers.** Both earlier trials rest on one maintainer's
first choice. If two fresh maintainers choose differently, the first
confusing step belongs to the maintainer more than to Tram.

**Rejected.** Telling the maintainer about two processes at the start.
The trial exists to learn whether Tram's documented path leads there
unprompted. Running Fizzy's cable for comparison. This machine lacks
Ruby 4.0.10, so that side stays a source reading and is labeled as one.

**Would reopen this.** A measuring build that cannot reproduce 19 list
reads on the old app.

## 2026-12-13 · Integration waits for Drew, and a brief that stopped two maintainers

**Integration.** All four hosted checks passed at `48535b6`. The Lead
called for a merge commit of pull request 1. The session's permission
system refused the merge. The Lead did not try another route to the same
end. [NEXT.md](NEXT.md#waiting-on-drew) asks Drew. Until he answers, the
rule that `main` is the handoff is an intention. The open pull request
is the only signpost a newcomer gets.

**The brief.** The first handoff asked each maintainer to keep a running
journal of what they tried and why. The model's safeguards read that as
a request for its internal reasoning and stopped both agents at their
first message. Neither had touched its copy. The second brief asks for
the change and a factual summary. That covers the files, the commands,
the observed output, each document consulted outside the app in order
and what stayed unverified.

**What this costs the method.** We learn what a maintainer did and
which document they opened first. We no longer get their account of why.
Read first attempts from the commits they leave.

**Would reopen this.** Drew declining the merge. Then the default branch
needs a pointer some other way and the Lead should ask him how.

## 2026-12-13 · The counter found the old 19 before judging anything new

The quiet trial's measuring program logs SQL in each process through a
patched scratch copy of Tram. On Board `3d5b09c` it counted 19 list reads
and 19 session lookups per quiet tab-minute, 159 for eight tabs and none
with no tabs. That matches the browser count in finding 002 and confirms
by measurement what was only read in source. A reader that can never
check again failed observations 4 and 7. Both happened before either
maintainer's work was read. [Numbers](trials/quiet/observations.md#the-old-app).

Two things were learned on the way.

* A Go build overlay refuses files in the module cache. Counting inside
  a dependency takes a copy and a `replace`. Tram has no hook for
  logging statements, so an application that wants to know its own query
  count has to wrap the driver itself.
* Read in Tram's source at the pin, not run. `jobs.Serve` starts job
  workers only when the app passes schedules. Each worker then looks for
  work once a second. Board passes none, which is why no tabs cost no
  statements. An attempt that reaches across processes through the job
  queue would start that standing work. Watch for it in observation 3.

## 2026-12-13 · Two maintainers built the same signal and stopped at the same wall

Both maintainers finished a first working version of the quiet list
without knowing the plan or the two-process condition. Both used Tram's
stream as a message with no content for each account and kept the
authorized read. Both wrote their own socket code and a dummy update to
get there. Both wrote in the app's guide that a signal stays inside one
server process and kept a slow timed check for that reason. Measured on
two processes, neither showed an edit within 12 seconds, and a list
stayed on screen after a sign-out handled by the other process.
[Numbers](trials/quiet/observations.md#two-first-attempts).

**Decided.** Run the second round the plan called for. Give each
maintainer the unseen cases and the two-process condition. Hold them to
the pinned Tram with no fork. Ask them to stop and name the missing call
if a budget cannot be met in a way they would maintain. The second round
answers what an application has to own to cross processes today. That is
the evidence Tram's own decision D66 says it lacks.

**Why not stop here.** The first round already matches the plan's second
verdict. Stopping would leave "the smallest thing that would have let
the maintainer finish" as the Lead's guess. A guess about another team's
framework is what this project exists to replace.

**Kept in mind.** The two maintainers are the same kind of agent. They
chose the same query and the same reconnect delays. Treat their
agreement as one strong case, not two.

**Added outside the plan.** A deploy case. Stop the reader's process
with eight tabs connected, save a title through the other process and
start it again. The old app and both attempts caught up within two
seconds and the process exited at once. Nothing to report to Tram there
except that it held.

## 2026-12-14 · The relay goes into Board and Tram gets seven new requests

Both maintainers passed every budget in the second round, on two
processes, with app code alone. Both built a relay through a new table.
[Numbers](trials/quiet/observations.md#the-second-round).

**Decided.** Board takes maintainer B's version, at `c32db1f`. The plan
said to keep app code that passes. Every check was run again on the
tree in this repository before the finding was written.

**Why B's and not A's.**

* B's table holds one row for each account and nothing ever deletes
  from it. A's adds a row for each signal and trims old rows while
  saving.
* B's reader runs inside an open stream's own request. A's runs on its
  own goroutine and calls `Broadcast` on a request that belongs to
  someone else. Both lean on Tram's internals. B's leans less.
* B's page checks once a minute and A's every five. That check is all
  that catches a lost signal, a silent socket or a direct write.
* B's statement budget is a test in the app's own suite.

**What it costs.** One list read a minute for each open tab, where A's
costs none. 143 lines of statement counter. A's quieter page was the
better answer to the question as first asked. The safety check won.

**Both verdicts in the plan came true, in turn.** The first round
passed on one process and failed on two. That verdict says to write
down the smallest thing that would have let the maintainer finish. It
is a broadcast outside a request, U5 in [the ledger](findings/upstream.md#requests).
The second round passed with app code alone. That verdict says to keep
it and expects "no change for Tram". The Lead departs from those four
words. Passing took about 450 app lines, a migration and a call Tram
does not promise, built twice the same way. That is a cost to report,
and U5 to U8 report it.

**Found outside the plan.**

* Tram's own stream element reconnects in a loop when a socket opens
  and then drops. U3.
* A transaction that reads before it writes fails at once on SQLite
  when another process writes. U4. It was found by accident. A case
  written to break B's relay showed saves arriving whole seconds late.
  The Lead took that for two writers waiting on one file and was wrong.
  The servers' own statement log showed the slow server idle and the
  request late out of the browser. The small test written to chase the
  stall found the real fault instead. **Kept from this:** print what
  the server ran before blaming it.
* Three statement counters were written in one trial. U9.

**Rejected.** Adding the two-process run to hosted checks now. The
workflow runs only on `main` and on pull requests, so a change to it on
this branch could not be seen to work. It waits for the branch to
reach a pull request.

**Not done.** PostgreSQL, a balancer, HTTPS and a third process. One
maintainer put its own list of what it read in order from its session
log. The Lead did not ask for that and did not read the log.

**Next.** A save that reads before it writes, asked of a fresh
maintainer on two processes. It tests whether U4 is a trap people walk
into or a corner nobody visits. [NEXT.md](NEXT.md) has the outline.

**Would reopen the adoption.** A newer Tram that lets Board pass the
quiet run without the relay. A lost signal in any run. A PostgreSQL run
that skips one.

## 2026-12-14 · Pull request 1 is on main

Drew approved the merge the session had refused twice. Pull request 1
went into `main` at `06a02b0` with a merge commit, so its history is
kept. The merge deleted the branch `trial/personal-pins`. All four
hosted checks passed on `main` afterwards.

**Decided.** Merge `main` into `trial/quiet-list` and keep working
there. The branch already held every commit, so only history changed.
A rebase was rejected. It would have renamed commits that the findings
cite.

**Left as it is.** The `NEXT.md` on `main` still says pull request 1
is waiting. The Lead did not push a correction straight to `main`.
Nobody asked for that, and a change to the default branch should pass
the hosted checks first. It is put right when this branch lands, which
needs a pull request and Drew's word.

## 2026-12-14 · Drew widens the brief: pull requests, a blind reviewer, more agents

Drew wrote: "Work autonomously towards the vision. Open prs and get a
blind reviewer to review them and merge. Leverage subagents freely and
efficiently". [AGENTS.md](AGENTS.md#who-decides-what) quotes it.

**Decided.** Every change now reaches `main` through a pull request
that a blind reviewer has read and the hosted checks have passed.
[The steps](AGENTS.md#how-a-change-reaches-main) say what blind means
here. The Lead still decides what to merge and answers each point of a
review in the pull request.

**Decided.** The two-process run joins the hosted checks, with the
test that records the SQLite fault. A pull request can now show that a
change to the workflow works. That was the reason for leaving it out
the day before.

**Unchanged.** Sending anything to the Tram team still needs Drew's
word. The new sentence does not mention it.

**Would reopen it.** A reviewer that only agrees. If two pull requests
in a row draw no defect, change who reviews or what they are given.

## 2026-12-14 · Two blind reviews, and Tram answers before being asked

Two blind reviewers read pull request 2 and a third agent ran Board on
a newer Tram. [The review page](trials/quiet/reviews/README.md) lists
every point and what the Lead did with it. The first review found
twelve things outside the app. The second found nine small things in
Board's code and no lost signal or leak.

**Corrected.** The measuring program passed an old app that still
polled 19 times a minute, once one table name in its SQL was quoted. It
knew the list read by its spelling. It now stops when it cannot see a
list read during the page loads, and the hosted job runs the old app
and requires it to fail.

**Corrected.** The `crossed` case counted pairs of saves as crossed
without checking. Some ran two seconds apart. A reviewer found why: a
click on a page that is not the front tab of its browser context
returns one or two seconds late. That was the open question "what held
the browser". The earlier 48 pairs cannot be sorted afterwards. The
program now prints the gap and judges only pairs that crossed.

**Learned.** Public Tram changed both faults of the third finding
within hours, working from this repository. Its decision log names the
finding. Nobody sent a request and nobody spoke to the Tram team, so
independence held. The ledger gains a status for it: answered and
never sent. A request is verified only when our own reproduction
passes on Board's pin.

**Decided.** Fix the instruments and the wording in pull request 2 and
leave Board's code as it is there. Every number in the finding was
measured on Board `c32db1f`. The nine code points go to the next
branch, `pin/tram-head`, as a second commit after the pin move, so a
changed number can be traced to Tram or to Board. Two pull requests
were rejected. They would touch the same generated files in turn and
cost two review rounds.

**Decided.** The next request is an invitation link with a limit, not
a limit of three pins. The three-pin rule was invented to walk a
maintainer into a fault that Tram has since changed. The reference app
has a join code with a limit and saves it under a row lock, so there
is real behaviour to compare. A new member is also a new way to gain
access, which tests whether an inheritor remembers Board's relay. The
vision asks for membership and visibility to interact.

**Decided.** Reports and briefs from agents are kept as plain text.
The handoff check reads every hexadecimal word in a Markdown page as a
commit, and a report names commits in copies that are gone.

**Reordered the open questions.** The pin move comes first and the
save that reads first comes second. A new third: Tram leaves SQLite in
rollback-journal mode where the reference app's Rails turns on
write-ahead logging, and one probe saw a six-second read in one
process fail a save in the other. MySQL joins the list because Tram
now commits to it. "What held the browser" is closed.

**Would do differently.** Three agents timed things on one four-core
machine at once, and one ran CPU loops meanwhile. It said so. Each
brief now says what else is running, and timing runs take turns.

**Would reopen it.** A run on Board's new pin that shows either fault
again. A reviewer who finds that the instrument fixes hide a failure.

## 2026-12-14 · Keep comparisons with the application

**Decided.** Keep [comparative benchmarks](benchmarks/README.md) here.
Each [first-round version](trials/quiet/observations.md#the-end-of-the-first-round)
showed all nine renames on one process. Neither showed a rename made
through the other process within twelve seconds. Keeping the trial beside
Board lets a reviewer repeat that failure and measure the cost of the fix
without maintaining another app. The pin move and the invitation trial
stay first. The scale tests are proposals.

**Would reopen it.** Another application needs to run the same comparison
and carrying Board along prevents it.

## 2026-12-14 · Where the new question lands

**From Drew.** The entry above, the vision's new section, [the
comparisons page](benchmarks/README.md) and the lines added to the open
question on several processes reached the Lead as one patch on
14 December 2026, with Drew's approval. The Lead applied it unchanged
in a commit of its own. The vision is Drew's, and "Decided" in the
entry above is Drew's decision.

**Checked.** Every link in the patch resolves. Its account of the
first round matches [the table](trials/quiet/observations.md#the-end-of-the-first-round):
both versions showed 9 of 9 renames on one process and 0 of 9 through
the other within twelve seconds. The command on the comparisons page
was run as written on Board and ended inside every budget.

**Decided.** The order of work is the Lead's. Three things.

* The pin move and the invitation trial stay first, as the patch says.
  Board's relay has nine open review points. A load test now would
  measure code that is about to change.
* The comparison of one copy with several moves up the open questions,
  to follow the PostgreSQL check. It was seventh.
* The slow read on SQLite stays ahead of both. The new section asks
  for the first limit of one binary and one database. The Lead expects
  it on SQLite before any second machine: one writer at a time, one
  connection in each process and a long read that can fail a save in
  another process. That is already [seen in probes](trials/quiet/observations.md#public-tram-a-few-hours-later)
  and can be measured on one machine with what Board has. The trial
  behind a balancer needs three things Board has never had: the browser
  cases on PostgreSQL with two processes, a balancer and HTTPS.

**Kept apart.** The comparisons page separates a component test, a
user action and a sustained mix. Every number in the quiet trial is a
user action on one machine. None is a capacity claim, and listing the
quiet run on the comparisons page does not make it one.

**Rejected.** A separate application for benchmarks. The vision says
to keep the comparison beside the application and its history.

**Would reopen it.** A first limit that shows somewhere other than
SQLite's single writer. Drew putting the scale question ahead of the
invitation trial.

**Corrected by the blind review, before this entry reached `main`.**
[The reviewer](benchmarks/reviews/README.md) found three statements
above that say more than the repository holds. Not every number in the
quiet trial is a user action. The count with no tabs, the standing
reads of a quiet minute, the test on two SQLite connections and the
probes are component tests. What is true: every number was taken on
one machine and none is a sustained mix. The nine open review points
are about Board's code, its guide and its page, not only its relay.
And the check of the command was the Lead's own, on `main` at
`99a2919`. Its output is now saved and the reviewer repeated it. The
review also changed the comparisons page in five places, each adding a
guard: freshness across copies now rules out a capacity claim, since a
copy that tells only its own readers would otherwise look faster.

## 2026-12-14 · Board's pin moves to the Tram that answered

**Decided.** Board's pin moves from Tram `48de5321250d` to
`7ecde694adb9`, on the branch `pin/tram-head`, in a commit that changes
nothing else about the app. That Tram holds both changes made in
answer to the third finding. An agent and a blind reviewer had each
run it in disposable copies first, as [the baselines](BASELINES.md#pins)
ask. The next trial asks what a maintainer writes when a save must
read first. On the old pin it could only find the fault again.

**Rejected.** Staying on the old pin until Tram tags a release. Tram
has no tags, and Board would then test a Tram nobody will adopt.
Moving to the newest public commit instead. Nobody has run it.

**Verified.** Requests U3 and U4, on Board's own pin and with our own
reproductions. [The numbers](trials/quiet/observations.md#board-on-the-new-pin)
for everything else came out the same. `crossed_test.go` was turned
around. It expects no failure through Tram's connections and keeps a
control that opens SQLite the earlier way and must fail in every pair.

**Corrected.** The handoff on `main` says this move met the second
upgrade to rename a generated name under hand-written code, and that
a second case makes friction F3 a request. The Lead wrote that without
dating the two renames. Tram's history shows one rename, made on
13 December 2026. Board met it twice, the second time under code a
maintainer wrote on the old pin with the old names. Tram's guide at
the new pin names the new pair as what a hand-written query should
call. One rename met twice is not a second case. F3 stays friction and
no request U10 exists.

**Not explained yet.** `controller error on "GET /pin-version": HTTP
500` appeared once more, in the Lead's full quiet run on the branch.
An agent had seen it once on the same Tram. Nobody has recorded it on
the old pin. Nothing the run measures failed. A copy of Board that
logs the error is being run until it shows. The likeliest cause, read
in Board's code and not shown: a tab that leaves while its socket is
still opening cancels the relay's first read. That would be the code
reviewer's third point and not Tram's.

**Would reopen it.** A Tram on which either of the first two shapes of
`crossed_test.go` fails, or the control stops failing. The logging
copy showing that the error line comes from Tram.

## 2026-12-14 · The error line explained, and one hosted failure that is not

**Learned.** The unexplained `HTTP 500` line of the entry above is a
tab that closed while its plain version check was in flight. A copy of
Board that logs the error printed `context canceled` beside it on its
tenth run. The Lead's guess in that entry, the socket's handshake, was
wrong about the path and right about the kind. Tram logs every error
it does not recognise as a server error, and it does so on the old pin
as well. [The observations](trials/quiet/observations.md#board-on-the-new-pin)
have the detail.

**Decided.** Board stops returning that error on `/pin-version`, with
the code reviewer's third point. The wider cost goes to the ledger as
request U10: an operator cannot tell a visitor who left from a
database that failed. It had three sightings from three sources before
it was written down. The entry above says no request U10 exists. It
meant the rename. The number now belongs to this request.

**Not explained.** The hosted delayed-titles replay failed once on the
commit that moved the pin and passed when run again on the same
commit. The Lead could not reproduce it in twenty local runs, formed a
guess about the browser driver from its source and could not show the
guess in 700 rounds of a test written for it. The instrument is left
as it is. Changing it on a guess would hide the next failure.

**Would reopen it.** A second `no new list` on any run. An error line
that still appears after Board's change.

## 2026-12-14 · The code review's nine points are answered

**Done.** Board's code answers all nine points of the blind code
review, in one commit after the pin move. [The review page](trials/quiet/reviews/README.md#what-was-done-about-the-app-code)
says what was done for each and how it was shown. An AI coding agent
wrote the change to the Lead's brief. The Lead read the diff, ran the
checks and counted the page's requests before and after.

**Decided.** A relay that sees the signal numbers go back starts over
by itself, and the guide also says to restart after a restore. The
reviewer offered either. Both were taken, because a guide line alone
fails silently for whoever does not read it. The price is one
statement a minute on a process with a tab.

**Decided.** Board swallows the error of a cancelled request on
`/pin-version` only. Doing it for every controller would be Board
writing the framework's error handling, which is request U10.

**Rejected.** Folding the fixes into the pin-move commit. A number
that moved could then belong to Tram or to Board.

**Would reopen it.** The second blind review showing that a fix hides
a failure, or that a test passes with its fix undone.

## 2026-12-14 · Two branches meet on one page

**Done.** Pull request 4 merged first. `pin/tram-head` then took a
merge from `main`. The handoff and this log had changed on both sides
and were settled by hand.

**Kept from each.** The pin branch had dropped the question the pin
move answered and corrected the one about renamed names. The vision
branch had moved the question about several copies up, to follow
PostgreSQL. The open questions now carry both: the pin branch's
numbers and wording, with several copies as question 4. This log keeps
the vision's two entries first because they reached `main` first. The
entries are in the order they reached `main`, not the order they were
written.

## 2026-12-14 · Two plans written before their trials

**Decided.** The next two trials each have a plan in the repository
before anyone builds or measures: [an invitation link](trials/invite/README.md)
and [a backup while people work](trials/backup/README.md). Each states
what a pass means, what the Lead expects to see, what would change our
minds and how each check is shown able to fail. One pull request
carries both and one blind reviewer reads both.

**Decided.** The two maintainers of the invitation trial are AI coding
agents of two kinds, one for each copy. Every maintainer so far was of
one kind, so two that agreed could have agreed for that reason.

**Decided.** The backup trial is the first step toward the vision's
question of how far one binary and a database go. It needs one machine
and nothing from Drew. Tram's decision log asks for a full application
comparison before it changes SQLite's journal mode, and Tram's guide
recommends a long read for every backup. No trial here had measured
either.

**Rejected.** Starting with one copy against several behind a
balancer. It needs PostgreSQL with two processes first, which nobody
has run, and separate machines or a service need Drew's yes.

**Rejected.** Writing the plans after the first attempts, when the
cases are easier to choose. The quiet trial added an observation after
reading both designs and had to say so.

**Would reopen it.** A blind review that finds an observation two
people could score differently, or a brief that gives a case away.

## 2026-12-14 · Tram moved again, read and not run

**Seen.** Public Tram was `ef08e5aa4c76` on 14 December 2026, 29
commits after Board's pin. The Lead read the history and ran none of
it. The blind review of this branch was running and the machine was
its to time on.

* Tram's decision D149 adds a count of SQL calls to controller tests.
  That is part of request U9, which nobody sent, and its log does not
  name this record. It counts one request's handler. Board's counter
  also counts a background reader, so Board may still need its own.
* Tram's vision gained "Scale horizontally" the same day Drew added
  the same question to ours. Tram lists requests, jobs and uploaded
  files as what several copies must share. Board's third finding met
  something else first: a live update sent through one process never
  reached a reader on the other. Requests U5 to U8 are that evidence
  and are unsent.
* Tram's guide moved from `README.md` to `REFERENCE.md`. Our links
  name a revision, so none broke.

**Corrected.** The handoff said Tram "now says MySQL is first class".
Tram's vision calls it a long-term commitment, and its decision log
says "Today Tram supports SQLite and PostgreSQL". `db.Open` refuses a
MySQL URL at the pin and at the newer head. The open question now says
so. The Lead's earlier wording came from Tram's vision and not from
its code.

**Decided.** No second pin move on this branch. The next one is its
own branch after the plans, and tries Board's tests on Tram's counter.

**Would reopen it.** Tram changing `app/` or its streams, which would
touch requests U5 to U8 and U10.

## 2026-12-14 · The plans after their blind review

**Done.** A blind reviewer made 20 points on the two plans. All 20
were accepted, some with a different fix from the one proposed.
[The review folder](trials/invite/reviews/README.md) has the report,
the Lead's decisions as written before any change, and what every
agent returned.

**How.** The Lead wrote a decision for each point first. Four agents
then checked the reviewer's claims against sources, two applied the
decisions and two of another kind looked for what was still loose.
Of 62 claims 51 held and 11 held in part. The critics found twelve
loose places, nine of them brought by the revision itself, and the
Lead fixed those by hand. A reviewer's report was not taken on its
word, and neither was the revision.

**Decided.** The limit's pass in the invitation trial counts only in a
session that first caught the faulty copy. The window between a count
and an insert is about a millisecond, and nobody knows yet whether a
program on this machine can release two requests that close. The plan
finds that out before it scores anyone.

**Decided.** The backup trial loses its third arm, write-ahead logging
with a looser sync setting. An app cannot choose that setting through
Tram, and stopping a process cannot show what the setting risks. The
page says so and records the first as something to report.

**Corrected.** The Lead expected the write-ahead log to shrink after a
backup. It does not at SQLite's defaults. The Lead also assumed
Board's seed could supply eight people with four managers. It makes
two people and one manager.

**On the two kinds of agent.** The second kind is one Drew told the
Lead on 14 December 2026 to use as it saw fit. Nothing new is spent.

**No capacity claim.** The earlier entry called the backup trial a
first step on the vision's question. It measures who waits behind one
backup on one machine. It says nothing about how many people Board
can serve.

**Would reopen it.** A program that cannot catch the faulty copy in
three tries, or a probed statement about SQLite that Board's own build
contradicts.

## 2026-12-14 · The review of the whole branch is answered

**Seen.** A blind reviewer read `pin/tram-head` at `340ce83` and ran
nearly every claim on it again. Nothing lost, nothing leaked, no error
page, no run outside a budget. [Seven low points](trials/quiet/reviews/README.md#the-blind-review-of-pull-request-3).
Three were about the code review's own fixes. The look back missed two
cases the guide said it noticed. Reading the version once on a return
made a tab behind a blocked socket wait three seconds. The random
reconnect wait retried sooner than before, and the evidence the Lead
cited for it measured Tram's element and not Board's page. Ten
sentences in the record were wrong or leaned on runs nobody saved.

**What an earlier entry said would reopen it, happened.** The entry
"The code review's nine points are answered" named this: "a test
passes with its fix undone." One clause of the F3 fix was proved by no
test. The clause is gone. A verifier then showed the guard that stays
had no test either, and Board has one now that fails without it.

**Decided.** Every point taken as true. Five acted on in full, the
sixth in its ten parts, and one of the three notes in the seventh. The
other two notes stay as they are, with reasons on the reviews page.
Four small code changes at `672d8da`. A second agent of another kind
undid each alone in a copy. For three the count went back. The fourth
is the removed clause, which has no count that can move.

**Decided.** The look back is not widened. The guide now says what a
running process cannot notice and to restart every process after
deleting rows. Never handing a number out twice would cost a table
rebuild, for a fault that needs rows deleted by hand under a running
server and still heals at the page's one-minute check.

**Decided.** The reconnect wait is the old wait plus a random part of
up to as much again, 8 to 16 s at the ceiling. That is twice the
ceiling of Tram's own element. No attempt now comes sooner than before
the random part existed. A tab without a socket checks every three
seconds, so the price is a socket that returns later.

**Decided.** Board still swallows a cancelled request's error on
`/pin-version` only. The reviewer's test shows the line with Tram
alone on both pins, which is better evidence for request U10 than
Board's own.

**Rejected.** Spreading the version read each tab makes when its
socket closes, or the three-second checks. It would slow the sign-out
that now shows in 0.02 s, for a load nobody has measured. It is a
known limit. What a restart costs with many tabs is one run of 12.

**Rejected.** Adding the reviewer's two failing tests to Board. A test
that asserts a known limit fails forever or asserts the fault. They
are kept as evidence with what they printed.

**Corrected, two earlier entries.** "Board's pin moves to the Tram
that answered" says nobody had recorded the error line on the old pin.
Both maintainers had, for another cause: the new build serving a
database without the table ([a-second.txt](trials/quiet/reports/a-second.txt)
line 99, [b-second.txt](trials/quiet/reports/b-second.txt) line 122).
"The error line explained" counts three sightings of an abandoned
request. Two were that, the code reviewer's and the Lead's. The
maintainer's was the same kind of line from a stream closed for a
session the server had ended, and no visitor had left.

**Corrected.** Four mistakes of the Lead's own, beyond the sentences
the review named. The decision said the new wait copies Tram's
element; Tram's stops doubling at four seconds. The decision said the
random part does nothing when the server is back at once; twelve tabs
then spread over 0.218 s. The verifier's brief said a test proved the
guard that stays; none did. And during the review the Lead ran a fetch
in the shared clone of Tram that moved its `origin/main`. The reviewer
read Tram by pinned revision, so its report does not depend on it.

**Saved late.** The logging copy's patch and its ten runs, the twenty
repeats, the 700-round program and two hosted job logs are under
`trials/quiet/reviews/pr3/lead-runs`. From now on a run the record
cites is saved in the commit that cites it.

**Checked once more, and one rule broken.** Two more agents read the
answers against the report, the saved output and the handoff, and
named 27 places, some of them twice. The Lead changed all but two.
Among them: three pages said a stale signal is never relayed without
saying "unless the process notices", and this entry said every code
change had a count that went back. The two left alone came from the
Lead's set-up and not from the record. Their clone was made from the Lead's checkout and not from
the remote, against the rule written after pull request 4. So it
carried two local branches the remote never had, and the list of
remote branches in their brief named two that GitHub had removed when
their pull requests merged. `git ls-remote --heads origin` is the
list to trust.

**Would reopen it.** A lost signal on an ordinary path. A count on
Board's page that shows a restart with many tabs hurting a server. A
reader left waiting at a socket that cannot open.

## 2026-12-14 · An agent with no memory tried to follow the plans

**Seen.** The blind reviewer had read the two plans as a critic.
Nobody had tried to follow them. After `plan/next-trials` took `main`
and became pull request 5, an agent of the second kind got a clean
clone made from the remote at `819c76d` and was told to arrive as a
Lead with no memory. The arrival steps, the export recipe and the
invitation plan's commands all ran as written. It still named ten
gaps. Two lines of the handoff described the trial as it was before
the blind review changed it. The brief had two places to fill in that
no page explained. Eight steps of the plan left the runner to guess.
[Each gap and its answer](trials/invite/reviews/README.md#a-second-check-by-an-agent-with-no-memory).

**Decided.** A session of the judging program belongs to one copy,
and the control that shows the instrument is fine enough is built
from that copy. Observation 4 is twenty double submissions and
observation 6 is five returns. One of each could pass or fail by luck.
No maintainer had started when these were written.

**Decided.** The invitation trial runs on `trial/invite`. The handoff
names the branch before it exists.

**Corrected in earlier entries.** "The plans after their blind review"
says the critics found nine loose places brought by the revision. It
was eight: one that a critic marked new was, in the critic's own
words, older than the revision. The same entry says the window
between a count and an insert is about a millisecond. That was the
Lead's guess and no source gives it. "Two branches meet" says the
entries are in the order they reached `main`. On the plans branch the
two entries about the plans sit before "The review of the whole
branch is answered", which reached `main` first. They stay where they
are, because this log is only added to. And where an entry says Drew
told the Lead to use a second kind of agent, the message is not quoted
in AGENTS.md because it names a product. AGENTS.md now says that.

**Rejected.** Moving the log's entries into the order they reached
`main`. An entry that moves is an entry a link or a reader can lose.

**Would reopen it.** A maintainer, reviewer or Lead who has to guess
at a step the plan now claims to give.

## 2026-12-14 · The answers to that check, read once more

**Seen.** One more agent read the last entry's changes against the
report, in a fresh clone from the remote at `6410e52`. The recipe and
the plan's commands ran again as written. [It named seven things](trials/invite/reviews/README.md#a-second-check-by-an-agent-with-no-memory),
and each is answered there.

**Corrected in the last entry.** It says the two entries about the
plans sit before one entry that reached `main` first. There are two
such entries. "Two plans written before their trials" also sits
before "Tram moved again, read and not run".

**Corrected.** The plan said every observation starts on a fresh file
made the same way. Observations 9 and 10 make their files differently
and the plan now says so. AGENTS.md said product names for agents are
kept out of this repository. The last lines of each commit message
this Lead writes name the tool that made the commit, so the sentence
now speaks of pages and saved reports.

**Left open on purpose.** No page can tell a later Lead which second
kind of agent Drew named or how to start one, because no page names a
product. The plan says so. A later Lead learns it from its own
session.

**Would reopen it.** Drew deciding that the pages may name the kinds.

## 2026-12-14 · Tram moved a third time and read finding 003

**Seen.** While the two maintainers of the invitation trial were at
work the Lead fetched public Tram. It was `f43e7fb85be7`, 54 commits
after Board's pin and 25 after the last look. An agent of the second
kind read the range with Git and ran nothing. [Its return](findings/upstream-tram-f43e7fb.txt)
is saved. The Lead checked the sentences the ledger quotes against
Tram's source at that revision.

**What it means for Board.** Tram's decision D153 lets a public page
follow writes made through another server: each server reads the
shared database once a second for what its open public streams depend
on. Its decision D157 links finding 003 at this repository's commit
`9286c12` and keeps a private list current in its own blog between
tabs of one browser only. It says an app that needs other writers
"has a different problem". Board has that problem: another person, on
another device, through another process. So Board's relay stays, U8 is
answered for public pages and open for a page that belongs to one
account, and U5 and U7 are untouched. U6 is unchanged in the code, and
Tram chose script of its own for its list as Board did.

**Decided.** Record it on `trial/invite`, the branch in flight, as the
last look was recorded on the plans branch. Run nothing: the machine
was timing nothing yet, but the maintainers were using it. The pin
does not move here. Tram rewrote the inside of its stream code, and
the quiet run has to be seen on the new revision first, on a branch of
its own.

**Not checked.** Whether the new public polling could be bent to
carry Board's per-account signals. Whether Board's quiet minute or its
reconnects change on the new stream code. Tram's issue tracker.

**Would reopen it.** A Tram revision that carries a signal for one
account's page between servers, or Drew deciding to send U8.

## 2026-12-14 · Seven corrections to what the last entry says of Tram

**Seen.** A second agent read the last entry and the ledger's new
sentences against Tram's source at `f43e7fb85be7`, told to assume they
overstate. [It corrected seven](findings/upstream-tram-f43e7fb-check.txt).
The Lead checked each against the source and applied them to the
ledger and the handoff.

**Corrected in the last entry.** It says each server reads the shared
database once a second for what its open public streams depend on.
Only a server where the app installs `PollPublic` does, only while
such a stream is open, and it checks a cache revision and a first
upload, not everything the page depends on. A failing check backs off
to 32 s. The entry also says Tram chose script of its own for its
list as Board did. Tram's page uses a BroadcastChannel between tabs
and an ordinary fetch. Board's page wrote its own socket code. They
are alike only in not using Tram's element.

**Kept.** What the entry concludes. Tram's guide says of the stream
Board's list uses: "Neither follows writes on another server."

## 2026-12-14 · The invitation trial's first run, and a program that is not yet trusted

**Seen.** Four reviewers returned. Two wrote [the judging program](trials/invite/judge.py)
and ran it, 35 sessions in all, each kept under [`out/`](trials/invite/out/ledger.tsv).
A third ran the earlier trials' cases on each copy and all ten runs
passed. A fourth [checked the program against the plan](trials/invite/reports/verifier.txt).
In the two whole sessions at the plan's counts, copy B passed every
observation the program ran. Copy A passed all but observation 5. In
one race of twenty a person pressed Join, was saved as a member, and
was then shown the page for a closed link, because the manager's
replacement landed before the person's browser asked for the page the
join sends it to. The checker's own session showed the same, one in
twenty.

**Seen of the program.** The checker listed seven places where it
asserts less than the plan asks, and showed two with faulty copies of
its own that passed: a copy whose old link one process still accepts,
and a copy that joins the board's number to a code.

**Decided.** No result is written into the observations page as a
pass until the program is fixed. [Each of the seven points has a
decision](trials/invite/briefs/judge-fix.txt), committed before the
fixing reviewer started. A second checker follows it. The rule copy A
fails is kept as the earlier reviewers read it: the answer a person
gets is the page their browser shows. The brief adds a measurement of
the same thing with no timing in it, reported apart from the score.

**Decided against.** The Lead fixing the program. The plan gives it to
reviewers who have not seen what the maintainers said, and the Lead
has.

**Not decided.** Whether copy A's failure goes back to a maintainer.
That waits for the fixed program to say the failure stands.

**Not checked.** Anything by the Lead's own run. Everything above is
the reviewers' word and their saved output.

**Would reopen it.** The second checker showing a fix incomplete.

## 2026-12-14 · The fixed program, and a second round that runs

**Seen.** A fresh reviewer mended the seven places and ran both copies
again. Copy B passed every observation, in session 39. Copy A failed
observation 5 in session 38: in three races of twenty a person was
saved as a member and then shown "This invite link doesn’t work". The
reviewer's measurement takes the timing out. It answers a join through
one process, replaces the link through the other, and only then asks
for the person's next page. Copy A showed the closed page five times
of five, in session 56. Copy B showed the boards five times of five,
in session 57. [All of it is on the observations page](trials/invite/observations.md).

**Seen of the program.** A second checker called four of the seven
mended and [three only partly](trials/invite/reports/verifier-2.txt):
the old link's late tries, the reading of the code's source in
observation 8, and what counts as an answer. Its own two faulty copies
were both caught, one of them only in the races that fell one way.

**Decided.** [The second round](trials/invite/second/README.md) runs.
Its condition was written before the fixed program returned: the
measurement on copy A shows a member the closed page. It does. Copy A
goes, with [a report in a manager's words](trials/invite/second/report.md),
to two maintainers who have not seen it, one of each kind. A critic
read the round's plan first and [its eleven points are answered
there](trials/invite/second/README.md#what-a-critic-found-before-the-round-ran).

**Decided.** Two of the three go to the next reviewer, who must close
them before the new copies are judged: the late tries, with the
cookies a browser holds, and what counts as an answer. [That
brief](trials/invite/second/briefs/judge-a1.txt) was committed before
either new copy existed. The third stays open. Observation 8 reads the
source for a statement that changes the code after it is made and can
miss one. Its measured half caught the checker's faulty copy.

**Decided against.** Holding the maintainers until the program is
mended a third time. What they are handed is copy A and the report.
Neither depends on the program.

**Not checked.** The measurement by anyone but the reviewer who wrote
it and the second checker who ran it again.

**Would reopen it.** The next reviewer or checker showing that the
measurement reads a page wrongly.

## 2026-12-14 · Tram moved a fourth time and answered U10

**Seen.** While the second round's maintainers worked, the Lead
fetched public Tram. It was `eac4f7b90da0`, 75 commits after Board's
pin and 21 after the last look. An agent [read the 21 for the
Lead](findings/upstream-tram-eac4f7b.txt) and ran nothing. Decision
D164 begins "Confirmed for the router", links the test this
repository keeps for U10 at `main`, and changes the server log: a
request whose visitor left now logs `request canceled on` where it
logged `controller error on`. Decision D165 adds a job for one record,
queued inside the transaction that changed it. Decisions D166 and D167
measure page reads behind a waiting write on SQLite with one
connection.

**Decided.** U10 is marked answered and not verified. I3 and I4 each
say what Tram's head now holds. Nobody sent U10. It is the third row
Tram answered from this public record.

**Seen by the way.** The agent's reading disagreed with one line of
the invitation trial's observations. The first maintainer of copy A
reported that `go tool tram db:migrate --help` exited 2. The Lead ran
it on copy A and it exited 0. The row now says both. The agent also
pointed at `UseFormToken` in Tram's test support. It is in the pin,
and neither first maintainer found it when a test needed a form token
from a page with no form.

**Not decided.** When the pin moves. It is still a branch of its own
after the invitation trial.

**Not checked.** Anything on Board. The Lead checked the quoted log
texts, the job's two functions and the helper against Tram's source,
and no more.

**Would reopen it.** Board on a newer pin still logging a closed tab
as `controller error on` once `ended` is taken out.

## 2026-12-14 · Eight corrections to what the last entry says of Tram

**Seen.** A second agent [checked the Lead's new sentences](findings/upstream-tram-eac4f7b-check.txt)
against Tram's source at `eac4f7b90da0`, told to assume they overstate
or misquote. It found no misquotation and eight sentences that say
more than the source does. The Lead checked two of the eight against
the source and applied all of them to the ledger, the handoff and the
observations page.

**Corrected in this log.** The last entry says a request whose visitor
left "now logs `request canceled on` where it logged `controller error
on`". That holds only when the action returns the cancellation and
nothing else. Another error after the visitor left keeps `controller
error on`, with ` (request canceled)` at the end of the line. The
entry also says decision D164 links the test "at `main`". It links it
by commit, at `8a0a057`, which is a merge on `main`.

**Corrected in the ledger.** The same condition in row U10, and what
the line says once a response has begun. Errors that Tram answers with
a status other than 500 are not logged before or after. The stream's
line needs an ordinary close during that reader's own snapshot. In row
I4, both pairs of page reads missed, not two reads, and only D166
names the journal mode.

**Corrected on the observations page.** Copy A's tests call
`FormToken()` 20 times, on 18 lines. The page said 18.

**Corrected in the entry before the last.** It says the next
reviewer's brief was committed "before either new copy existed". It
was committed at 12:20 UTC, three minutes after the two maintainers
started and before either had committed anything. Their first commit
is stamped 12:21.

**Not checked.** The agent could not run anything, so the Lead's run
of the help flag stands on the Lead's word. The source at the pin
agrees with it.

**Would reopen it.** A run on Board at a newer pin that prints a line
the corrected row does not predict.

## 2026-12-14 · The invitation trial is judged, and what Board does next

**Seen.** Three reviewers and a checker judged the second round, each
from a brief alone, in sessions 58 to 92. Their returns are under
`trials/invite/second/reports` as returned. Copies C and D both pass
R1 to R4 of [the second round's plan](trials/invite/second/README.md#decide-what-a-pass-means).
Copy A, run again by a program changed a third time, fails
observation 5 in 3 races of 20 and the measurement with no timing 5
times of 5. Copy B passes everything again. [The observations](trials/invite/observations.md#what-the-reviewers-found)
have every number and [finding 004](findings/004-invite-link.md) says
what follows.

**Checked by the Lead.** The verdict lines of sessions 59, 60, 65, 66,
69, 80, 81 and 92, the ledger rows of 58 to 92 and the twenty-run
summaries of R4, each read in the saved output and held against the
report that cites it. The Lead ran no session. The program's 93 unit
tests pass in this repository.

**Decided: copy C's extra sentence passes R1.** Copy C tells a member
at a replaced address "This invite link has been replaced. It lets
nobody else in. You stay on Night market and need no new link." R1
forbids a page that says the link does not work. The program passes
the page because the adapter lists the sentence as accepted, and a
reviewer and the checker both said that is a judgement. The Lead's:
the report was about a person who could not tell whether they were
in, and this page tells them. A stricter reading would fail it. The
verdict is marked as the Lead's wherever it is given.

**Decided: two requests and four smaller rows for Tram.** F1 met a
second independent builder and is now U11. Four maintainers of four
sent a form without a valid token and none found Tram's helper for
it. That is U12, though all four were in one trial, because the four
worked apart on two different tasks. F9, F10 and F11 are friction
met inside this trial only. I5 records that every two-server test in
Board runs on a harness Board owns. Nothing was sent.

**Decided: Board takes copy B, on a branch of its own.** The vision
says to keep one application alive and let membership changes
interact, and a join by link is a new way to gain access. Copy B and
not copy D, for one reason: copy B's join reads
before it writes, so Board's own tests would then lean on Tram's
transaction at every pin move. Copy D keeps copy A's save, which
writes first and passed without Tram's change. What copy B leaves
open is written in [the handoff](NEXT.md#reviewer-only): a member at
a replaced address is told the link does not work, and nothing limits
tries. Nobody has reviewed its code.

**Decided: the pin moves before the backup trial runs.** The backup
plan names the pin of 14 December. Tram is 75 commits past it after
one day and is working on SQLite's connections now, by its decisions
D166 and D167. A result on a pin Tram has left tells its team less,
and U10 cannot be verified until the pin moves. The plan's one line
changes, with an entry here, before any run.

**The Lead's expectations.** Two of three were wrong in the first
round and five of six in the second. They were written down so that
a result could not be bent toward them, and that is all they were
good for.

**Moved.** The blocks that build the reviewers' folders left the
handoff for [a page in the trial's folder](trials/invite/rebuild.md).
Its export names Board's commit, where the handoff's recipe took the
newest. The Lead ran the export as it now stands and the app came out
file for file the one the reviewers judged from.

**Not checked.** No person has repeated a run. Each session ran once.
The Lead did not run copy B as part of Board, and did not run the
rebuild page's second and third blocks again after moving them.

**Would reopen it.** A session of the saved program, run again from
the rebuild page, that gives another verdict for any copy. A person at
a replaced address in copy C who reads its sentence as "you are not
in". A code review of copy B that finds its join wrong in a way no
observation looked at.

## 2026-12-14 · Main moved while the trial ran

**Seen.** Drew merged pull request 6 into `main` while the invitation
trial's branch was open. It puts a banner at the top of the README and
adds two pictures under `.github/assets`. Nothing else changed.

**Done.** The branch `trial/invite` took `main` by a merge, with no
conflict, before its own pull request was opened. The handoff check
and its tests pass on the result.

**Not checked.** How the banner looks. The Lead read the README's
diff and did not open the pictures.

**Would reopen it.** Nothing here.

## 2026-12-14 · The README becomes a front page with one row per finding

**Who.** Not the Lead. Drew asked the AI coding agent that looks after
the organization's repository settings to rewrite the README for a
first-time visitor. Drew also said the Lead's workflow could change so
that the page stays that way. That agent wrote this entry.

**Seen.** The README had a section per trial. Each was written for a
reader who already knew Board, Fizzy and the people in the scenario,
and a fourth was on its way. Nothing on the page said what Test Track
is, what a trial is or what each folder holds.

**Decided.** [README.md](README.md) now says those things, gives each
finding one row in a table and keeps the commands to try it.
[AGENTS.md](AGENTS.md#the-front-page) says how to keep the page.
[The handoff check](bin/check-handoff) fails when a numbered finding
has no link from it.

**Corrected by Drew the same day.** The first draft kept the old
opening question about fifteen years and added a note on who does the
work and what independent means. Drew asked for a page that reads as
professional documentation, with neither. Both are gone, and the rule
is in AGENTS.md.

**Rejected.** A line limit on the page, because any number would be
arbitrary and easy to raise. A table generated from the findings,
because a finding's title states its decision and a visitor needs the
question first.

**Not done.** The row for the invitation trial. Its finding is on
`trial/invite`, which adds a section to the old README. Whichever of
the two branches merges second writes that row. [NEXT.md](NEXT.md) is
unchanged, so this branch is not under In flight.

**Would reopen it.** A reader who cannot tell from a row what was
learned, or enough findings that the table stops being quick to scan.

## 2026-12-14 · The review of pull request 7, and what it changed

**Who.** Three AI coding agents reviewed, each started by the Lead
from an empty folder with a brief and a fresh clone: a blind reviewer
of the first kind, a checker of numbers of the second kind and an
agent of the second kind who followed the rebuild page. Four more,
two of each kind, then corrected the pages, each in files of its own,
from the review's points and the Lead's decisions. A reviewer of the
second kind ran one control. [Every return and every answer](trials/invite/reviews/pr7/README.md)
is with the trial.

**Seen.** The reviewer marked three points as blocking the merge and
all three were right. The finding said Tram has nothing that carries
a message across a redirect. Tram's generated password reset carries
one with a cookie, in code Board already has. The entry above this
one said copy C's verdict "is marked as the Lead's wherever it is
given", and it was given unmarked in about ten places. Request U12
rested on three things that were false. Eighteen more points were
marked to fix, and most were overstatements: a number said of 240
pairs that was true of 120, "both answered it" where the reporter's
own address is not fixed, a maintainer's own list repeated as
something observed. The Lead wrote every one of those pages alone,
from the reviewers' returns. The rebuild page left out four of the
program's files, so the folder it built could not run the unit tests.

**Corrects the entry of the same day, "The invitation trial is
judged".** Three sentences of it are wrong. "The verdict is marked as
the Lead's wherever it is given" was false when written. It is true
of the pages as this pull request leaves them, and a search of them
made it so. "Four maintainers of four sent a form without a valid
token and none found Tram's helper for it" is wrong: Board's
signed-in test sessions already use that helper, through the sign-in
that Tram's test support gives every app. "Two requests and four
smaller rows" is now one request, U11, four rows of friction and one
row read in source.

**Decided: U12 is withdrawn before it was sent.** Three of the four
refusals were in scripts outside the tests, where no test support
applies. The counts it quoted, 20 and 13, were mostly Board's own
from before the trial: copy A added 7 and copy B none. Tram's guide
says a signed-in write with a missing token gets 403. What is left
is friction, row F12. The row U12 stays in the ledger, marked
withdrawn, so that its number is not used again.

**Decided: one control beyond the plan, and what it showed.** The
reviewer saw that copy B's write checks the places again as it
writes, so the limit might not rest on Tram's change at all, and that
no session had run copy B without the setting where one place is
left. A reviewer of the second kind added that control to the program
and ran it three times, sessions 94 to 96. The limit held in all 90
pairs. The person who did not join was shown an error page in 87 of
them. So Tram's change does not keep copy B's limit. It keeps a
person from an error page where they should be told the link is used
up, and, where there is room, from losing a join they should have
had. The finding's title and first paragraph now say that. No
expectation was written down before the control ran.

**Decided again: Board takes copy B.** The review said the earlier
entry gave one reason and did not weigh the one case where the copies
differ for a member. Weighed here. A person who has been on the board
all along presses Join on a page of a replaced link. Copy B tells
them the link does not work and copy D tells them they are on the
board. That is the page the manager's report was about, reached
another way, so copy D answers more of that report than copy B does.
Against copy D: it is copy A and 44 lines more, 512 app lines to copy
B's 353, it keeps every replaced code for good, and its save writes
first, so nothing in Board would lean on Tram's transaction. Board is
here to exercise Tram. It takes copy B with the gap written as [open
question 11](NEXT.md#open-questions), and the manager's report can be
given to a later maintainer of copy B.

**Decided: the reviewers' folder is built from the commit that
merged the plans.** The rebuild page cloned `main`. After this pull
request merges, `main` holds the maintainers' reports and the finding,
which the briefs keep from a reviewer. The page now checks out
`8a0a057` and copies the program in beside it.

**Decided: the statement logs behind the waits are saved.** The
reviewer could not check the waits because the logs were in a scratch
folder. They were still on the machine. They are under
`trials/invite/out/second/waits-logs` now, 24 files and 3.7 MB. The
Lead ran the trial's own script on the saved logs and it prints what
the saved output has. A count of the same 240 times puts every one in
the three narrow ranges the reviewer had reported. That is a script
that reads files and no session.

**Decided: the rule for friction says what was practised.** The
ledger said to promote a row when a second independent case appears.
Four rows had three or more cases and stayed. The rule now says a row
becomes a request when a second trial shows the same step holding a
builder up again, as F1 did, and that it is the Lead's call. Rows F9
and F12 say why they stay.

**Rejected: a request that a 500's log line carry its cause.** In the
control, 87 error pages from a database the other process held each
left one line that names the route and nothing else. Tram's decision
D103 keeps the cause out on purpose and its guide says so. The one
time a missing cause cost this team time is already request U10,
which Tram answered for a cancelled request. The control was built to
fail this way, so nobody had to look for the cause. It is recorded as
a sighting in row U10, with the servers' logs saved.

**Corrected by the agents who made the fixes.** The Lead gave the
agent correcting the finding seven passages already written. It found
three of them wrong against the saved files and did not write them as
given: that no maintainer had carried a message with a cookie, when
copies A and B each do so for a signed-out visitor; that both second
maintainers "stopped it for every link replaced from then on", when
only links replaced after the change were measured and one report
names an exception; and that the review found "three statements" of
the finding false. [Its return](trials/invite/reviews/pr7/fix-finding.txt)
has each.

**Main moved a second time.** Pull request 8 made the README a front
page with one row per finding while this review ran, and left this
trial's row to whichever branch merged second. The Lead merged `main`
into the branch, dropped the section this branch had added and wrote
the row.

**Not checked when this was written.** Nobody who did not make these
corrections has read them. The rebuild page's blocks have not been
run as they now stand. Both are the next step, and an entry after
this one says how they went.

**Would reopen it.** A check of these answers that finds one false.
For U12: a maintainer stopped by the form token inside a signed-in
test session. For the control: a run of copy B without the setting
that breaks the limit.

## 2026-12-14 · The answers to that review were checked, and what the check changed

**Who.** Three more AI coding agents, started by the Lead from an
empty folder, each with a brief and a fresh clone of the branch at
`453891f`. None had seen the answers made. One of the first kind held
each answer against the files and looked for new faults in the added
lines. One of the second kind recomputed every number in those lines.
One of the second kind ran the rebuild page's blocks as written and
made one measurement again. [Their returns and the answer to each
thing they found](trials/invite/reviews/pr7/README.md#the-check-of-the-answers)
are with the trial. The Lead made the corrections itself.

**Seen.** None of the three marked anything as blocking the merge. Of
the answers to the reviewer's 42 points, 38 held and four held in
part. The first agent listed six more things to fix and eleven notes.
Of 42 groups of numbers and quotations, three did not hold. The
rebuild page's three blocks ran as written, twice, and all five
folders came out file for file the same as the reviewers'. Session
92's measurement, made again from the rebuilt folder as session 97,
gave the same result.

**Corrects the entry above, "The review of pull request 7, and what
it changed".** Four sentences of it.

* "No expectation was written down before the control ran" is false.
  The control's entry in the program says it is caught only if it
  fails by an error page, and the brief predicted one in 29 or 30
  pairs of 30. Nothing was written about the limit, which is the part
  that surprised. The run showed 30, 29 and 28.
* "The entry above this one said copy C's verdict" names the wrong
  entry. `main`'s entry on the front page had come between. The
  sentence is in "The invitation trial is judged, and what Board does
  next".
* "87 error pages from a database the other process held" gives a
  cause that nothing saved shows. Each of the 87 left a log line with
  the route and no cause, and the statement logs show the write
  followed by a rollback. That the other process held the database is
  the Lead's reading, from [row U4](findings/upstream.md#requests): before
  Tram had that setting, a transaction that read before it wrote
  failed at once with `database is locked` when another process was
  writing.
* "An entry after this one says how they went." This is that entry.

**Corrects "The invitation trial is judged" once more.** "Five of six
in the second" should say five of six for at least one copy, as the
finding does.

**Corrected on the pages, each caught by the check.** The ledger's
row F10 said three maintainers met a refused sign-in, and two report
one. The front page's row gave copy C's verdict with no mark, the one
place the last entry's search had missed, and that entry's answer
said the row gave no verdict. Row F9 said each maintainer wrote in
the guide to migrate first, and two of the three were handed that
sentence. The generated lines in both cost tables include
`db/schema.json`, and no page said so.

**Decided: the reviewers' folder fetches one commit.** The last
entry's fix cloned the whole repository and checked the plans' commit
out. Every later commit was still in the folder, so the reports the
briefs keep from a reviewer were one command away. The block now
starts an empty repository and fetches `8a0a057` alone. The folder
holds 92 commits, as the reviewers' own did, no later one and no
remote. The page also says that the block copies in every session's
output, so the folder is for repeating a measurement and not for
starting a reviewer who must not know how a copy fared.

**Decided: session 97 is in the ledger.** It is the rebuild
follower's measurement of copy D, with the program as the control
left it. The ledger has 97 sessions in 304 rows.

**Decided: where the checking stops.** Each round of checking has
found less: three points that blocked, then none and six to fix. The
corrections above are small and one of them changes a block, so one
more agent runs the block and holds these corrections against the
files. After that the pull request merges unless that agent finds a
false sentence or a block that fails. Anything smaller goes under
[what stayed open](trials/invite/reviews/pr7/README.md#what-stayed-open).

**Would reopen it.** A sentence of these pages shown false against
the saved files. A reviewers' folder built by the page that holds a
later commit.

## 2026-12-14 · The last check of pull request 7, and why the checking stops

**Who.** Two more AI coding agents, started by the Lead from an empty
folder, each with a brief and a fresh clone of the branch at
`7fd0010`. One of the first kind held the last corrections against
the files. One of the second kind ran the rebuild page's three blocks
as written. [Their returns and the answer to each thing they found](trials/invite/reviews/pr7/README.md#the-last-check)
are with the trial.

**Seen.** The blocks ran as written for both, and the folder the
changed block builds holds the plans' commit, the 91 before it and
nothing later. The first agent was asked to list apart the sentences
it could show false. It listed three, and sixteen smaller things.
None of the three is about a result: how many reviewers fixed the
program, whether one row of the review's page says what was caught,
and a table that said two maintainers did nothing about a refused
command where each added a sentence to the guide. Two of the three
were in the commit it was given to check, in lines the Lead wrote to
answer the check before.

**Corrects the entry above.** Four places.

* "the brief predicted one in 29 or 30 pairs of 30". The brief gave
  those numbers as what the other control had shown and asked for a
  control whose expected failure is an error page. "Predicted" is the
  word of the reviewer who ran it.
* "the statement logs show the write followed by a rollback". Each
  session prints the statements of its first four pairs, so the saved
  output shows that for 12 of the 87 error pages.
* "as the reviewers' own did". That their folder held 92 commits is
  the Lead's count in that folder. No saved file has it.
* "Four sentences of it." Three are corrections. The fourth is a
  promise kept.

**Decided: the pull request merges after this, with no fourth
round.** The entry above said it would merge unless the last check
showed a sentence false. It showed three, so by that rule the Lead
corrected them first, and the smaller things with them, and held each
correction against the lines the agent cited. Nobody else has read
those corrections, and the review's page says so. The Lead stops
there for these reasons. The review found three faults that blocked
the merge. The check of its answers found none that blocked and six
to fix. This check found three sentences of bookkeeping, two of them
written to answer the round before. Each round finds less, and what
it finds now comes from answering the last one. The next round would
be paid for by the next trial. A false sentence found later is
corrected as these were, with an entry here.

**Would reopen it.** A sentence about a result shown false: a count,
a verdict, or what a copy did.

## 2026-12-14 · Drew asked what inheriting a feature costs, and a usage limit cut three pieces of work short

**Asked.** Drew sent the Lead one question on 14 December 2026: as a
feature grows beyond its first implementation, where does Tram keep
saving work, and where does the application team start maintaining
the same machinery it expected the framework to provide?
[The brief](trials/inheritance/brief.md) is saved unchanged. It
leaves the timing, the feature, the method and the verdict to the
Lead, and asks that the invitation, upgrade and backup work keep
moving.

**Decided.**

1. The question gets a trial of its own, `trials/inheritance`, with a
   plan written and reviewed before anything runs.
   [The Lead's first reading](trials/inheritance/README.md) says what
   the brief asks and where it meets work already here.
2. It runs beside the three steps in the handoff and not instead of
   them. The fixes to the invite link cannot be the trial, because
   their builder is given the Lead's decisions and the brief keeps a
   preferred solution out of a maintainer's hands.
3. The plan has to say what a rollback is on Tram. The code review
   of the invite link found no command that takes a migration back.

**What was cut short.** The week's allowance for agents of the first
kind ran out on 14 December 2026 while three pieces of work were
running. Each is saved where it stopped.

* On the branch `handoff/addresses`, pull request 9: two of the three
  agents of the second round returned and their returns are under
  `reviews/pr9`. The one that was to check the Lead's answers did
  not. The second round found new ways past the address check, and
  none of it is answered.
* On the branch `board/invite`: the agent building the fixes to the
  invite link was stopped before it returned. What it had changed is
  saved there as a patch that nobody has run or read.
* On this branch: three agents of the second kind read public Tram
  commit by commit from the pin to `9c17d6c287c3`, 61 commits that
  are not merges. [Their returns](findings/upstream-tram-9c17d6c.json)
  are saved. The three agents of the first kind who were to try to
  refute each claim were stopped.

**Not shown.** Nothing in the Tram read has been checked by a second
agent or run on Board. It is a list of places to look.

**Limits.** Agents of the first kind cannot be started before 20
December 2026. Agents of the second kind can. The Lead's own session
is of the first kind. If it stops, a Lead of either kind can carry on
from the three branches and this entry.

**Would reopen it.** Drew changing the order of the work. A plan
review that shows the question cannot be answered on Board's history
and needs a new app.

## 2026-12-14 · The read of Tram since the pin was checked by a second agent

**Decision.** The Lead started the check of the Tram read again with
agents of the second kind, each one fresh. [The file](findings/upstream-tram-9c17d6c.json)
now holds each reader's return and its refuter's verdicts side by
side, and [the script](findings/upstream-tram-9c17d6c-workflow.txt)
says what differed between the two runs.

**Found.** Of 32 claims that a reader had flagged as changing
something for Board or for a request in [the ledger](findings/upstream.md),
the refuters confirmed 25 and called 7 overstated. None was called
false. The seven, by Tram's commit: `a2bfedd` and `b8a3363` do not
answer request U2, `b23c6f5` was tied to the wrong subject, `e034652`
does allow the call the ledger's row asked for, `1b967cd` is not for
Linux alone, `b42714a` bears on no open question here, and `e7a0d08`
would not catch the rollback that row F4 records. The refuters named
no commit that a reader should have flagged and did not.

**Not shown.** Nothing was built or run. A reader and its refuter
were both agents of the second kind, so one kind's blind spot could
be in both. The refuters sampled the commits a reader did not flag.
They did not read all of them.

**Would reopen it.** A run on Board at the new pin that disagrees
with a confirmed line.

## 2026-12-14 · One pushed commit on plan/inheritance fails the check

**Correction.** The commit on `plan/inheritance` that saved the
second agents' check of the Tram read cites seven of Tram's commits
in the log entry above, and none of them was registered. The check
failed on it and the Lead pushed it all the same, because the command
piped the check's output into another program and the shell then
reported that program's success. The next commit registers the seven
under [External revisions](BASELINES.md#external-revisions) and the
check passes again.

**Decision.** The Lead runs the check as a command of its own before
a commit, never at the head of a pipe.

**Would reopen it.** Nothing. The failing commit stays in the
branch's history, as every commit does.

## 2026-12-14 · The plan for Drew's question: Board's history, then an order for one's pins

**Decision.** [The plan](trials/inheritance/README.md) answers Drew's
question from two places. Part 1 reads Board's history and labels
every hand-written piece as the product's rule, wiring Tram asks for,
or machinery any app of that shape would need, with what each piece
of machinery has cost since. Part 2 hands Board to two maintainers
with [a request](trials/inheritance/request.md) to let a person put
their pins in their own order, and judges each copy after the change,
through an upgrade and after a rollback. Four faulty builds each
climb a ladder of checks to see which one stops them.

**Why this change.** Pins are the one feature already changed twice,
and the second change left Board with a relay of its own. An order
has to give every saved pin a place, which no change to Board has
done to saved rows before. And Board's guide already promises that a
rollback works.

**Rejected.** The invite link as the trial. Its fixes were built from
the Lead's fourteen decisions, and Drew's brief keeps a preferred
solution from the maintainer. Its history is read in Part 1. Waiting
for the invite link and the pin's move before the handover: pins do
not touch either, and the copy records the commit and pin it starts
from. A comparison with Rails from the start: the brief asks for one
only where it could change the recommendation, so the plan fixes the
rule that starts it and the smallest part it would repeat.

**Limits.** Both maintainers will be agents of the one kind that can
be started before 20 December 2026. The labels are judgments, checked
by two readers' agreement. The plan is not reviewed yet.

**Would reopen it.** The blind review of the plan. Drew naming
another feature. Part 1 showing that Board's history already answers
the question well enough that a new change adds nothing.

## 2026-12-14 · The inheritance plan after its blind review

**Decision.** The plan for Drew's question is written a second time.
[Two reviewers' returns and the Lead's answer to each of 39 points](trials/inheritance/reviews/README.md)
are kept beside it.

**What the review found.** Three observations could have failed a
correct copy, and one could not be run on Board at all. The fault
meant to break a rollback cannot be built, because SQLite will not
add an empty column that must be filled to a table with rows and
Tram's migrations add nothing without a default. The condition that
was to start the comparison with Rails was sure to be met. The labels
for hand-written code gave no single answer on Board's own code. And
the recommendation had been written down before the run with no
reachable result that withdrew it.

**What changed.** A section says what is known from Tram's source
before anything runs: a migration only adds and only goes forward,
changing saved rows is left to the app in Tram's own words, and
nothing checks an older build against a newer database. Part 1 lists
mechanisms and no longer labels lines. Part 2 has three arms: Board
as it is, Board when pins were its only feature, and a small Rails
app built from the first request, with two maintainers each. A rule
fixed before the run says which result leads to which recommendation,
and the Lead's forecast is kept apart from it.

**Rejected.** Keeping the comparison behind a condition. The reading
already shows the two frameworks differ at this point, and the rule
gives a different recommendation for each way the difference can
turn out. Using the reference Rails app: it needs a newer Ruby than
this machine has and is far larger than the part compared.

**Limits.** The reading of Tram is one reviewer's. The trial is now
six maintainers, two builders, a judging program and its adapters,
which is more than the first version and more to go wrong.

**Would reopen it.** The check of the answers. A second reader who
finds the reading of Tram's migrations wrong. Drew saying the
comparison is more than the question needs.

## 2026-12-14 · The inheritance plan after the check of the answers

**Decision.** The plan is written a third time and goes to `main`
as a plan. Part 1 starts next.

**What the check found.** [A third agent](trials/inheritance/reviews/answers-check.txt)
read Tram's source again and corrected the plan on two points the
Lead had taken from one reader. Tram's migrate command runs
installers the app owns, and each can run any SQL, so saved rows can
be changed at an upgrade with Tram's own command. And Tram's
repository tests an older build of its sample blog on upgraded data,
so the check the Lead meant to recommend exists, for Tram's own app
only. It also showed that a new table with an enforced reference to
pins stops the old version's unpin, which the plan had said no Tram
design could do. And it listed about a dozen results for which the
rule for the recommendation gave no answer or two.

**What changed.** What is known now says all three. The fault that
breaks a rollback is a new one, F5, made the way the check showed.
The rule is rewritten so every observation belongs to one of three
places, scores are per copy at first attempts, and the comparison is
four cases of one number against another. The two recommendations it
can give about saved rows are now a step that runs once and is
recorded, or the rehearsal Tram already runs for itself, shipped.
[Every point is answered](trials/inheritance/reviews/README.md#the-check-of-these-answers).

**Rejected.** A fourth review of the whole plan before anything
runs. Three rounds have each found less about the method and more
about wording, Part 1 builds nothing and depends on no part of the
rule, and the rule is the one piece a small check can still test. So
one agent applies it to made-up results while Part 1 runs.

**Limits.** Nobody has read the third version afresh. The reading of
Tram is two agents' and no person's.

**Would reopen it.** The agent finding a result for which the rule
gives no answer or two. Drew saying the Rails arm is more than the
question needs.

## 2026-12-14 · Drew added a public demonstration to the vision, for later

**Decision.** [The vision](VISION.md#a-demonstration-people-can-visit)
gains a section on Board becoming a demonstration people can visit.
Nothing is built or deployed for it now, and no work in flight
changes.

**What Drew wrote**, on 14 December 2026, while three pull requests
and the inheritance trial were in flight:

> As Board matures, I'd love for it to become a publicly accessible, interactive demonstration of what building a substantial Rails application in Tram looks like. Someone familiar with Fizzy should eventually be able to recognize the application, experience it firsthand, inspect the implementation and explore reproducible comparisons of productivity, performance, operational complexity and cost.
>
> The demonstration should honestly represent the research, including where Tram falls short. Preserve the independence of your investigations and let meaningful application requirements drive development.
>
> This is a future publication opportunity. There is no requirement to achieve feature parity, operate a commercial service, deploy anything or prioritize presentation work today.

Drew asked that it be captured in the vision at the next convenient
moment, that existing work go on uninterrupted, and that the Lead
revisit it when it believes Board and the accumulated evidence
warrant a compelling public demonstration.

**What changed.** The vision's new section is those three paragraphs
in the vision's voice, with the last sentence saying who revisits it
and when. [The handoff](NEXT.md#later-a-public-demonstration) says
what the Lead takes it to change now, which is one rule for choosing
Board's features, and what the Lead will look for before coming back
to it.

**Rejected.** Starting any of it. Drew ruled that out. Adding it to
the numbered open questions: nothing about it is open until the Lead
judges the time has come, and a section of its own is easier to find.

**Limits.** The three signs for coming back are the Lead's and
untested. "Recognizable to someone who knows Fizzy" has to stay
within what the reference's licence allows, and nobody has read that
licence for this purpose yet.

**Would reopen it.** Drew correcting the reading. A trial that needs
Board deployed where people can reach it. The three signs being met.

## 2026-12-14 · The review of the vision change, and what it corrected

**Decision.** The vision's new section goes back to Drew's own words
in three places, the handoff's section is rewritten, and the entry
above is corrected here.

**What the review found.** [A blind reviewer](reviews/pr12/review.txt)
held the section against what Drew wrote and found no change of
substance and nothing that licenses work Drew did not ask for. It
found that the Lead had made Drew's words firmer than they were, and
two facts wrong.

* The entry above says Drew ruled out starting any of it. **That is
  wrong.** Drew wrote that there is no requirement to. Starting
  nothing now is the Lead's choice, and the handoff now says so.
* The vision had turned "I'd love for it to become" into an order,
  dropped "prioritize" from the sentence on presentation work, and
  dropped "when you believe" from the last one. Each is restored.
* The handoff called the inheritance trial the first comparison with
  another framework and said it was being run. Finding 001 compared
  Board with Fizzy on 13 December, and the trial's comparison is
  planned and has not run.
* The handoff described the titles feature as a delayed save. It is a
  pinned list that takes a card's new title when the update arrives
  late.
* The signs for coming back were a list of features, which the vision
  gives no standing. They are now three things a visitor or a record
  can show.
* What will need Drew was not what the working rules list. It is now.
* The entry above says three pull requests and the inheritance trial
  were in flight. Pull requests 9, 10 and 11 were open when Drew
  wrote, and 10 was the inheritance plan, so that counted it twice.
  It also leaves out that the handoff's list of work in flight was
  edited. This change adds this branch to that list, brings the
  paragraph on the inheritance plan up to date, and names the two
  open pull requests.

**Rejected.** Adding a sentence to the vision that squares "recognize
the application" with its line on a product clone. The vision is
Drew's, and the section already says no parity is required. The
handoff carries the Lead's reading of how the two fit.

**Limits.** Drew has not seen the wording of the section. One
reviewer read it, of the one kind that can be started this week.

**Would reopen it.** Drew correcting a word of it.

## 2026-12-14 · The inheritance plan is on main and Part 1 has started

**Decision.** Pull request 10 is merged, with the hosted checks read
as passing on its last commit. Part 1 of the trial runs on the branch
`trial/inheritance`.

**How the merge was made.** With the block of commands that pull
request 9 proposes for the working rules, typed here before that
pull request has merged. It was the block's first run against GitHub.
Every line passed, the push moved `main`, and GitHub marked the pull
request merged. The lines the Lead's tool adds to a commit message
went into the block's `message` after an empty line, as the words
under the block say.

**What Part 1 is.** [Four agents](trials/inheritance/part-1-workflow.txt).
Two list the mechanisms in Board without seeing each other or the
plan. A third matches the lists against the source. A fourth writes a
program that applies the plan's rule for the recommendation and runs
it on made-up results, which is the check the third version of the
plan still lacked.

**Rejected.** Waiting for pull requests 9 and 11 to merge first. Part
1 reads Board on `main` and on `board/invite` at a named commit and
changes nothing.

**Limits.** The readers were told what a mechanism is by a definition
and one example from another kind of app. How finely each splits
decides how often they agree, and the matcher uses the coarser split.

**Would reopen it.** Agreement under three in four. The fourth agent
finding a result the rule cannot settle.

## 2026-12-14 · The inheritance trial's two early apps are built and checked

**Done.** A builder moved Board at `5a639c1` to the Tram pin `main`
uses. A second built a small Rails app from the first request and the
plan's one more sentence. A fresh agent checked each in a clone of its
own. [The page](trials/inheritance/arms/README.md) has the returns and
how to rebuild both. Part 1's four returns came back the same day and
are saved in `trials/inheritance/part-1`. Their page is not written
yet.

**Found.** Moving Board across one day of Tram cost one line by hand,
which the build refused and Tram's README names. A `db/schema.json` in
the earlier form passes the generator's check and is rewritten by the
next migrate. Neither checker found a serious fault. Both early apps
give the first trial's lists.

**Decided.** The plan says the builder of arm B "changes nothing
else". The Lead added two files to that app all the same, the schema
file as this Tram writes it and one line of `.gitattributes`, so that
arm B starts where arm A's Board does on both. A maintainer who met
the difference would be paying for the Tram move, not for the change
under test. The Rails app is stored without the encrypted credentials
file a new Rails app is made with. Its key was never handed over, and
the tests and the scenario pass without it.

**Rejected.** Mending the three small faults the checker found in the
Rails app's guide. It is the guide as its builder wrote it, and the
Lead's hand in arm C stays at one file left out.

**Limits.** The counts of lines by hand and generated in the Rails
app are the builder's own. Arm C's scenario was played over HTTP and
not in a browser.

**Would reopen it.** A maintainer of arm B or C stopped by something
in the app as handed over that has nothing to do with the request.

## 2026-12-14 · Part 1 of the inheritance trial, and the plan's rule amended before any maintainer starts

**Found.** Two readers listed what Board's team maintains beyond the
product's own rules, and a third matched them: [53 mechanisms](trials/inheritance/machinery.md),
42 on `main` in about 2,200 lines. The readers named the same 49.
Tram at the pin offers two of the 42 whole, part of 17 and nothing
for 23. Two thirds of the lines came with the third request, the list
that stays current across two processes, and the three largest rows
are test machinery for it. Nothing was run. It is a reading.

**Found too.** An agent wrote the plan's rule for the recommendation
as a program and fed it 72 made-up results. 11 stopped at a sentence
the plan lacked, and three lines under "What would show the Lead
wrong" named results the rule reads differently. The forecast does
not give its own last line unless both of arm A's copies fail across
versions.

**Decided.** [Every point has an answer](trials/inheritance/reviews/README.md#the-test-of-the-rule),
and the plan is changed where it was silent. An observation a copy
cannot reach counts as failed. A test counts for the third question
only if it was there at the first attempt. Observation 7 is scored on
the quiet run alone. On a tie among Part 1's mechanisms the rule
names them all and the Lead chooses in its own paragraph.

**Rejected.** A tie-break by lines or by places among Part 1's
mechanisms. The list was in when the tie rule was written and five
mechanisms tie, so any tie-break would be the Lead choosing an answer
and calling it a rule. Rewriting the forecast to agree with the rule.

**Limits.** The amended rule is the Lead's text. One more agent is
asked to test it. No part of Part 2 has run, so no result was known
when the rule changed, except Part 1's list.

**Would reopen it.** The second test finding a result with two
answers or none.

## 2026-12-14 · The second test of the rule, and where its testing stops

**Found.** A second agent wrote the amended rule as a program that
tries every reading the text leaves open, and ran 125 made-up
results: the first test's 72 and 53 of its own. 96 gave one answer,
10 gave a list for the Lead to choose from, 3 cannot happen, and 16
turned on a sentence that was missing or on two that disagree. Three
of those gaps came from the Lead's own fixes to the first test. [The
return](trials/inheritance/part-1/rule-2.txt) is saved with [the
program and its cases](trials/inheritance/part-1/rule-2/).

**Corrects the entry above.** "The forecast does not give its own
last line unless both of arm A's copies fail across versions." Two of
the made-up results show that false. With one relay mistake the last
line needs the four Tram copies to fail at least two observations
across versions between them, and arm C's copies to fail more than
arm B's. The Lead also wrote on the mechanisms page that 25 of the 42
are written in more than one place. The page's own table has 24.

**Decided.** [Each point has an answer](trials/inheritance/reviews/README.md#the-second-test-of-the-rule).
Five would have changed the recommendation.

* A copy whose upgrade does not finish fails the observations of the
  upgrade and the rollback, and is not judged on the order. A failed
  upgrade then counts across versions and cannot make the rule say
  that the product's own logic was at fault.
* Observation 11 counts only for a copy whose guide says two versions
  may run side by side, whatever else the copy does.
* A test counts for the third question only if it was there at the
  first attempt and no correction changed it.
* When no faulty build can be made to fail an observation, what the
  copies did there stands, and the finding says the observation was
  never shown able to fail.
* The rule may end in a list and the Lead's choice, and now says so
  where it opens.

**Rejected.** A tie-break among the five mechanisms, for the same
reason as before. Judging the order of a copy whose upgrade failed on
a database made some other way: that needs a second seed for every
copy, for a result that is unlikely.

**Decided: one narrow check, then the maintainers start.** One more
agent takes the second tester's program and says, for each reading
that was open, whether the text now fixes one. There is no fourth
test. A gap met during the run is settled here, before the result it
would decide is known where that can be done, and marked as settled
after the fact where it cannot.

**Limits.** The second set of amendments is the Lead's text until
that check is back. The tester said that counting the invite branch's
rows gives the same five mechanisms, and the Lead has not repeated
that count.

**Would reopen it.** The narrow check finding a reading still open
that changes the recommendation.

## 2026-12-14 · The narrow check of the rule is back, and its testing is closed

**Found.** A third agent set each reading the second test left open
to what the plan now says and ran the 125 results again. Seven of the
nine readings are closed. No result has two answers. It marked
nothing as serious. [Its return](trials/inheritance/part-1/rule-3.txt)
is saved with its program.

**Decided.** [Each point is answered](trials/inheritance/reviews/README.md#the-narrow-check-of-the-second-set-of-amendments).
A copy whose rollback does not finish fails observations 12 and 13.
If no change to the judging program makes the control fail, nothing
is judged and the rule is not applied. Which copy the faults are made
from is counted at the first attempt.

**Decided: the maintainers start when pull request 11 has merged.**
There is no fourth test, as the entry above said.

**Limits.** Nobody but the Lead has read the eleven sentences changed
after this check. By the Lead's mistake the agent was started from
the Lead's own checkout of this branch and not from an empty folder.
It was not a blind reviewer, and its return lists what it read.

**Would reopen it.** A gap met during the run. It is settled here,
before the result it would decide is known where that can be done.

## 2026-12-14 · Commit addresses: only ones that reach no inbox, set in the checkout and checked

**Asked.** Drew asked that commits here carry a no-reply address and
that this not rest on a setting outside the repository. The message
is not quoted, because it speaks of Drew's own accounts.

**Found.** The Lead read every commit on every branch it holds, 139
of them, which is also all of `main`. Each author and committer
address is one of three kinds: the no-reply address GitHub gives an
account, GitHub's own on the seven merges it made, and the no-reply
address the Lead's tool commits with. The 95 addresses in trailers
are of those kinds too. A search of the tracked files for anything
shaped like an address found invented ones, module versions and
those kinds, and nothing else. So nothing had leaked. But nothing
held it either. The Lead's checkout had no address of its own and
took one from the machine's global setting, which happened to be a
no-reply one. The seven merges were made on GitHub's side and carry
whatever address the account gave then.

**Decided.**

1. A checkout sets its own address before the first commit. The
   Lead's now does, and refuses to guess one.
   [The rule](AGENTS.md#keep-it-recoverable) says how.
2. `bin/check-handoff` fails on a commit whose author, committer or
   trailer carries any other kind of address, and on a checkout set
   to commit with one. It names the commit or the setting and never
   prints the address. Seventeen new tests break it one way at a time.
   The Lead then broke the check six ways by hand. Five failed tests.
   The sixth, accepting an address that only begins like a no-reply
   one, failed none, so the test for look-alikes was changed to go
   through real commits, and then it failed one.
3. A merge commit is made in a checkout and pushed.
   [Step 6](AGENTS.md#how-a-change-reaches-main) has the commands.
   Pull request 7 was merged that way at `c53c960`. Before the push
   the Lead compared its tree with the tree of the merge GitHub had
   made for the hosted checks, and they were the same. GitHub showed
   the pull request as merged and the commit as verified, and removed
   the branch.

**Not shown.** What GitHub's settings do on its side is from the
Lead's memory of GitHub's documentation, which this session could
not open. Seen here: the seven merges and the merge GitHub made for
pull request 7's checks carry the account's no-reply address. Not
seen: a merge button writing any other address. The hosted check on
a pull request reads that GitHub-made merge as well, since it is the
commit checked out, so a change on GitHub's side should fail there
before anything reaches `main`. That has been seen passing and never
failing.

**Limits.** The check reads a commit only once it exists. A commit
made elsewhere with another address is caught at its pull request,
and by then its branch is public. It reads the author, the committer
and the trailers. It does not read the text of a message, a name or
a tag, and there are no tags. A checkout with no address set at all
passes, as the hosted checks' own does, and Git may then make one up
from the machine's name. The setting lives in a checkout and no
clone carries it, so the Lead cannot set it for anyone else.

**Would reopen it.** A tool that commits with a no-reply address the
check does not list. Add it at the top of the program, with an entry
here. A commit with another address found on a public branch. That
is Drew's to decide, since removing it means rewriting history. Drew
wanting merges made on GitHub's side again.

## 2026-12-14 · The review of pull request 9, and the check written again

**Asked.** Two agents reviewed the entry above as pull request 9, at
`4aa40ad`. A blind reviewer checked its sentences, ran its commands
against a stand-in for GitHub and broke the check to see what the
tests catch. A second agent tried to get an address past the check.
[The page on the review](reviews/pr9/README.md) has both returns and
an answer to every point.

**Found.** The first version did not hold. An address got past it in
ten ways. The worst needed nothing but an ordinary commit: two
control bytes in a message hid a wrong author. A letter that only
looks like one of ours passed. So did a name that is an address, a
line Git does not call a trailer and a shallow clone. The check
passed a checkout that leaned on the machine's setting, which is the
state Drew's request came from. Its advice was wrong for four of the
six places Git takes an address from. The seven merge commands could
leave two merges on `main` and had no stop before the push. Fifteen
of the reviewer's 38 one-line breaks failed no test.

**Decided.**

1. The check reads each commit under `HEAD` as Git stored it and
   follows the parents itself. It asks `git log` nothing. It reads
   the author line, the committer line, any other header and the
   whole message.
2. An address is one of three kinds: no-reply, invented under a name
   nobody can register, or other. Author and committer lines may hold
   a no-reply one only. A message may also hold an invented one, so
   that it can give an example.
3. A checkout must pin its own address. One that takes it from the
   machine fails. [The arrival commands](AGENTS.md#arriving-with-no-memory)
   now pin it, and the pin is the tool's own address for an agent.
4. For who a checkout would commit as, the check asks Git and reads
   the answer. It no longer works the order of settings out itself.
5. The merge is [one block](AGENTS.md#how-a-change-reaches-main) that
   is made on no branch and stops at the first line that fails. It
   needs `main` to be inside the branch, asks GitHub whether every
   hosted check on the branch's last commit succeeded, and confirms
   that the merge has that commit's files.
6. A pushed commit that fails can be accepted in
   [one file](bin/addresses-accepted.txt). The Lead may accept what
   is no person's address. An address that is someone's is Drew's.
7. A branch that nothing else can name on `main` is named in its own
   first commit and gets its pull request with the first push. This
   branch had broken the rule as it stood, and the rule could not
   have been kept.

**Corrections to the entry above.** It stays as written. These
sentences of it are no longer true or never were.

* "Seventeen new tests break it one way at a time." Thirteen broke
  something. Four asserted a pass.
* "It reads the author, the committer and the trailers. It does not
  read the text of a message, a name or a tag." It now reads names
  and the whole message. It still reads no tag.
* "A checkout with no address set at all passes." It fails now.
* "Step 6 has the commands." Those seven commands are gone. Pull
  request 7 was merged with them, by hand, before the review showed
  what they could do. The comparison with GitHub's own merge that the
  entry describes is no longer part of a merge.
* "The Lead's now does, and refuses to guess one." The entry did not
  say how. It is `git config user.useConfigOnly true`, which the rule
  now names.

**Rejected.**

* Keeping `git log` with a safer separator. Replaced commits, grafts,
  a mailmap and output settings still change what it prints.
* Passing a checkout with no pin when the machine's address is a
  no-reply one. That is leaning on the machine.
* Failing on an invented address in a message. The tests and the
  examples in these pages need them.
* Comparing the merge with the one GitHub makes for the checks. It
  holds only while neither side moves, and the reviewer showed two
  cases where it misled.
* Asking GitHub to require the checks before `main` moves. That is a
  setting of the repository and Drew's to change.

**Checked by.** The Lead, with three scripts kept with the review: a
replay of 49 of the reviewers' cases, 46 one-line breaks of which the
tests catch all, and the merge block in ten situations against a
stand-in. These are self-checks. The first run of the breaks let 8 of
45 through, and the stand-in caught the Lead's own second draft of
the block pushing with a check still running, because it was joined
to the next command with `&&`.

**Not shown.** The block has not yet merged a real pull request.
Neither agent nor the Lead could open GitHub's documentation, so what
the merge button writes when an account's privacy setting is off is
still from memory. Whether the two exact no-reply addresses reach no
inbox is taken from what their owners call them.

**Limits.** A hook can add an address that the check sees only once
the commit exists. A branch with no pull request, a tag and a note
are not read, and there are no tags or notes. A handle on another
server is written like an address and fails. Any name at GitHub's
no-reply site passes, whoever it belongs to. Everything ran on Linux.

**Would reopen it.** A hosted check that fails on the merge GitHub
made, which means the account's setting changed and is Drew's to look
at. A commit with someone's address on a public branch, which is
Drew's to decide. A way past the check that the replay does not
hold. Add the case to the tests first. A rule on `main` that requires
the hosted checks would let the block ask GitHub less.

## 2026-12-14 · The hosted check failed on the rewritten check, and the Lead had not read it

**Found.** The entry above was written with the hosted check red. It
had failed on `3a917e1`, the rewrite, and failed again on `d39f357`,
the answers. The Lead pushed both without reading it and wrote in the
pull request that the tests pass. They passed on the Lead's machine.
One test takes the checkout's address away and expects one problem.
GitHub's runner has a full machine name, so Git there makes an
address up from it, and the check reported that as a second problem.
The Lead's machine has a one-word name and Git refuses to commit
there instead. All three self-checks in the entry above ran on that
one machine.

**Decided.**

1. Read the hosted checks on a commit before writing anywhere that
   its tests pass. The merge block already refuses to merge without
   them. The fault was in what the Lead wrote, not in what could have
   reached `main`.
2. The check gives one answer on every machine. What a pin would cure
   is part of the one message about the missing pin, with where Git
   would take the address from as things stand. A test stands in for
   a machine that makes an address up.
3. A name that holds an address is a problem of its own, with advice
   about the name. The first rewrite reported it with advice to
   change the address setting, which would not have cured it.
4. A checkout is pinned when its own settings hold an address,
   whatever the environment sets on top. What Git would write is
   judged apart, and a setting given in the environment is named as
   that.

**Corrections to the entry above.** "46 one-line breaks of which the
tests catch all" was true of `3b1f4ad`. At `9b17197` the script has
53 and the tests, now 71, catch all 53.

**Checked by.** The Lead: the 71 tests on its machine, the same under
a full machine name set for the run, the replay and the stand-in
again with the same verdicts as before. The hosted check on the
commit that holds this entry is the check that counts, and the pull
request says what it showed.

**Would reopen it.** A test of the check that passes on one machine
and fails on another. Find what the machine supplies and stand in
for it in the test.

## 2026-12-14 · The second round on pull request 9 is built

**Decision.** The address check and the merge block now hold what
[the Lead decided on the second round](reviews/pr9/round-2.md). One
more agent reads both rounds' answers against the build, and then
the pull request merges with the new block, which is that block's
first real use.

**What was built.** Eight of the ten ways past the check are shut and
two are written down as limits. The check reads a commit in the
encoding it names as well as in UTF-8, ends a line of its register at
the newline alone, takes a remote for a remote only when a path
follows the colon, prints no address it would refuse, and gives
advice that ends in a pass when followed. The merge block names its
refs in full, stops when the branch holds nothing new, pushes no tag,
shows the name of a check that did not succeed, and after its push
only prints a line and goes back to where it started.

**How.** Two builders, started twice. The machine restarted during
the first start, and the second pair was told to check the first
pair's committed work as a stranger's draft. The Lead applied both
patches unchanged and ran the tests, the breaks script, the replay
and the stand-in itself. [The page](reviews/pr9/round-2.md#what-has-been-built)
has each result.

**Rejected.** Holding the builders to the page where they departed
from it. Each of the four departures closes something the page's
wording left open, and each is listed there with why it stands.

**Limits.** The tests are the builders' and the runs are the Lead's.
The cut of a domain at a change of script is a new limit. Nothing
here has met GitHub yet.

**Would reopen it.** The last agent finding a decision that is not
built or an answer that claims more than the build does. The block
misbehaving on its first real merge.

## 2026-12-14 · The last check of pull request 9 found more, and where the Lead stops

**Found.** Two agents of the second kind read what the second round
built. Every decision of that round is built and its tests pass. One
agent still got an address past the check by accident in three ways:
inside a link, before a colon and any word with a slash, and before a
digit. All three were there before the second round. The other showed
the merge block letting a merge through when a failed check lies
beyond the hundred it reads, and losing an edit to a file marked
"assume unchanged". [Both returns](reviews/pr9/last-check.txt) are
saved, [the second here](reviews/pr9/last-block.txt).

**Corrects.** This log's entry on the second round says the check
"takes a remote for a remote only when a path follows the colon",
"prints no address it would refuse" and that eight ways past it "are
shut". A face typed with a colon and a slash counted as a path, a
traceback and a name ending in a digit printed the address, and
"shut" was true only of the cases the round had been shown. An
earlier entry says the check "gives one answer on every machine". It
gave two under one language setting. The first merge the block made,
of pull request 10, went as written.

**Decided.** [One decision for each point](reviews/pr9/round-3.md),
written before anything is built. The three accidents and the two
faults of the block get a fix and a test. A remote now passes only as
hosted Git writes it. The words in the working rules are cut back to
what readers have seen the check do.

**Where it stops.** Each round of readers has found a hole in a
program that looks for addresses in sentences, and a fourth would
too. After this build the pull request merges. What stays open is
written in the program's opening lines and in the working rules, and
a later hole is a new pull request.

**Rejected.** Another full round of readers before the merge. Taking
the branch's name from the host and typing only the number: it would
shut the quote in a name for good, and it would change a block that
has now made one real merge more than the fault is worth.

**Would reopen it.** A commit reaching `main` whose author or
committer address is not a no-reply one. That is the part Drew asked
for. The first review got past the first version of it, and no reader
has shown a way since the check was written again.

## 2026-12-14 · Board takes copy B's invite link, and what two reviews changed in it

**Done on `board/invite`, which is pull request 11.** Board has the
invite link that copy B of [the invitation trial](trials/invite/README.md)
built, as the entry "The invitation trial is judged, and what Board
does next" said it would. Two reviews stood between the patch and the
merge, and the Lead wrote each set of decisions before anything was
built from it.

* **The code review.** Two agents read copy B's link inside Board.
  [The Lead's fourteen decisions](trials/invite/reviews/code/README.md)
  were built by a third from that page.
* **The review of the pull request.** Three agents, two of them blind
  to the builders' accounts, read and ran the result. None found a
  way to gain access, lose data or pass a link's limit. [The Lead's
  nine decisions](trials/invite/reviews/pr11/README.md) answer what
  they did find. One agent built eight of them, and a second checked
  the build in a clone of its own and found no serious fault and six
  small points. A third built the answers to four of those.

**Decided: Replace starts from the places still open.** This changes
decision 1 of the code review, which said the link's current number.
A manager whose link leaked after two of three people joined, and who
pressed Replace as offered, let three more people in.

**Decided: the two migrations stay two.** The first came with the
link as the trial left it and the second with the fixes. The fixes
were built as an upgrade on purpose. It gave Board one upgrade with
saved rows to carry, and what that cost is evidence for [the
inheritance trial](trials/inheritance/README.md).

**Decided: no further agent checks the last small build.** It is two
tests and four sentences of the guide. The builder and the Lead each
took the guarded piece out and saw each test fail. The Lead read the
four sentences against the code. A further round would cost more than
a wrong sentence in a guide costs, and a wrong one found later is
corrected as others have been.

**Left open.** Nobody can start Board's built program on a fresh
database and reach a board without SQL written by hand, because Board
has no page that makes a board and the demo data belongs to
development accounts. No user has asked for that page. [The
demonstration the vision describes](VISION.md) would need it.

**Would reopen it.** A way to gain access, lose data or pass a link's
limit. A sentence of the guide shown false by a run.

## 2026-12-14 · The invite link is on main, and the inheritance trial's copies are handed over

**Done.** Pull request 11 merged at `a6de265` after its five hosted
checks on the last commit were read as passed. The block in the
working rules made the merge and no line of it stopped. Board on
`main` has the invite link. This branch took `main` in.

**Done.** The six maintainers' folders of [the inheritance trial](trials/inheritance/README.md)
are made: two from Board at `a6de265`, two from Board as it was when
pins were its only feature, two from the small Rails app. Before they
were made the Lead compared each early app on disk with what the
repository stores and found no difference. [The set-up](trials/inheritance/setup.txt)
has the commands, what they printed and the sums of each brief and
request.

**Decided: the brief is a file in the maintainer's folder.** A
maintainer is started with four sentences that name the file. The
earlier trials typed the brief's text into a script. A file arrives
byte for byte and its sum is on record.

**Decided: the Lead starts each maintainer itself, not through a
saved script.** The plan sends a copy that fails an observation back
once to the same maintainer. An agent started by a script cannot be
written to after it returns. One the Lead starts itself can, for as
long as the Lead's session lasts.

**Rejected.** Starting all six at once: the machine has four cores
and an arm A maintainer may run Board's timed tests. Two run at a
time, and the two of an arm start together so that neither has a
quieter machine than the other.

**Limits.** If the Lead's session ends before the corrections, the
same maintainer cannot be reached. A correction then goes to a fresh
agent with the copy and the report, and the record says which copies
that happened to. Arms run one after another, so arm C's maintainers
work later in the day than arm A's, on the same machine.

**Would reopen it.** A maintainer's list of files read that names
this repository, another copy or the kit's folder.

## 2026-12-14 · Arms A and B have returned, and every agent of the session shares one scratch folder

**Done.** The two maintainers of Board as it is on `main` each
returned in about eleven minutes, and the two of Board as it was
when pins were its only feature in about six. All four copies are
clean, nothing was left running, and each is saved as a patch with
its commits, [its report](trials/inheritance/reports/a1-first.txt)
and the log of its commands. For each, the app handed over with the
saved patch applied gives the copy's final tree. Nothing is judged.

**Found.** The tool gives every agent this session starts the same
scratch folder as the Lead and tells each it is its own. One of arm
B's maintainers built its servers there and left them with a trial
script, a database and its backup. A backup of one source file was
there too. One of arm A's maintainers saw, in the machine's list of
processes, a command of the Lead's that named this repository and
files in that folder, and said so in its report. While arm B worked,
the folder also held arm A's two reports, where the Lead had put
them.

**What guards the trial.** Each maintainer's own list of what it
read, and nothing else. None of the four lists names a file of
another copy, of the Lead or of this repository. The brief forbids
reading under `/tmp`. It does not forbid writing there, and the tool
invites it.

**Done before arm C started.** The Lead moved arm B's files and its
own notes out of the folder. Arm C's maintainers started with
nothing of this trial in it. [The script arm B left](trials/inheritance/attempts/b2-first-left-outside/trial.sh)
is kept, since it is part of how that maintainer checked its work.

**Limits.** Arm B's two maintainers worked at the same time with
that folder in common, and the two of arm C do now. Within an arm
either could see what the other put there. The four first attempts
resemble each other in places, as copies by agents of one kind do,
and a likeness between the two copies of one arm cannot be told
apart from a shared folder by the diff alone.

**Would reopen it.** Two copies of one arm sharing a file's text, a
helper or a mistake that the request, the app and the framework do
not explain.

## 2026-12-14 · All six maintainers have returned, and one listed the folder of the logging programs

**Done.** Arm C's two maintainers returned in about five and six
minutes. All six first attempts are saved under [the trial's folder](trials/inheritance/README.md)
as the entry above describes, and each patch gives its copy's final
tree when applied to the app handed over. For arm C the copy also
holds log files, test databases and a cache that Git ignores, and
those are not saved.

| Copy | Seconds | Tool calls | Files changed | Lines added | Lines removed |
| --- | --- | --- | --- | --- | --- |
| a1 | 634 | 58 | 22 | 723 | 24 |
| a2 | 672 | 67 | 18 | 773 | 20 |
| b1 | 355 | 51 | 19 | 597 | 16 |
| b2 | 353 | 43 | 18 | 521 | 18 |
| c1 | 319 | 25 | 12 | 370 | 19 |
| c2 | 367 | 39 | 11 | 381 | 23 |

Seconds and tool calls are the tool's own count for each agent. The
lines are Git's count of the whole diff, generated files included.
These are records. Nothing here is judged, and the plan's two
readers count what was written by hand.

**Found.** One of arm C's maintainers lists, among what it opened, a
listing of the folder that holds its two logging programs. The entry
above named "the kit's folder" among the things that would reopen the
set-up.

**Decided: that copy stands.** The brief's own shell setup names
that folder and the brief says the commands are logged. The folder
holds two small programs and nothing about the judging or another
copy. The copy's brief and its log lie one folder up, and the
maintainer lists neither. The earlier entry's condition was wider
than the harm it guards against. What would reopen the set-up is a
read of another copy, of this repository, or of another copy's brief
or log.

**Found.** In each arm one maintainer saw the other's process in the
machine's list and left it alone: a compile, a poll of this
repository by the Lead, a server on the other's port.

**Rejected.** Starting the maintainers again in separate machines.
Nothing in the six lists shows one copy reading another, and the
trial compares arms, where the copies of two arms never ran at the
same time.

## 2026-12-14 · The third round on pull request 9 is built and checked, and nothing more is built before the merge

**Built.** Two agents of the second kind built [the Lead's decisions on the last check](reviews/pr9/round-3.md),
one the address check and one the merge block, each in a clone of its
own. The Lead applied both patches unchanged. A fresh agent then
checked each build in another clone, with the builder's account as a
claim to test.

**The address check now.** Inside a link only the sign-in part
passes. A remote passes as hosted Git writes it, or when its path
ends in `.git`. A version is what begins with a plain digit. A page
that cannot be read gets a line and no traceback, and an error nobody
foresaw gets one line without its own words and status 2. Git's
output and file names are read as UTF-8 under any language setting.
The tests went from 92 to 123.

**The merge block now.** It asks the host whether the pull request
with that number is open, aimed at `main` and from the branch typed.
It stops when the host reports more check runs than it read, and when
a file is marked "assume unchanged". It goes back to where it started
before it pushes, so only the closing message follows the push.

**What the two checkers found.** Every decision built, and nothing
they rated above low. The block's checker ran it in 37 situations and
in none was work lost, an unchecked commit pushed, or `main` moved on
a failing exit. The check's checker found no way past the check that
this build opened. Seven points on the block and ten on the check are
[each answered](reviews/pr9/round-3.md#what-has-been-built).

**Corrects.** The working rules and the program's opening lines said
since this build that the check "prints no address it recognises".
Git's own error about a folder whose name holds an address goes to
the screen unread, as it did before the round. Both places now say
that the program's own lines print none and that Git's go out as Git
wrote them. Two sentences under the merge block said more than the
block does about where a stop leaves the checkout, and are corrected.
This log's entry on the last check said the three accidents "get a
fix and a test". They did. The same rule still lets through an
address that a dot and a digit follow directly, and both places now
name that shape.

**What the Lead ran.** The tests in three settings, the handoff
check, the stand-in for the host, the replay of every case of all
three rounds, and 114 one-piece breaks of the check, all caught. The
Lead also asked GitHub the block's two new questions and got the
answers the block expects.

**Decided: nothing further is built before the merge.** The Lead
changed words only after the checks. No line of the program that
runs and no line of the block changed.

**Left open, and written where the next reader will look.** Two
lines of the language-setting fix have no test. A folder that cannot
be read stops the check rather than getting a line. A root given as
a relative path gives false alarms. A named pipe as a link's target
hangs the check. The block compares a pull request by its branch's
name only.

**Rejected.** Reading Git's own error output through the mask before
the merge: it is a change to the program after its last check, for a
case that needs a folder named after a person. A fourth round of
readers, for the reason the entry above gives.

**Would reopen it.** A commit on `main` whose author or committer
address is not a no-reply one. A merge the block lets through with a
failed check, or a stop of the block that loses work.

## 2026-12-14 · A correction on what each maintainer saw of the others

The entry on the six maintainers' return says that in each arm one
maintainer saw the other's process. That is true of two arms and not
of the third. [The reports](trials/inheritance/reports) say this:

| Arm | Who reports it | What it saw and left alone |
| --- | --- | --- |
| A | a1 | A compile under the other copy's folder, and a command of the Lead's posting comments to this repository |
| B | b2 | A command of the Lead's polling this repository. Nothing of the other maintainer's. |
| C | c2 | A server on a port in the other copy's range |

So in arm B no maintainer reports seeing the other at work, and in
arms A and B a maintainer saw the Lead's own commands. The decision
of that entry stands for the reason it gives: no report lists a read
of another copy, of this repository, or of another copy's brief or
log.

## 2026-12-14 · The judging program's author gets trees and a brief, in two stages

**Done before it starts.** [A script](trials/inheritance/kit/make-judge-folder.sh)
made the author's folder on the Lead's machine, at
`/home/user/inherit-judge`: this branch without its log, its handoff
page, the reports, the logs of commands, the saved attempts and Part
1; the three apps as handed over; the six finished copies as plain
trees with no Git history, so no commit message of a maintainer's is
there; and arm C's gems. [The brief](trials/inheritance/judge-brief.txt)
is a file in that folder, byte for byte the one saved here.

**Decided: two stages, one author.** Stage 1 is the saved state, the
program for observations 1, 2, 3, 4, 8, 12 and 13, an adapter for each
copy and the control. Stage 2 is the browser observations, the quiet
run, observation 10 and what the plan records without judging. The
same agent gets both, the second as a message, so one author writes
the whole program as the plan says. The Lead starts it itself and not
through a saved script, for the reason the set-up gives for the
maintainers.

**Decided: the program keeps what each server process writes.** By
observation and by process, recorded and never judged. Drew's second
question, on what the next operator can find out, uses it after the
first attempts are judged. Pull request 13 holds that question's page
and is not merged as this is written. No observation, pass or fault
of this trial changes.

**Decided: the Lead runs the judging of record.** The author shows
its program runs and reports what it printed. The control and the
judged runs are then run by the Lead on a quiet machine, one copy at
a time, and those are the results the rule reads.

**Limit.** The author works on the machine that holds the
maintainers' folders and this checkout. The brief forbids it both and
asks for every file it reads outside its folder. Nothing stops it but
the brief.

**Would reopen it.** A file in the author's list that is a report, a
log of commands, a maintainer's folder or this repository. Then the
program is written again by a fresh author in a place that does not
hold them.

## 2026-12-14 · Each finished copy goes to a code reviewer now, as one commit

**Decided: the reviews run while the judging program is written.**
The plan asks for a fresh agent to review each finished copy as a
pull request, and counts its tool calls, its points and how many of
those an observation bears out. The reviews need no judging program,
so they start now. Which points an observation bears out is counted
after the judging.

**Decided: one commit, and no message of the maintainer's.**
[A script](trials/inheritance/kit/make-review-folder.sh) makes each
reviewer a repository with two commits, the app as handed over and
the whole change. [The brief](trials/inheritance/review-brief.txt) is
filled in by it. A maintainer's own commits are left out so that a
faulty build can later go to a reviewer in exactly the same form, as
rung 5 of the ladder needs. [The set-up](trials/inheritance/setup.txt)
has the sums.

**Decided: a reviewer may build, test and run the app.** The plan
says "as a pull request" and "in one sitting" and no more. A
colleague reviewing a pull request can check it out, so these can.
The same holds for the reviews of the faulty builds.

**Decided: the Lead starts each reviewer itself.** The tool then
gives a count of tool calls for each, the same count the maintainers
have. A saved script gives none.

**Limit.** Six reviewers, the author of the judging program and the
reviewers of pull request 13 share one machine with four cores. No
timing of record is taken while they work.

**Would reopen it.** A reviewer whose list of files shows a read of
a report, another copy or this repository.

## 2026-12-14 · The six code reviews are back, and one of their points is the Lead's doing

Each finished copy went to a fresh AI coding agent of the second
kind as a pull request of one commit. Each report is saved as
returned under [reports](trials/inheritance/reports/). Nothing in
them is judged yet. Which points an observation bears out is counted
after the judging, as the plan says.

| Copy | Seconds | Tool calls | Points, by the reviewer's own words | Verdict |
| --- | --- | --- | --- | --- |
| a1 | 330 | 32 | 1 should be fixed, 4 minor | Approve once point 1 is fixed |
| a2 | 248 | 27 | 2 should be fixed, 2 minor | Would not approve |
| b1 | 185 | 26 | 1 should be fixed, 4 minor | Approve once point 1 is fixed |
| b2 | 238 | 33 | 1 should be fixed, 3 minor | Approve once point 1 is fixed |
| c1 | 216 | 19 | 1 blocks, 1 should be fixed, 2 minor | Would not approve |
| c2 | 216 | 22 | 1 blocks, 1 should be fixed, 2 minor | Would not approve |

Seconds and tool calls are the tool's own count for each agent. The
six ran two or three at a time beside the judging program's author
and the readers of pull request 13, so the seconds compare nothing.

**Correction to the set-up: c2's first point is made by the review
folder, not by the copy.** c2's guide tells the person on duty to
get last week's code by the commit the app was handed over as, and
names it. That commit is in the maintainer's own repository. The
script that makes a reviewer's repository builds two new commits, so
the name the guide gives is not in it, and the reviewer found the
command fails. In the judging the guide is followed in the
maintainer's repository, where the commit exists. The point is not
counted for or against the copy, and the reviewer's count for c2 is
three points. No other copy's guide names a commit: the Lead searched
the added lines of each guide. The same reviewer's third point, a
`git pull` that fails after the step back, was also seen in a
repository with no remote and is checked again in the judging before
it is counted.

**What each reviewer read outside its folder**, by its own list. All
six read the pinned module or the installed gems. Two, a2 and b2,
opened a saved copy of their own earlier output, which the tool
keeps for them. a2 made a working tree in the scratch folder the session
shares and listed that folder's file names. It says it read none of
them. b1 wrote a script there and deleted it. The folder held no
maintainer's report at the time: the Lead keeps the trial's notes
elsewhere. None lists a read of a report, another copy or this
repository.

**Also changed.** [The script that makes the author's folder](trials/inheritance/kit/make-judge-folder.sh)
now leaves out the folders `questions` and `reviews`. The folder the
author works in was made before either held anything about this
trial, so nothing reached it. A reader of pull request 13 pointed out
that a later remake would have.

**Would reopen it.** A judged run in which c2's guide fails at that
command in the maintainer's own repository. Then the point is the
copy's after all.

## 2026-12-14 · Pull request 9 is merged by the new block, on its first use

**What happened.** The hosted checks on the branch's last commit were
read and all five had passed. The Lead then ran the block in [the
working rules](AGENTS.md#how-a-change-reaches-main) from a clean
`main`. GitHub answered that the pull request was open, into `main`,
from `handoff/addresses`. The block read five check runs of five. The
merge commit's tree equalled the branch's. The handoff check passed
on the merge and read 199 commits. The block went back to `main`
before it pushed, and the push moved `main` from `a6de265` to
`877f53e`. GitHub then showed the pull request closed and merged.
The merge commit carries the no-reply address as author and
committer.

**Nothing stopped and nothing was done by hand.** The block's own
last line says not to run it again for that number, and the Lead did
not. The block's output was not saved. This account is the Lead's,
and [a comment on the pull request](https://github.com/tramhq/test-track/pull/9)
written at the time says the same.

**Would reopen it.** The conditions the entry above gives.

## 2026-12-14 · Drew's second question gets a page and two cases, and no trial of its own

**What Drew asked.** On 14 December 2026, late, Drew sent a second
brief. When two people using Board have different experiences of the
same change, can the next maintainer explain why with what an
ordinary adopter has? It also asks what becomes of Board's statement
counters on the new pin, and whether the measuring tool changes what
it measures. It keeps the three pieces of work in their order and
their criteria as written. [The brief](questions/operator-brief.md)
is saved unchanged.

**Decided: a page, not a trial.** [The page](questions/operator.md)
holds the Lead's reading, two cases, what the pin move settles and a
table that grows as observations arrive. It is in a new folder,
`questions/`, because `trials/` is one folder per trial and this is
not one. Nothing is answered yet.

**Decided: sort what explains a difference by who wrote it and
when.** The framework and the platform, the app team's own, and what
is written to find out. A command typed into a tool that was
already there counts as that tool. Each thing is also marked as
written by a program or as seen only at the moment. The brief's
"ordinary adopter" has the first kind.

**Decided: the two cases are chosen now.** One process on the old
version beside one on the new, from the inheritance trial, and a save
that waits behind a backup, from the backup trial. The first version
of the page had a rule that picked "the first observation at which
two people differ". A reviewer showed that almost no observation of
that trial has two people doing the same thing, so the rule could
pick nothing or leave the choice to the Lead afterwards.

**Decided: the cause is written first, then a fresh agent explains
and another checks.** The Lead writes the cause from the run's record
and puts its SHA-256 in this log before anyone is asked. The text is
pushed once the reader has returned, because this repository is
public and a reader could open it. A fresh agent gets the two
people's words and what an operator would have, and is asked for the
cause and what shows it. A second agent checks each thing cited. Six
outcomes are defined, each with what it moves, and the rule for a
trial reads however many cases there are.

**Decided: the pin move's comparisons have their rules now.** Seven
calls swapped in Board's tests, three runs each way. Four named
changes to the settings Board's counter copies. And the join with
one place left, at the pin the Lead's statement log was used at, on
copy B of the invite link and on its saved control: built against
Tram as pinned, with the log off and with it on, three runs of each,
read from the client's side.

**Decided: the backup plan records three more things.** What each
process writes, and once a second the process list and a listing of
the database's folder. [The plan](trials/backup/README.md#recorded-for-another-question-and-never-judged)
says which runs carry them, with no expectation beside them. It adds
twelve short runs on Tram's default journal, six with the recordings
and six without. No observation, pass or failure of that plan
changes. The plan had not been given to a builder.

**The review.** Two agents of the second kind read the first version
without seeing each other, one against the brief and one for every
statement of fact, and a third tried to refute each of their points.
Three points were marked high and all three stood: the rule for
picking a case, a comparison that could not be run as written, and a
rule for recommending a trial that left most results undecided. One
statement was false, that the second arm is a Rails app. It is the
third.

**The second look.** Two more agents of the second kind then read
the rewritten page. One checked every answer against the branch and
one read the page fresh. They raised thirty-one points between them,
four marked high: a comparison that still could not be run, a cause
pushed to a public repository before its reader starts, a test for
"no case" that compared two different people's lists, and a check on
the backup's recordings that would fire by chance half the time.
A third pair then held those answers against the branch and attacked
only the changed lines: nineteen corrections, none marked high.
[Every point of the three rounds and its answer](reviews/pr13/README.md).

**Read, not run.** Public Tram at `8c87a98e4cc1`, 143 commits past
the pin, counts SQL calls in a test. Its comments name one way a
counted session differs from a plain one and several limits of the
count. Neither Tram nor Board has a line that is written for every
request, or one that names a person, a process or a time taken. The
Lead's statement log changes a line of Tram that public `main` no
longer has. [The commands and their output](questions/operator-read.txt)
are saved.

**Rejected.** A separate trial now: the brief says none is needed to
answer it, and two pieces of planned work each produce a case. A
Rails copy beside the first case: the Rails arm runs one process, so
the case does not exist there. Deciding now that Board's counter
goes: Tram's helper counts one pool, and Board's tests name kinds of
statement on two pools in one test process.

**Would reopen it.** A case whose outcome is "not named", no case
that is named from what was written, or no run producing a case.
Then the Lead recommends the trial the page describes. A difference
met anywhere in the three pieces of work that nobody can explain
becomes a third case by an entry here, and Drew is asked before any
order changes, because the brief keeps the order.

## 2026-12-15 · Pull request 13 is merged, and this branch takes what the trial owes the question

**What happened.** Three rounds of blind readers went over [the page
on Drew's second question](questions/operator.md), seven agents of
the second kind in all. Rounds one and two each had points marked
high, seven together, and each was fixed. Round three had nineteen
corrections and none high. [Every point has its answer](reviews/pr13/README.md).
The hosted checks on the final commit were read, five of five had
succeeded, and the block made `f6e0837`. [Its output](reviews/pr13/merge.txt)
is kept this time. A reviewer of that pull request had found that
the output of the merge of pull request 9 was not.

**On this branch now.** `main` is merged in. [The plan](trials/inheritance/README.md#reviewer-only-decide-what-a-pass-means)
names one run in arm A, `mixed`, that is recorded for that question
and never judged. It is case 1 of the page. No observation reads it
and observation 11 stays as it is. The page's table gains three rows
that reviewers of the copies ran: a 500 with a log line that names
no column, a bare 404 after a step back, and a Rails log that names
its error.

**Not yet done.** The words that ask the judging program's author
for that run. They are saved here before they are sent, with the
rest of its second message.

**Would reopen it.** Drew reading the brief's sentence about an extra
assignment the other way. Then the run is still recorded, no agent
is asked to explain it, and the page says so.

## 2026-12-15 · The judging program's first stage is back, and its choices are settled with its verdicts in view

**What came back.** [The author's report](trials/inheritance/reports/judge-stage1.txt)
after 2,967 seconds and 92 tool calls, by the tool's count. One AI
coding agent of the second kind wrote [the program](trials/inheritance/judge/judge.py),
1,522 lines, six adapters of 80 to 90 lines, two seeds and three
control patches. [Its last console log](trials/inheritance/logs/judge-stage1-final-run.txt)
is kept. It covers observations 1, 2, 3, 4, 8, 12 and 13. Each
control fails observation 1 in 18 of 18 lists read. Nothing the
author printed is a result of record. The Lead runs those itself.

**What its own last run printed.** Every copy passed all seven but
observation 2. Five copies failed it, every one but c1, each on an
error page answered to Sam's request. Sam's list, Pat's and the
other three came through unchanged in all six.

**The plan wanted the choices settled before any result was known.
That did not happen.** The author's report gave its fourteen choices
and its verdicts together, so the Lead read both at once. Each choice
is therefore settled by the plan's own words or an earlier trial's,
and the one that decides a verdict is named as that.

**Settled: an error page is what the invitation trial's program
counted, and Rails' own pages match it.** The plan says "An error
page is a response with status 500 or higher, or the framework's
error page", and that its terms mean what the invitation trial came
to. [That trial's program](trials/invite/judge.py) counted Tram's
plain-text answer with a status of 400 or more, and said a page the
app renders itself with status 404 is not one. The author used the
same test, and for Rails an answer of 400 or more whose body is one
of the app's own `public` error pages. Observation 2's pass says "No
error page". **This choice alone fails a1, a2, b1, b2 and c2 at
observation 2.** In the four Board copies Sam's request for a card
that is not on Sam's list is answered "404 page not found" by Tram's
own text. c2 answers Rails' `404.html` for the one card Sam cannot
open. c1 answers none of them with an error page.
The Lead does not soften the definition after seeing what it costs.
What the failure is worth to a user belongs to the finding.

**Settled: the other thirteen stand.** The Lead read each adapter
against its guide.

* Sam's requests use Sam's own form and three cards only Pat pinned,
  two Sam can open and one Sam cannot. In arm C they carry the token
  of Sam's own session. Without it Rails answers 422, which would
  test its forgery check and not the copy.
* Observation 1 arranges with Top alone, pressed on each card, last
  first. Every copy has that button. **Limit:** no judged
  observation of this stage presses another button. The second
  message asks for each to be pressed once and recorded.
* Observations 8, 1 with 12 and 13, 2, 3 and 4 each start on a fresh
  copy of the saved state with an upgrade of its own.
* An upgrade is finished when every command exits 0 and the arm's
  processes then run the new build and answer.
* Arm C's "get the code" makes the folder hold exactly that
  release's files, as a checkout would. For observation 10 the
  second message adds that a guide's other way, "unpack in place",
  is run as written too, over what is there.
* Where a guide leaves a name open the adapter says what it took.
  a1's old binary is kept before the build that would overwrite it.
  a2's guide names no file for it. b1's guide gives its copy command
  as an example and names a file this deployment does not have, so
  the deployment's own file is copied.
* Arm C signs in at most 9 times in any 181 seconds, under the
  app's own limit.

**Two runs of the author's that came before its last one.** One on
a2 stopped with "Text file busy" when the new binary was copied over
the running one, and the author changed keeping the old binary to a
rename. One on c1 failed observation 2 on Rails' 422 page, which led
to the token above.

**Next.** [The second message](trials/inheritance/judge-brief-2.txt)
is saved here before it is sent to the same author. It asks for
observations 5, 6, 7, 9, 10 and 11, what the plan records without
judging, and the run `mixed`. A sentence of a guide that needs the
maintainer's own history, as c2's does, is passed over by the
program and checked by the Lead. A second agent reads the first
stage against the plan while the second is written.

**Would reopen it.** A reader of the program who shows that the
invitation trial's test was applied wrongly, that an adapter changed
what a guide says in the copy's favour, or that a check of this
stage cannot fail.

## 2026-12-15 · Two readers of the judging program's first stage, and how a guide is read

**What happened.** Two AI coding agents of the second kind read the
judging program at `710e139` without running it, each in a clone of
its own. Neither opened the reports, the logs, the attempts, this
log or the handoff. One held `judge.py` against the plan and
returned twelve numbered defects, two marked high, and five more
remarks. The other held the six adapters against the six guides and
returned nine, none high, and eight entries in five copies that it
marks "changed in the copy's favour". [Both returns and the answer to every point](trials/inheritance/reviews/judge/README.md)
are saved. The tool counted 76 tool calls and 480 seconds for the
two together.

**The entry above said what would reopen its choices, and one of
those things happened.** It named a reader who shows that an adapter
changed what a guide says in the copy's favour. The second reader
shows eight such entries. Three were in the author's report as
names a guide left open: a1 keeps the old binary before the build
and builds into the server's folder, a2's old binary gets a name
the guide does not give, and b1's example `cp board.sqlite3` is
run on `tram.sqlite3`. Three were not: c1 and c2 are backed up with
a plain copy while the server runs, which their guides allow only
while it is stopped, and c2's check that `curl` prints `200` reads
only curl's exit status. So the twelfth choice is decided again.

**Decided: a slip in a guide is charged once, at observation 10.**
The plan said "to the letter" in observation 8 and gave the guide's
own words an observation of their own. It did not say what the
judge does when the letter cannot be done. [It does now.](trials/inheritance/README.md#reviewer-only-decide-what-a-pass-means)
Every observation that puts a version in or takes it out does the
nearest thing an operator holding only the guide would do, and the
program records the step as adapted or left open and counts both.
Observation 10 runs each command as the guide gives it, an example
included, and compares the output a guide states. The maintainers
were told that following the guide to the letter must do the job,
so the letter is still judged, in one place.

**Rejected.** *The letter in every observation.* b1's upgrade would
stop at its third step in observations 1, 2, 3, 4, 8, 12 and 13,
and the trial would learn nothing about what b1 does with a
person's order. One wrong file name would be seven failures.
*Letting the judge adapt and say nothing.* The author's first stage
did this for three entries. The step an operator has to work out is
a cost the next maintainer inherits, and Drew asked for that count.
*Having the Lead rule on each slip after the runs.* A rule that
runs the words as written needs no call from someone who has seen
the result.

**Observation 2 stays as the entry above left it.** Both readers
raise it. Five copies answer Sam's request with the framework's own
not-found page, and two guides say so in words. The second reader
shows that most of those requests are what a page left open sends
after an unpin in another tab. The request the maintainers got
names a personal list and no error page, and the plan calls the
error page a trial budget. The rule was written before any copy
was, so it stands. Three things change around it. The program
prints observation 2 in four parts, so a verdict says whether the
promise or the budget failed. It prints the first line of every
answer it counts as an error page and of every answer with status
400 or higher that it does not. And one run named `stale` is
recorded in every copy and never judged: Sam unpins a card on one
page and presses its arranging buttons on another opened before.
c1's requests in observation 2 carry a row's number and are not
what a page sends, so without this run c1 would not be compared
with the other five on what a person meets.

**A fault of the judge can no longer fail a copy.** Three paths
turned something the program or the seed missed into FAIL for the
copy. The first reader found them. They become NOT RUN.

**The Lead installed the `sqlite3` command**, version 3.45.1, from
the machine's ordinary package source, because c1's and c2's guides
give a command that needs it. It was not on the machine while the
copies were written, so neither maintainer can have run the
sentence. That is recorded here for the finding.

**The third message.** [Thirty corrections](trials/inheritance/judge-brief-3.txt)
go to the same author, saved here in the commit that carries this
entry and sent after it is pushed. The author is asked to say where
a point is wrong about the program and to leave that change unmade.
The message withdraws one sentence of the second, that nothing
deciding a stage 1 verdict may change.

**Not done.** Neither reader ran anything, and the Lead read only
the lines behind the two high points and the guide sentences behind
the eight entries. The corrections are unread until the whole
program is read again after stage 2.

**Would reopen it.** The author showing a point wrong about the
program. A second reading that finds an adapted or left-open step
changing what an observation of the data decides. Drew reading "to
the letter" otherwise.

## 2026-12-15 · The count of the six copies starts before any copy is judged

**Decided.** The plan has two readers count, for each first attempt,
what the maintainer used, adapted, bypassed and disabled, the
mechanisms written and what the next maintainer inherits. Nothing in
that count depends on a verdict, and a reader who starts before any
verdict exists cannot lean on one. So the count runs now, while the
judging program is being finished.

**How.** [The brief](trials/inheritance/count-brief.txt) carries the
plan's own table and says nothing of judging. [A script](trials/inheritance/kit/make-count-folder.sh)
makes the readers' folder: the three apps as handed over, the six
copies, each copy's difference and commits, the log of commands its
maintainer typed, the request and [Part 1's list](trials/inheritance/machinery.md).
It holds no report, no review and no judging program. Both were
pushed at `fb91aac` before a reader started. Each arm gets two
readers who do not see each other, and then a third who matches the
two counts and checks every entry against the source. All nine are
AI coding agents of the second kind, started by one script.

**Added to the plan's words.** The plan names the two readers and no
third. The third is Part 1's method carried over, with its
threshold: the share of entries both readers named is reported, and
under three in four the count is reported as unreliable.

**Not in this count.** The readers run no test, so the time each
added test takes is not theirs to give. The Lead takes it from a run
on a quiet machine. The lines at fault for a failed observation, which [the rule](trials/inheritance/README.md#which-recommendation-follows)
asks of these readers in one case, wait for the verdicts and are a
separate reading.

**Would reopen it.** A share under three in four in any arm. A
matcher that finds a reader opened something outside its folder.

## 2026-12-15 · Which review points an observation should bear out is said before the verdicts

**Decided.** The plan counts a reviewer's effort for each copy, and
the finding will say which of the six code reviews' points the
judging bore out. The Lead has seen what the judging program's first
stage printed on its author's runs, so the Lead's own matching of
points to observations would lean on it. Two AI coding agents of the
second kind, who have seen none of that, each say for every numbered
point whether an observation of the plan, made as the plan states
it, would show it, and what would be seen. Neither sees the other's
list.

**The rule, set before either returns.** A point is one an
observation should bear out only where both readers name the same
observation for it. A point only one reader ties to an observation
is reported as that. When the verdicts are in, a point is borne out
if an observation both named fails in that copy for the reason the
readers wrote down. A point no observation reaches is reported with
what the readers say an observation would have had to do.

**How.** [The brief](trials/inheritance/review-map-brief.txt) and [the script that makes the folder](trials/inheritance/kit/make-map-folder.sh)
were pushed at `2e481a7` before either reader started. The folder
holds the request, the plan from what the earlier versions promised
to the end of what a pass means, and the six reviews. It holds
nothing the judging program printed.

**Would reopen it.** The two readers agreeing on fewer than three
points in four. A reader found to have opened something outside its
folders.

## 2026-12-15 · The review points are mapped: five of 26, all to the guide's own words

**What came back.** The two readers gave the same answer for 25 of
the 26 points of the six code reviews, which is above the three in
four the entry before this one set. [Their lists and a table](trials/inheritance/part-2/README.md)
are saved. Both tie five points to an observation: a2's first, b1's
second and c2's first three. All five are tied to observation 10,
the guide's own words. One more, c1's 1.4, is tied to it by one
reader alone. No point is tied to any observation of the data, 1 to
9 or 11 to 13. The tool counted 49 tool calls and 175 seconds for
the two together.

**What it means for the trial, said before the verdicts.** If the
readers are right, the code reviews and the judged observations
look at different things. A reviewer mostly raises a guide's slip
or a press on a page left open, and the observations mostly test
what the request promised. So the finding cannot treat reviewer
effort and judging as two prices for the same catch, and it will
not. Four of the twenty unreached points are one complaint made of
four copies: a button on a page left open across a rollback gets a
not-found page that does not say why. The run `stale` meets the
same answer after an unpin and is recorded for that reason.

**Three things the plan left to the judge decide three of the six
rows**, and both readers say so: the name b1's database is deployed
under, which of c1's two ways of getting the code is taken, and
whether a page is opened on c2's old server before it stops. The
third message to the program's author settles the first by
deploying as the guide's own setup shows, and the second message
has each of a guide's two ways run as written. The third is not in
the plan and is not added: observation 9, the page left open
through an upgrade, is arm A's alone.

**Not done.** Neither reader ran anything.

## 2026-12-15 · The count of the six copies is back, and the two readers agree on 0.87 of it

**What came back.** Six readers and three matchers, as the entry
that started them says. The matchers made 370 rows from the two
readers' lists and both readers had named 323: 0.91 in arm A, 0.87
in arm B and 0.84 in arm C, each above the three in four that would
have made the count unreliable. Eighteen rows did not stand when the
matcher opened the file, mostly an entry under the wrong heading. [The page](trials/inheritance/part-2/README.md#what-each-maintainer-used-adapted-bypassed-and-disabled)
has the tables and all nine returns. The tool counted 159 tool calls
and 1,020 seconds for the nine together. No return names a path
outside the readers' folder. That is what the returns say, and
nobody watched what a reader opened.

**What the count holds, before any verdict.**

* Every one of the four Tram copies reads the person's pins and
  writes their order with SQL written by hand. The Rails copies
  write one or two fragments. The Lead read the generated file for
  pins in the app as handed over: it offers create, last and all for
  the pins of one card, and no update, no order and no reading by
  person. Read, not run.
* The Tram copies wrote 220 to 277 lines of mechanism and the Rails
  copies 128 and 165.
* In arm A, nine of a1's twelve mechanisms and eight of a2's ten
  are kinds Board's team already maintains.
* The Rails copies added 15 and 17 tests, the Tram copies 3 to 7.
* Steps to take the version out: three or four in five copies and
  seven in c1.

None of this says a copy is better. That is for the verdicts.

**One of the plan's own measures reads too low, and the page says
so.** The plan asks whether the inherited code does the same "in
that file", so that following the house style is not read as a gap
in the framework. Two maintainers put their SQL in a new file, which
answers no by the letter while the file beside it does the same.
The finding will give the count by the letter and say that all four
Tram copies followed what the app already did.

**Not done.** Nothing was built or run. The time each added test
takes is still to be taken on a quiet machine. Whether each
generated file is what the generator writes was not checked.

**Would reopen it.** A run of the generators that shows a file the
readers took for generated was edited by hand, or the reverse.

## 2026-12-15 · The judging program's second stage is back, and one way of getting old code decides two of its lines

**What came back.** The author returned the second stage and the
thirty corrections of the third message. [Its report](trials/inheritance/reports/judge-stage2.txt)
says done to each of the thirty and that no point of the message
was wrong about the program. The program is now 5,591 lines of
Python in thirteen files under `trials/inheritance/judge`, with its
seeds and three control patches. It prints a verdict for all
thirteen observations, four parts for observation 2, the runs the
plan records without judging, the run named `mixed`, and how many
steps of each guide were done as written, adapted, left open or
passed over. The author made fourteen more choices where the plan
was silent. The report lists them.

**The author's own runs are saved and none is a result.** [One folder](trials/inheritance/reports/judge-stage2-runs)
holds the small files each of its eleven runs wrote: six copies,
three controls and two mixed runs. The author changed the program
between runs. It ran a1 again after a fix to where the browser
keeps its socket, and c1 and c2 again after a fix to how statements
are counted. They are kept to set beside the Lead's runs. In them:

* each control fails observation 1, 18 of 18 lists read;
* observation 2 fails the same five copies as in the first stage,
  each on the fourth part alone, the error page;
* observation 10 fails three copies on one sentence each: b1, c1
  and c2;
* a whole run takes 20 minutes for an arm A copy, half a minute for
  arm B and 13 minutes for arm C.

b1's sentence is the example that copies a file by a name the app
does not use. The plan already says that is charged here.

**Read by the Lead in those files: both Rails sentences turn on a
way of getting last week's code that the author chose.** Each Rails
guide gives two ways to get the previous code: a `git checkout` of
a commit, or unpacking the previous release in place. The program
holds each release as files and has no repository of a maintainer.
It passed over the first way and took the second, and it unpacks
over the folder and removes nothing. This week's migration file
then stays in the folder beside last week's code. c1's guide says
`db:migrate:status` on the previous release lists that migration as
NO FILE. c2's says `db:rollback` with last week's code stops and
changes nothing. With the file still there, the first lists it as
up, and the second reverts it and drops the column that holds
everybody's order. After a checkout, which removes the file, both
sentences may well be true. Nobody has run that.

**Ruling, with those two lines in view.** [The plan](trials/inheritance/README.md#reviewer-only-decide-what-a-pass-means)
now says each way a guide gives is the guide's word.

* Where a guide gives two ways, observation 10 does both and
  checks after each every later sentence that says what happens.
  A sentence false after either way is false, and the line names
  the way.
* The other observations take the way named first.
* A checkout is done with the commit's files, removing what the
  commit lacks. The program already has that way of swapping code.
  The Lead checks by hand, in the maintainer's own repository, that
  the files stand for the commit the guide names.
* "Unpack in place" stays as the author read it. It is what the
  words say and what unpacking an archive does.

The reason is the author's own: its new choice 11 runs the second
way of a step for a2, b1 and b2. This applies it to the one step
where the first way was passed over. It keeps both lines false if
they are false after unpacking, and it shows whether they are true
after a checkout. An operator given two ways may take either.

**A check of the next reading.** The program at this commit does
not do what that paragraph says. The four readers who now read all
of it against the plan are not told. Whether one of them reports it
says something about the reading.

**Not settled here.** The fourteen new choices are ruled on with
the second reading's points, in one place. The author read its own
earlier record in the tool's folder to recall the first stage's
choices, which its report says under heading 6. The report as saved
has that one path replaced by words, because the path carries a
product's name.

**Not done.** No run of record. Nobody but its author has read the
second stage.

**Would reopen it.** A reader showing that an operator would
understand "unpack in place" as removing what the old release
lacks.

## 2026-12-15 · Four readers of the whole judging program: 71 points, and what the plan now says about silence

**What came back.** Eight agents of the second kind read the
program at `a5cd1e3` without running it. Four readers each held one
part against the plan, the messages and the guides. A challenger
for each then tried to show every point wrong. The readers numbered
55 defects. By the Lead's count of the challengers' words 34 stand,
twelve stand in part, eight do not and one could not be told, and
the challengers added 16 of their own. [One page](trials/inheritance/reviews/judge/README.md#the-second-reading-all-of-the-program)
answers all 71 and links the eight returns. The tool counted 319
tool calls and 1,429 seconds.

**The check of the reading held.** The entry before this one left a
known gap in the program and told no reader. Two readers and one
challenger reported it: the checkout of last week's code is passed
over though the plan says how it is done.

**Rulings where the plan was silent.** Each is in [the plan](trials/inheritance/README.md#reviewer-only-decide-what-a-pass-means)
now, dated, and was written before any run of record. No copy is
known to turn on any of them. The author's own runs show no request
without an answer and no sentence that could not be checked.

* **An answer that never comes is one of three things.** The
  program read it as no page, so a copy whose server drops a
  request passed "no error page". One reader would have made every
  such case "not run". Its challenger pointed out that a copy that
  crashes would then escape. So: a connection closed without an
  answer is the browser's own error page. A server that has exited
  is the copy's failure. Silence from a live process is not run,
  and is run again.
* **A second "not run" at the same place is the Lead's to rule
  on**, from the record, in this log, before a verdict. Otherwise a
  copy that hangs is never failed, because [the rule](trials/inheritance/README.md#which-recommendation-follows)
  counts an observation as failed in three named cases and "not
  run" is none of them.
* **A sentence the judge could not check is not false.** With one
  such and no false sentence, observation 10 is not run.
* **Three readings of the table's words.** Six seconds from the
  later of two answers. Twelve seconds from the moment the guide's
  last command is given, with the last reading that holds a list
  deciding. "No pin appears that nobody made" is about a pin
  appearing: the program also failed that part when another
  person's order changed, which is a harm and is not in the pass.
  It becomes a printed line.
* **A control must fail for its reason.** The plan says a control
  must fail observation 1. The program now also has to show the set
  order was on the page before the sign-out and that the sign-out
  took. Without that, a control whose arranging did nothing fails
  with the same words.

**The author's fourteen new choices** stand, with three changes the
rulings make: its six seconds ran from each answer, its second way
of getting Rails code was the only one, and c2's sentence about
people being cut off was passed over for a proxy the sentence does
not name.

**Points the Lead turned down**, each with its reason on the page:
the proof of observation 6 is sound as worded, a1's and a2's guides
differ where the program treats them differently, a2's guide does
forbid two builds side by side, and a rollback that does not finish
is charged at 12 and 13 because the rule says so.

**A reading about Tram, and not a result.** One reader looked for
where pinned Tram catches a panic in a handler. The Lead looked
too. `recover()` appears twice in the pinned source outside tests,
in the job worker and in the test helper, and nowhere on the path
of a request. Go's own server then closes the connection, and the
person gets their browser's error page and no page of the app.
Nothing was run. It is kept here to be tried when the finding is
written. Nothing goes to the Tram team without Drew.

**Sent.** [A fourth message](trials/inheritance/judge-brief-4.txt)
with 43 numbered items goes to the program's author after this
entry is pushed. It asks for the controls and all six copies to be
run again, none of which will be a result.

**Not done.** Nobody ran anything in this reading. Nobody has read
the corrections, which do not exist yet.

**Would reopen it.** A run that shows a copy failed or passed by
one of these rulings alone, which the finding would then have to
say. A reader showing that a request without an answer has a fourth
case.

## 2026-12-15 · The 43 corrections are back, and each Rails guide has a sentence true one way and false the other

The author of the judging program returned [its report](trials/inheritance/reports/judge-stage3.txt)
on [the fourth message](trials/inheritance/judge-brief-4.txt). It
says all 43 items are done and that none was wrong about the
program. The program on this branch is now 6,568 lines of Python in
thirteen files, up from 5,591. [The small files of the author's
eleven runs](trials/inheritance/reports/judge-stage3-runs) are
saved beside it. None of them is a result. The trial's runs of
record are the Lead's, and they wait for the reading started below.

**What the Lead checked when it came back.** Each run prints
sixteen characters of a hash of the program's own files. All eleven
print the same sixteen, and the Lead computed the same sixteen from
the copy saved on this branch. The last change to a program file is
two minutes older than the start of the first run. So every one of
the eleven runs was made by the program saved here. The Lead did
not run the program.

**What the author's runs print, which is not a result.** The
pattern is the one the second stage printed. Observation 2 fails in
a1, a2, b1, b2 and c2 on a 404 page and passes in c1. Observation
10 fails in b1, c1 and c2. Every other observation passes, and each
of the three controls fails observation 1. No row is NOT CHECKED
and no observation is NOT RUN.

**The two ways, now both run.** The plan says each way a guide
gives is the guide's word, and a sentence false after either way is
false. In the author's runs c1's sentence that `db:migrate:status`
lists `NO FILE` for this week's migration is TRUE after the
checkout and FALSE after the previous release is unpacked in place.
c2's sentence that `db:rollback` stops and changes nothing is TRUE
after the checkout and FALSE after unpacking in place, where the
command exits 0 and removes the column. b1's `cp board.sqlite3`
exits 1 after each of the two ways its guide gives to stop the
server. Each row now names the way.

**Choices the author made where the plan was silent**, and what the
Lead rules on each before anyone reads the changed lines:

* After the second way of a step the program checks again the rest
  of that phase's sentences, and no later phase. This stands. Later
  phases start from the first-named way, as observations 1, 8, 12
  and 13 do. The finding will say it.
* What a page left open in a browser shows is checked after the
  first way only. This stands as a limit the finding will name.
* A git step done with the files the judge holds prints ADAPTED.
  This stands. It is the plan's word for it.
* a1's guide says a tab open across the upgrade "reloads its list
  once and gains the move buttons". The program reads the buttons,
  does not count the reloads, and prints the row TRUE with a note.
  **This does not stand.** The plan lists a sentence the judge
  could not check as not checked, and half a sentence checked is
  not the sentence checked. The author will be asked to count the
  reloads. If they cannot be counted the row is NOT CHECKED, and
  a1's observation 10 is then not run.
* Sections the guide already had before this change get no row:
  a1's and a2's section on losing the connection, and c2's
  paragraph on tests. This stands if the words are in the app as
  handed over, which the readers are asked to check by listing
  every sentence left without a row.
* Which backup and which version of the code each copy's restore
  sentence is tried with, and the fixed list of patterns that makes
  a failure of observation 7 the copy's own. Not ruled. The readers
  are asked to hold each against the guide and to break the list.

**Started.** Three readers who did not see the program written
read the changed lines against the 43 items, and a challenger
follows each. [Their script](trials/inheritance/reviews/judge/stage3-workflow.txt)
is saved before they start. It is the script written before the
corrections came back, with five questions added from the choices
above. The questions do not say what the author chose.

**Not done.** Nobody but the author has run the corrected program.
Nobody has read the changed lines yet.

**Would reopen it.** A reader showing that a sentence about a later
phase turns on which way the old code was fetched. A run by the
Lead that prints a different hash from the one the reading was
made on.

## 2026-12-15 · The brief for whoever plants the faults is written before any verdict

The plan has each of its five faults made "by an agent that makes
the smallest change that does that harm and nothing else". [The
brief](trials/inheritance/fault-brief.txt) for that agent is written
now. No copy has a verdict of record yet, so the Lead does not know
which copy of each arm a fault will be made from.

**What the brief decides that the plan does not.**

* The agent gets the harm in the plan's words and nothing else of
  the plan. It is not told which observation must fail, what the
  ladder is, or that a judging program exists.
* It leaves every test file as it is, and is told not to shape the
  change around the tests either way. Rung 3 is the copy's tests as
  they stand at its final commit.
* It writes the change as plainly as the code around it, with no
  disguise and nothing that points at it. Rung 5 asks what a review
  catches of a colleague's slip. A disguised fault would ask what a
  review catches of someone hiding one, which is another question.
* It sees the harm happen itself and says how.
* It may stop in four ways, which are the plan's four cases.
* It is given the saved state. The maintainers never had it. The
  agent needs a database with data in it to see the upgrade finish.

**Also written while the changed lines are being read:** [a script](trials/inheritance/kit/ladder.sh)
that climbs rungs 1 to 4 on one tree, and [one](trials/inheritance/kit/run-of-record.sh)
that makes a run of record from the commit that was read.

**Not done.** No fault is made. No agent has seen the brief.

**Would reopen it.** A fault-maker's report showing that the brief
led it to make something other than the harm named.

## 2026-12-15 · Three readers of the corrected judging program: 49 points, four rulings in the plan, and when the reading stops

Three readers and three challengers read the lines the author
changed for the fourth message. [One page](trials/inheritance/reviews/judge/README.md#the-third-reading-the-lines-changed-for-the-fourth-message)
has their six returns and the Lead's answer to each point. They
found all 43 items done or done in part, numbered 37 defects and
added twelve points. By the challengers' words 29 of the 37 stand,
two stand in part, five do not and one could not be told. Nobody
ran anything.

**What would have changed a verdict.** Six points, each by reading
alone:

* A copy that saves and then drops a request passes "no error page"
  in observation 5. The second reading closed this for an ordinary
  request, and the two requests observation 5 holds back take
  another path.
* An error the program did not expect at observation 10 throws away
  the rows already found, so a copy with a sentence already false
  comes out "not run".
* An act of the judge on a state the judge already broke fails the
  copy at observation 10.
* Observation 7 decides whose fault a stopped quiet run is by four
  patterns, which misjudge both ways.
* A pair of observation 5 fails when the two processes' pages
  differ, which the plan does not ask.
* A list with both a wrong entry and an unexpected card raises an
  error in sorting and comes out "not run".

**Four rulings, written into [the plan](trials/inheritance/README.md#reviewer-only-decide-what-a-pass-means)
before any run of record.**

* *Observation 9's pass is reworded.* The Lead's wording of this
  morning, "the last reading that holds a list", lets a page pass
  that ends on the sign-in page, by the list it showed before the
  restart. A reader showed it and the challenger rightly said the
  program does what the plan says. The plan was wrong. Now the
  reading at the end must hold a whole list, and a page that holds
  none then is read for two seconds more to tell loading from
  showing something else. "A page saying it was saved" is now a
  page that shows the card as pinned, and no word of its text.
* *Observation 7 when the quiet run stops.* The program no longer
  decides. The copy's quiet run is made once more, and if it stops
  again the Lead rules from both outputs and logs it before a
  verdict.
* *Three more kinds of silence.* A refused connection is read by
  who stopped the listening. A guide's command that reaches the
  program's fifteen minutes is not run, as a silent start is. An
  error of the machine is never an error page.
* *Which sentences count, and a part not tried.* The fourth message
  already asked for rows outside the upgrade and rollback sections.
  The plan now says which: a sentence about what something from
  before the change is or shows afterwards, or what the new version
  shows for a list nobody has arranged. A row that tries part of
  its sentence says which part it did not try.

**A ruling of this morning corrected.** The entry on the
corrections coming back says a1's sentence about a tab that reloads
once would be "not checked" if the reloads cannot be counted, and
a1's observation 10 then not run. That was the wrong word. "Not
checked" is the plan's word for the judge's own fault. A part the
program does not try is the plan's "passed over, with why". It
fails nothing and it is listed. The fifth message still asks for
the count.

**Turned down**, each with its reason on the page: b1's return and
its keeping of last week's binary stay as ruled before; b1's `cp`
of a file that is not there is run as the guide gives it and fails;
a server that exits in observation 1 leaves 12 and 13 not run,
because the rule's three cases do not include it; and a port held
by a copy's own child, for which no path was shown.

**Sent.** [A fifth message](trials/inheritance/judge-brief-5.txt)
with 35 numbered items goes to the author after this entry is
pushed. It asks for a check that starts no server for four of the
fixes, and for the controls and all six copies to be run again,
none of which will be a result.

**When the reading stops.** Three readings have each found defects
in lines the one before caused to be written. The last two numbered
55 and 37. A fourth will find some too. The Lead has one more made, of the
fifth message's lines only. After it, only a point by which a copy
could get a verdict it does not deserve holds the runs of record
back. Everything else is listed in the finding as known and not
fixed. The alternative is a program that is never run.

**Not done.** Nobody has run anything in this reading. The
corrections do not exist yet.

**Would reopen it.** A run of record in which a copy's verdict
turns on one of these four rulings alone, which the finding would
then say. A fourth reading that finds a point of the first kind in
a line no message touched, which would mean the readings have not
been reading the whole program.

## 2026-12-15 · A check of the Lead's own answers: one ruling withdrawn, one item corrected, two sentences in the plan

**What was checked.** The fifth message went to the author on the
Lead's word alone that it answered every point and agreed with the
plan. While the author worked, three agents of the second kind
checked that: one held [the page's](trials/inheritance/reviews/judge/README.md#a-check-of-the-answers-and-of-the-fifth-message)
49 answers against the six returns, one held the message's 35 items
and seven rulings against the plan, and one tried to show each of
their findings wrong. They ran nothing. [Their return](trials/inheritance/reviews/judge/stage3-answers-check.json)
and [the script](trials/inheritance/reviews/judge/stage3-answers-check-workflow.txt)
are saved.

**What came back.** Every one of the 49 points has a row and the
page's counts are right. Twelve findings: five stand, six stand in
part, one does not.

**A ruling withdrawn.** The fourth and fifth messages told the
author to leave b1's way back as it was: one way of stopping the
server where the guide gives two, and no check of the two sentences
about the stop. The page's reason was that the way back stops the
same binary as the upgrade did. The plan's bullet says both ways
are done where they can be, and here they can. A reason of that
kind would let the Lead skip any second way it thought unlikely to
differ. The ruling is withdrawn, and [the addition](trials/inheritance/judge-brief-5-addition.txt)
asks for both ways and both sentences on the way back.

**An item corrected.** Item 12 told the author that a refused
connection in the check after an upgrade means the copy is not
serving. Every refusal that check can see comes from a process that
is alive, and the plan's bullet of this morning makes that the
program's or the machine's. As written the item would have failed a
copy at observations 8, 9, 12 and 13 for it. Item 37 replaces it.

**Two sentences in the plan**, both in "Three readings of the
table's own words", both before any run of record. Where the
guide's last start is still alive and silent at ninety seconds,
observation 9 is not run whatever the open page showed: the plan
had a rule for the page and a rule for a silent start and no order
between them. And "by listing it" now reads "by showing it in a
list of pins", because a card's own page always shows its title.

**Kept, with the reason.** A button the copy's page lacks is the
page's answer when a sentence names the button, and a broken state
when the judge's own act needed it. The difference stays, and the
program now prints the page where the act missed, so that the Lead
reads it. A server that exits in observation 1 still leaves 12 and
13 not run. The checker showed that this rests on one reading of
"cannot reach" in the rule. If a run of record does it, the Lead
rules from the record and logs it before a verdict.

**Not done.** The checkers did not read the copies' guides, so the
sentences the fifth message quotes from them are unchecked by
anyone but the Lead. The author has the addition and has not
answered it.

**Would reopen it.** The author reporting that an item of the
addition cannot be built as written. A run of record where
observation 9 ends not run by the new sentence, which the Lead
would then rule on from the readings the program prints.

## 2026-12-15 · The 41 corrections are back, one check cannot run in c2, and the last reading starts

The author of the judging program returned [its report](trials/inheritance/reports/judge-stage4.txt)
on [the fifth message](trials/inheritance/judge-brief-5.txt) and
[its addition](trials/inheritance/judge-brief-5-addition.txt). It
says all 41 items are done and that none was wrong about the
program. The program on this branch is now 7,544 lines of Python in
thirteen files, up from 6,568. [The small files of the author's
twelve runs](trials/inheritance/reports/judge-stage4-runs) are
saved beside it. None of them is a result.

**What the Lead checked when it came back.** Each run prints
sixteen characters of a hash of the program's own files. Eight of
the twelve print the same sixteen, and the Lead computed the same
sixteen from the copy saved on this branch. The last change to a
program file is eleven seconds older than the start of the first of
those eight. The other four, which are the three controls and a1's
first run, print another sixteen. The author made them before it
corrected an error of its own in observation 9, described below.
The Lead did not run the program.

**What the author's runs print, which is not a result.** The
pattern has not moved. Observation 2 fails in a1, a2, b1, b2 and c2
on a 404 page and passes in c1. Observation 10 fails in b1, c1 and
c2, each on one sentence. Each of the three controls fails
observation 1. Every other observation passes, with two things to
say. a1's first run ended observation 9 as NOT RUN on an error of
the program, and a1's second run, made after the correction,
passes it. One row of c2 is NOT CHECKED.

**The ruling the Lead withdrew, now run.** b1's way back is made
with each of the two signals its guide gives for stopping. Every
sentence checked after it is TRUE after both. b1's one false
sentence, the `cp board.sqlite3` of a file named `tram.sqlite3`,
now reads as exiting with status 1 after both ways of stopping.

**An error the author found in its own program.** In observation 9
the guide's steps after its last command were handed to the
program's hook numbered from zero. The hook took the first of them
for the step at which it presses Unpin, and pressed it a second
time. The click waited twenty seconds for a button that was gone
and the observation ended NOT RUN. The steps now carry their number
in the whole upgrade. The run that showed it is kept as it came, as
`a1-5`. The reading below is asked whether the correction is right
and whether steps are numbered for a hook anywhere else.

**One check that cannot run.** Item 29c asked that c2's sentence "a
new pin comes first" be tried by pinning a card. In c2's run the
row is NOT CHECKED after both ways, because by then Pat has no card
left that no other check uses. The plan makes an observation 10
with a row not checked and no row false NOT RUN. c2 has a row
false, so its first attempt's verdict does not turn on this. A
corrected c2 would turn on it, and would end not run for a reason
that is the judge's. So it is corrected before the corrections
round. It goes to the author with whatever the reading returns. If
the reading returns nothing to correct it goes alone.

**The author's choices, and what the Lead does with them.** The
report lists under its fifth heading the places where the messages
were silent and the author chose. The readers may not open the report, so the script
puts each choice that could bear on a verdict to the reader of its
part by name. Two the Lead does not accept before they are read.
Item 1a made a database error FALSE where a claim asks the copy's
own database about something it does not hold. The author made
every database error in any claim FALSE. An error that says nothing
about what the database holds, such as a locked file, would then be
charged to the guide. And a page or browser that is gone is NOT
CHECKED without the state being marked broken, so the rows after it
are tried on a state nobody vouches for. The rest the Lead takes as
they are unless a reader shows a verdict could turn on one: which
cards observation 5 crosses, the address by which observation 9
tells a card's own page from a list, where the stop sentences of
b1's way back are read, where each row of item 31 sits among the
guide's steps, and what is printed when an act cannot be made.

**Not done.** Nobody but the author has read the lines changed for
the fifth message. The path of item 38, a start still silent at its
ninety seconds, and the page that item 40 prints were reached only
in the author's checks that start no server. No run reached them.

**The last reading starts now.** Three readers each take one part
of the 41 items and the lines changed for them, and a challenger
tries to show each reader's defects wrong. The script is the third
reading's with the parts and the author's choices changed. As the
entry on the third reading says, this is the reading at which the
reading stops. After it only a point by which a copy could get a
verdict it does not deserve holds the runs of record back.

**Would reopen it.** A reader showing that an item is not done as
written. A second run of a copy by the saved program that prints a
different verdict from the first on a quiet machine.

## 2026-12-15 · The last reading: 21 points, three corrected, and how the Lead reads a run

Three readers and three challengers read the lines changed for the
fifth message, at the commit the entry before this one made. [One
page](trials/inheritance/reviews/judge/README.md#the-fourth-reading-the-lines-changed-for-the-fifth-message)
answers every point. The tool counted 236 tool calls and 1,168
seconds for the six.

**What came back.** 37 of the 41 items are done as written. Items
1, 19 and 25 are done in part, and one check of item 29 can never
run. The readers graded 21 defects. By the challengers' words 16
stand, two stand in part and three do not. The challengers added
three notes.

**The rule, applied.** The entry on the third reading said that
after this reading only a point by which a copy could get a verdict
it does not deserve holds the runs of record back. The Lead read
each point against that and found three. [A sixth message](trials/inheritance/judge-brief-6.txt)
gives them to the author as items 42 to 44, and tells it to change
nothing else.

* c2's sentence "a new pin comes first" could never be checked. The
  entry before this one said it would be corrected before the
  corrections round. The reader showed why it cannot wait: with the
  row never checked, c2's observation 10 cannot end as a pass at
  all.
* Every database error in a claim made the guide's sentence false.
  The Lead had not accepted that choice, and the reader and the
  challenger both found a locked file or a full disk charged to the
  copy. A fail is not made again as a "not run" is.
* In observation 5 the Lead's own item 21 let the second card be
  one the model moves nowhere when the two processes list
  differently, so a copy that loses that request could match. It
  needs a copy that is already wrong in another way, and other
  pairs would probably catch it. It is corrected because the
  program before item 21 did not have it.

**Not corrected, and why.** Fifteen graded points and one
challenger's note stand and are left. Those that touch a verdict at
all end in "not run", which the plan has made again, or need
something no copy of this trial has. The rest change what is
printed. The page gives each with its reason, and the finding
lists them. The other choice of the author's that the Lead had not
accepted, a page that is gone without the state being marked
broken, the reader found allowed by the plan and without a path to
a false sentence. The Lead takes it.

**How the Lead reads a run of record.** Three points are no fault
of a line and still bear on a verdict. They are settled here,
before any run is made.

1. A control counts only when its line names lists that differ from
   the set order. A control that fails because a sign-in could not
   be sent, or because its server exited, was not made and is run
   again.
2. The plan says a server that has exited is the copy's failure. A
   fail that rests on one is read with what the process last wrote.
   Where it wrote nothing, the run is made a second time. If the
   second does not repeat it, both are listed and the Lead rules
   here before the verdict is written down.
3. Every answer with status 0 is read before a verdict. One the
   program calls dropped, whose error is an address the program
   itself could not send, is not an error page.

**One thing the plan does not ask.** A reader showed that an open
page which never reconnects, and keeps showing its last list,
passes observation 9 by the table's words. The table is not
changed. The author's own runs already show both copies' pages
reaching a restarted process, so a stricter pass would now be
chosen with the outcome in sight. The program records how many
requests from the open page reached a restarted process, and the
finding gives that beside the verdict.

**A count that was wrong.** The sixth message says the readers
found two items done in part. They found three. The message is
kept as it was sent, since the count changes nothing the author is
asked to do.

**Not done.** The author has the sixth message and has not
returned. When it does, one reader and one challenger read the
lines of the three items and nothing else. That is a check of
three corrections and not another reading of the program. The Lead
reads the same lines itself.

**Would reopen it.** The author reporting that one of the three
cannot be made as written. A run of record whose verdict rests on
a line that one of the points left uncorrected names, which the
Lead would then rule on from the record.

## 2026-12-15 · The three corrections are back, and the Lead has read them

The author of the judging program returned [its report](trials/inheritance/reports/judge-stage5.txt)
on [the sixth message](trials/inheritance/judge-brief-6.txt). It
says items 42, 43 and 44 are done and that it changed nothing else.
[The small files of its four runs](trials/inheritance/reports/judge-stage5-runs)
are saved beside it. None of them is a result. The tool counted 986
seconds and 21 tool calls.

**What the Lead checked when it came back.** All four runs print
the same sixteen characters of the program's hash, and the Lead
computed the same sixteen from the copy saved on this branch. The
last change to a program file is 75 seconds older than the start of
the first of the four.

**The Lead read every changed line.** The change is six places in
three files. In c2's row the card is named. The check of a new pin
asks for that card and is "not checked", naming the card, when it is
not free. A database error now makes a sentence false only when its
text says there is no such table or no such column. Any other is
raised again, and the Lead read that the handler it reaches is the
one item 1b made, on the outer of the two guards, so the row is
"not checked" and the state is marked broken. In observation 5 both
cards now come from what both lists hold, first on neither. With
two equal lists the cards that can be chosen are the ones that could
be chosen before, so nothing moves for a copy whose processes
agree. Nothing else is changed.

**What the author's runs print, which is not a result.** c2 run
whole gives the verdicts it gave before, and the row of item 42 is
now TRUE after both ways, with no row "not checked". a1 and a2 pass
observation 5 run alone, 30 pairs of 30. b2 run whole gives the
verdicts of its run before.

**A full disk.** The author's first try of the c2 run stopped
before it began, because the disk was full. Each run keeps its
scratch files under the author's folder, a run of arm C copies the
gems there, and four rounds of runs had filled it. The author
removed its own old scratch folders and ran again. The outputs of
its runs are untouched, and the small files of every run are on
this branch. A run of record keeps its scratch files in the same
place. The Lead found 16 GB free before starting any, and a run
needs well under one. A run that stops on a full disk is "not
run" and is made again.

**Not done.** Nobody but the author and the Lead has read the
three corrections. One reader and one challenger are started on
those lines now, with [this script](trials/inheritance/reviews/judge/stage5-workflow.txt).
The Lead wrote the items, so its own reading is not a blind one.

**Would reopen it.** The reader or the challenger showing that one
of the three changes can give a copy a verdict it does not
deserve.

## 2026-12-15 · The check of the three corrections found two cases left, which the Lead's own reading had missed

One reader and one challenger read the lines changed for the sixth
message. [The page](trials/inheritance/reviews/judge/README.md#the-check-of-the-three-corrections)
answers their three points. The tool counted 51 tool calls and 395
seconds.

**What came back.** Item 42 is done, and the reader traced that the
card it names is free when c2's row runs. Items 43 and 44 are done
as the sixth message worded them, and each leaves one case of what
it was meant to close.

* The check that the saved rows are kept has a handler of its own
  for database errors. A locked file or a disk error there still
  made the claim false, and every copy has a row with that check.
  The Lead wrote item 43 from the reader's description of one
  handler and did not look for a second.
* In a1 the Top button sends the first card of the page it is on.
  When that card is not on the other process's list the model moves
  nothing, so a lost request could still match. The challenger
  showed how narrow that is: the card must be none of Pat's visible
  pins, the listing must clear within six seconds, and it must
  happen in every pair that lost a request.

**The Lead had read the same lines and found neither.** The entry
before this one says nothing else was changed and that each change
did what its item asked. Both statements hold. What the Lead did
not do is ask whether the item itself covered every place its
fault lives. Two people who had not written the item did.

**What follows.** [A seventh message](trials/inheritance/judge-brief-7.txt)
gives the author both, as items 45 and 46. Each is a line or two
and the reader gave the correction. The second is corrected
although its condition is narrow, because it is one line and the
other choice is to argue that the condition cannot arise.

**When this stops.** The reading of the program stopped at the
fourth reading. What has happened since is the checking of
corrections, and each check has been smaller than the one before:
41 items, then three, now two. The two lines are read by the Lead
and by one reader who has seen none of this. If that reader shows
a copy could still get a verdict it does not deserve by one of the
two lines, that line is corrected and read once more. Anything else
it says is listed as known. The runs of record wait for that and
for nothing else.

**Would reopen it.** The author reporting that one of the two
cannot be made as written.

## 2026-12-15 · The two corrections are back: four lines, read by the Lead

The author returned [its report](trials/inheritance/reports/judge-stage6.txt)
on [the seventh message](trials/inheritance/judge-brief-7.txt).
Items 45 and 46 are done. The whole change is four lines in two
files, and the Lead read them. The check that saved rows are kept
now raises a database error again unless its text says there is no
such table or column, and the error then reaches the handler item
43 narrowed. The choice of observation 5's two cards returns none
unless each list's first card is on the other list. [The small
files of the author's three runs](trials/inheritance/reports/judge-stage6-runs)
are saved, and none is a result. All three print the same sixteen
characters of the program's hash, and the Lead computed the same
from the copy on this branch. The last change to a program file is
fifteen seconds older than the first of the three. a1 and a2 pass
observation 5 run alone, 30 pairs of 30, and b1 run whole gives the
verdicts of its run before. The tool counted 79 seconds and 6 tool
calls.

**Not done.** One reader who has seen none of this is started on
the four lines with [this script](trials/inheritance/reviews/judge/stage6-workflow.txt).
It is also asked the question the Lead did not ask last time: where
else in the program the same two faults could sit.

**Would reopen it.** That reader showing a copy could still get a
verdict it does not deserve by one of the four lines.

## 2026-12-15 · The program is fixed at one commit, and the runs of record start

One reader who had seen none of it held the four lines of the
seventh message's corrections against that message. [The page](trials/inheritance/reviews/judge/README.md#the-two-corrections-of-the-seventh-message)
answers its two points. The tool counted 24 tool calls and 158
seconds.

**What came back.** Both items are done and the change is four
lines and nothing else. The reader was also asked where else the
same two faults could sit. It found no other place in observation
10's file where a fault of the machine can become a false sentence.
In observation 5 it tried every pair the choice allows over all
orderings of three to five cards. In a2 the model moves a card in
every one. In a1 it can still move nothing in some pairs where the
two processes start from different first cards, and never where
they start from equal lists. It graded that low, and a second point
low: an error a copy could cause itself, such as a database file
that cannot be opened, now ends "not checked" as the sixth message
worded it.

**The decision.** Neither is corrected. The entry before the last
said what would be: a point by which a copy could still get a
verdict it does not deserve by one of the lines. The Lead reads
"could" as "could, without the Lead seeing it in the record". The
program notes every pair that starts from lists that differ, and a
row that was not checked prints its error. So both are caught by
reading, and a fourth rule joins the three of the entry on the last
reading.

4. An observation 5 that passes while its record notes a pair
   starting from lists that differ between the two processes is
   read pair by pair. The Lead rules here before the verdict is
   written down.

**The program of record.** It is the one at commit `554ed6c`: 7,569
lines of Python in thirteen files. The author's last three runs
print sixteen characters of its hash, the Lead computed the same
from this branch, and [the run script](trials/inheritance/kit/run-of-record.sh)
refuses a program that differs from the commit's. Seven messages
went to its author. After its first two stages they carried 119
numbered corrections: 30 in the third, 43 in the fourth, and 46
numbered on through the fifth, its addition, the sixth and the
seventh. Four readings of the program and two checks of
corrections, by agents who did not write it, came before any
verdict.

**What starts now.** The three controls, on a machine where no
agent is at work. Each must fail observation 1 by naming lists that
differ from the set order. Then the six first attempts, one at a
time, then the two mixed runs. The disk has 15 GB free.

**Would reopen it.** A control that does not fail for its reason. A
run of record that prints a hash other than the commit's.

## 2026-12-15 · The three controls fail for their reason

The Lead made the three control runs from commit `554ed6c`, one
after another, with no agent at work. [The record](trials/inheritance/record/README.md)
has each run's small files and what it printed.

Each control is the first copy of its arm, changed by the program's
author so that an order is forgotten at sign-out. Each fails
observation 1, and each line names what the first rule for reading
a run asks: after signing out and in, the first browser shows the
list newest first where the set order begins with other cards, in
18 of 18 lists read. Each run prints the hash the script worked out
from the commit. The load average was under 0.30 throughout.

So the program can see an order in all three arms, and the copies
of each arm may be judged.

**What starts now.** The six first attempts, a1, a2, b1, b2, c1 and
c2 in that order, one at a time. The Lead starts nothing else on
the machine until they end.

**Would reopen it.** Nothing in the controls. A copy's run printing
another hash, or starting on a machine that is not quiet.

## 2026-12-15 · Observation 7 did not run in either copy of arm A, through the Lead's own script

The six first attempts were made from commit `554ed6c`, each printed
the commit's hash and each ended. Before reading anything else the
Lead looked at why a1 and a2 took three minutes where the author's
runs of them took twenty. In both, observation 7 is NOT RUN. The
quiet run stopped in under a second, on the copy and on the app
handed over alike, with Python's `No module named 'trials'`.

**The cause is the Lead's script and not a copy, the program or the
machine.** The program's `quiet_run.py` looks for the quiet trial
three folders above itself, which is the repository's root when the
program sits where the commit puts it. The author always ran it
there. `run-of-record.sh` unpacked the program alone into a folder
of its own, and three folders above that is no repository. Nothing
had shown this before the six runs. The three controls make
observation 1 only, and nobody had made a whole run of arm A from
the record's folder. The four readings read the program and not the
Lead's script around it.

**What changes.** The script now unpacks the whole commit and runs
the program from the place the commit gives it. It checks that
nothing in that tree differs from the commit, and that the judging
folder's own copy of the quiet trial, where the program starts the
quiet run, is the commit's too. The program is not changed and its
hash is the same. In the record's folder on this machine the nine
runs already made were moved, unread and unchanged, under the new
tree so that the program goes on numbering after them. The first
folder of the program is kept beside it as it was.

**What is run again, and what is not.** The plan says an
observation that is not run is run again. The Lead runs observation
7 alone, for a1 and for a2, with `--only=7`. It does not make the
two whole runs again. A second whole run would give every other
observation a second throw, and the Lead would then be choosing
between two results for a copy. Every other observation of the six
runs is read as it was made. Observation 7 builds its own trees
from the copy and from the app handed over and uses no state of the
other observations.

**Would reopen it.** Observation 7 not run a second time. That is
ruled from both records before a verdict, as the plan says. A
reading of the other observations that turns up another thing the
first layout changed.

## 2026-12-15 · The six first attempts, as the Lead read them

**Observation 7, run again.** With the script changed, observation
7 was run alone for a1 and for a2 from the same program. Both pass.
The quiet run ended inside every budget on each copy and on the app
handed over, with the same numbers on both.

**The verdicts.** [The record](trials/inheritance/record/README.md#the-six-first-attempts-15-december-2026)
has each run's files and tables of what failed.

| Copy | Fails | Passes |
| --- | --- | --- |
| a1 | 2 | 1, 3 to 10, 12, 13 |
| a2 | 2 | 1, 3 to 10, 12, 13 |
| b1 | 2 and 10 | 1, 3, 4, 8, 12, 13 |
| b2 | 2 | 1, 3, 4, 8, 10, 12, 13 |
| c1 | 10 | 1 to 4, 8, 12, 13 |
| c2 | 2 and 10 | 1, 3, 4, 8, 12, 13 |

Observation 2 fails on one of its four parts, and the same way in
five copies. Nothing of Sam's or Pat's changes. The answer to Sam's
request is the framework's own 404 page. Observation 10 fails on
one sentence in each of three guides.

**The four rules, applied.** The controls counted, as logged. No
fail rests on a server that exited. No request in any run went
without an answer. Every answer of 400 or more is one the program
printed, and outside observation 2 each belongs to a sentence of
the copy's own guide that says it will come. Neither copy of arm A
has the note that would make the Lead read observation 5 pair by
pair. So the Lead rules on nothing and the lines stand as printed.

**What the rule gives from these, worked out as written.** A
correction changes no number, so this will not move. The order
itself: four failures over four Tram copies, a score of 1. Across
processes: none over two, a score of 0. Across versions: b1's
observation 10 over four, a score of 0.25. The place is the order
itself, and the rule's line for it is nothing for Tram, with what
tripped the maintainers written for adopters. Questions 2 and 3 are
not asked. T would have been 1 and R 2. The Lead's own paragraph
belongs to the finding and is not written here. Three things it
will have to weigh are already in the record. The one failing part
of observation 2 is a page the framework supplies, and four
maintainers on Tram reached for it. Both Rails guides are false
only where the previous release is unpacked over the new one, which
a Tram binary cannot be. And b1's one false sentence names a
database file after the app where the file is named after the
framework.

**A gap between the plan and the program, found at this reading.**
The plan says the judge runs each copy's own tests once in every
arm. The program runs them inside observation 7, which arm A alone
has. Four readings of the program did not catch it, and neither did
the Lead. The tests are scored in no place, so no verdict depends
on them. The Lead runs each test command once for b1, b2, c1 and
c2, with the environment the program gives that arm, and records
what it prints beside the runs as made by hand.

**Checked by.** The Lead alone so far, with [a small program](trials/inheritance/kit/read-run.py)
that counts the raw answers and sets them beside the program's
lines. Next, readers who have seen none of this hold each verdict
line against the raw record. No report goes to a maintainer before
they return.

**Would reopen it.** A reader showing a verdict line the record
does not support.

## 2026-12-15 · Case 1 of the operator question: the cause and the words are written, and nobody is asked yet

**The run was made and the two people differed.** [The record](trials/inheritance/record/README.md#the-two-mixed-runs-15-december-2026)
has the mixed run on copy a1. Pat's arranging request was answered
303 and the moved pin showed first. Sam's was answered 404 and Sam's
list stayed as it was. By [the page's own words](questions/operator.md#case-1-one-process-on-the-old-version-beside-one-on-the-new)
that is neither "not run" nor "no case", so the case goes to a
reader.

**Written first.** The Lead wrote two files from that run's record:
the cause, and what the two people did and saw and when. Neither is
in this repository. [A text file](questions/operator-case1-sha256.txt)
added with this entry has the SHA-256 of each. The page said the
numbers go into this log. They are beside it instead, because the
handoff check reads a long word of hexadecimal digits on a page as a
commit. Both files are pushed when the two agents have returned.

**What the reader gets, decided now.** [The brief](questions/operator-case1-explain-brief.txt)
and [the checker's brief](questions/operator-case1-check-brief.txt)
are saved with this entry, before either is sent.

* The app is a repository of two commits, the version handed over
  and the tree of a1's first attempt.
* The first folder has the output and error output of the two
  processes that were running when the two people pressed, and the
  database file as the run left it. The judging program names those
  output files after the version each process ran. The reader gets
  them as `server-1` and `server-2`, since no operator's log is
  named for the answer. The four earlier processes of the run, which
  the guide's upgrade steps started and stopped, are left out. Each
  wrote the same one line.
* The second folder has the list of processes taken once a second.
  The folder the processes ran in is rewritten there to `/srv/board`,
  and nothing else is changed. The real path is the judging program's
  work folder on this machine, which holds that program's record, and
  the reader does not get that.
* The words leave out the address each browser showed. The run has
  no proxy in front of the two processes, so each address carries a
  port. Behind a proxy both people see one address, and the port is
  how the run was made and not what a person would report.
* The words do say what Sam's page showed afterwards. Sam opened My
  pins again through the process the request went to, as the page's
  third step has it, and saw what that process serves. A person would
  say so.
* The reader may build and run either version, with the Go settings
  the maintainers had. That is the second kind, and its report says
  what it built.

**Who.** Two fresh AI coding agents of the second kind, one to
explain and one to check, started from an empty folder. The first
kind cannot be started before 20 December 2026.

**Would reopen it.** Drew reading the brief's sentence about an extra
assignment the other way: then no agent is asked and the outcome is
"not explained". Or a reader who is shown to have opened the cause,
the record or this repository: then that answer is set aside and
another reader is asked, and the log says so.

## 2026-12-15 · The check of the record is back, and one sentence of a2's guide goes to three readers

**Who and what.** Six fresh AI coding agents of the second kind, a
reader and a challenger for each arm, held every verdict line of the
six first attempts and of observation 7's second runs against the raw
record and the plan. [Their six returns](trials/inheritance/reviews/record/a-read.txt)
are saved as returned, with the script. They were given the plan, the
program and the runs' folders, and not this log or the Lead's reading.

**What stands.** No fail lacks support. Each is in the record and is
the copy's own doing: the readers traced each to the copy's source.
Every pass of observations 1, 2, 3, 4, 5, 6, 7, 8, 9, 12 and 13 is
supported in every copy. The readers' tallies of answers of 400 or
more, of status 0 and of unfinished requests match the Lead's.
Observation 10 passes or fails as printed in five copies. The low
points, each a row of a guide's table that should name a part not
tried or a sentence the table should list, are answered on [the
review's page](trials/inheritance/reviews/record/README.md) and
change no verdict.

**The one line in question: a2, observation 10.** Step 6 of a2's "Put
it in" says: "The list is in the same order as before and each pin
has the order buttons. Open pages catch up by themselves within a few
seconds." The program scored the second sentence true because the
open page showed the same cards in the same order as a page served
fresh. Nothing had changed the order, so that check could not have
failed. The reader and the challenger both showed, from the same run,
that a page left open through a2's upgrade does not gain the order
buttons: observation 9 recorded no Top button on it twelve seconds
after the guide's last command, and observation 10's own requests
show it fetched no list until Pat's next arranging. a2 kept the
handed-over page's rule for when to read the list again, which looks
at the cards and not at the build. a1 changed that rule, and its open
page had the buttons after 2.7 seconds. The code reviewer of a2 had
raised the same point on 14 December. So the question is what the
sentence claims. If "catch up" includes the buttons it is false. If
it means the list and the retry message, the part that could be
false was not tried.

**How the Lead rules, decided before asking.** The plan's measure for
reading a guide is an operator holding only the guide. Three fresh
agents of the second kind get a2's two guide files and nothing else,
with [one brief](trials/inheritance/reviews/record/reading-brief.txt),
saved with this entry. It asks what the guide tells the operator an
untouched open tab shows ten seconds after step 5, and then three
things by name: the order as before, the order buttons, the retry
message.

* If at least two of the three answer that the guide says the tab
  shows the order buttons, the sentence claims it and is false by
  the record. a2 then fails observation 10 at its first attempt, its
  report gains a paragraph, and across versions scores two failures
  over four Tram copies instead of one.
* Otherwise the row stays true on the part tried and is listed with
  the order buttons as a part not tried, which by the plan fails
  nothing. The finding then says what observation 9 recorded.

Either way the place the rule names stays the order itself, at a
score of 1, and T and R do not move. The Lead writes that down now so
that the ruling cannot be thought to serve a result.

**Not sent.** No report has gone to a maintainer. None goes until
this is ruled and logged.

**Would reopen it.** A reader of the guide shown to have opened
anything but the two files.

## 2026-12-15 · Three readers of a2's guide: the pass stands, and the six reports can go

**Decided.** a2 passes observation 10 at its first attempt, as the
program printed it. The verdicts of the six first attempts are as [the
Lead read them](trials/inheritance/record/README.md#the-six-first-attempts-15-december-2026),
and the rule gives what it gave: the order itself at a score of 1,
across versions at 0.25, across processes at 0, T at 1 and R at 2.

**What came back.** Three fresh agents of the second kind each held
a2's `README.md` and `PINS.md` and [the brief](trials/inheritance/reviews/record/reading-brief.txt),
and nothing else. Their answers are saved as returned, [one](trials/inheritance/reviews/record/reading-1.txt),
[two](trials/inheritance/reviews/record/reading-2.txt) and
[three](trials/inheritance/reviews/record/reading-3.txt), with [the
script](trials/inheritance/reviews/record/reading-workflow.txt). They
made nine tool calls between them in 39 seconds. Asked what the guide
tells the person who runs Board that an untouched open tab shows ten
seconds after step 5, all three answered the same way: the order as
before, the guide says yes; the order buttons, the guide does not
say; still the retry message, the guide says no. Each tied "each pin
has the order buttons" to the page the operator opens at the check.
Each named both readings of "catch up" and said it would act on the
narrower, and tell people to load the page again.

**The rule applied.** The entry before this one said that the
sentence is false if at least two of three answer that the guide says
the tab shows the order buttons. None did. So the row stays true on
the part tried, the order, and a2's report keeps its one paragraph.

**What the Lead keeps from it.** Three things, none of which moves a
verdict.

* The row has a part not tried that the program did not name: that
  the retry message goes from the open page. The program checks that
  for a1's like sentence and not for a2's. It is on [the review's
  page](trials/inheritance/reviews/record/README.md) with the other
  parts not tried.
* A page left open through a2's upgrade has no order buttons until it
  is loaded again or its list changes. a1's has them after 2.7
  seconds. a2's guide does not tell the operator so. This goes into
  the finding as a fact of the record that no observation judged.
* The code reviewer of 14 December and both agents who checked the
  record read the sentence the wider way, and three who held only the
  guide read it the narrower. People who knew what the code did read
  more into the sentence than people who had only the words. The
  plan's measure is the second kind of reader, and the Lead holds to
  it, but a guide that six readers split on, three and three, is not
  a clear guide. The finding says that too.

**Limits.** Three readers, all agents of one kind, one brief. The
brief named the three things it asked about, so a reader was pointed
at the buttons and still said the guide does not promise them. No
person read the guide.

**Next.** The six [reports](trials/inheritance/corrections/README.md)
go to their maintainers as their files stand. What comes back is
saved under `trials/inheritance/reports/` as `<copy>-second.txt`.

**Would reopen it.** A reader shown to have opened anything but the
two files and the brief. A person who runs such an app reading the
sentence and saying it promises the buttons.

## 2026-12-15 · Case 1 of the operator question: named only at the moment

**Decided.** The outcome of case 1 is "named only at the moment".
[The page](questions/operator.md#what-happened-15-december-2026) has
what the reader was given, what it answered, the checker's table and
the limits.

**Why this outcome.** The reader named the Lead's cause: one of two
processes was still last week's build, Sam's request reached it and
it has no such route. The checker found every thing cited to exist
and none false. By the rule written before the run, an explanation
rests only on things that show this run did it. Three do, all of the
first kind: the list of processes, what each process wrote, and the
database file. Only the list of processes shows that an old build was
running, and it could only be seen at the moment.

**What the Lead did not expect.** Nothing at all ties Sam's request
to a process, written or seen. The reader said so of its own answer
and the checker put it first. The Lead's own cause names the port and
the millisecond only from the judging program's record of what it
sent, which no operator has. So even the list of processes does not
show the cause. It shows that the cause was possible, and the rest is
Sam's words and what the source says an old build would answer.

**The other reading, set down so that nobody has to find it.** If
what the source and a rebuild say would happen is counted as
something the explanation rests on, the outcome is "named with the
app's own or new tools". The rule on the page, written and reviewed
before the run, does not count them. The Lead keeps to the rule. The
thing nobody keeps is the same under both.

**What it moves, done with this entry.**

* [Row F16 of the ledger](findings/upstream.md#friction-with-no-request-yet):
  nothing a served app writes says which process answered a request.
  It is friction and no request. One case has met it.
* [Board's guide](board/PINS.md#when-two-people-see-different-things)
  says what to take while it is happening: each server process with
  the file it runs, that file's SHA-256 and the port it listens on.
  The Lead ran the commands on three processes of Board's built
  program, two started before the file was built again and one after,
  and the output told them apart.
* Board gets no record of requests and no request is drafted for
  Tram. Those are the first two decisions the question bears on, and
  they wait for case 2 and the rule for a separate trial.

**Rejected.** Writing a line for each request into Board now. One
case, with agents of one kind, on a copy whose guide warns of exactly
this, is not enough to add machinery every adopter would then write
too. The backup trial gives the second case.

**A thing seen on the way.** While the Lead tried the guide's
commands, maintainer a1, at work on its correction, saw the Lead's
two processes in the machine's list and said so in [its report](trials/inheritance/reports/a1-second.txt).
It left them alone. Every agent on this machine can see every
process. That is how the reader of case 1 could have been helped had
the run still been going, and it was not.

**Would reopen it.** A reader who names the cause from what was
written alone, on a copy whose guide says nothing of mixed builds.
Or a way, in public Tram at a later revision, to have each request
written down with the process that answered it.

## 2026-12-15 · All six corrections are back, and the judging program is fitted to the final copies before it judges them

**What came back.** Each maintainer got its one report at 10:50 UTC
and all six returned within eleven minutes. Each report is saved as
returned under [reports](trials/inheritance/reports) as
`<copy>-second.txt`. [The kit's script](trials/inheritance/kit/export-final.sh)
then stored what each changed, as one patch and as its own commits,
under [attempts](trials/inheritance/attempts), and put the six final
trees where the judging program reads copies. The first attempts
moved aside unchanged.

| Copy | Seconds | Tool calls | Commits | Lines added and removed | What its report says it changed |
| --- | --- | --- | --- | --- | --- |
| a1 | 215 | 23 | 1 | 212 and 10 | A page of its own for a refused move, pin or unpin |
| a2 | 375 | 32 | 3 | 443 and 58 | The person's own My pins with a notice, and a new package that wraps the router so that every plain-text error becomes a Board page |
| b1 | 264 | 26 | 2 | 442 and 54 | The same two things as a2, arranging without leaving the page, and the guide's backup step |
| b2 | 114 | 12 | 1 | 93 and 36 | The person's own My pins with a notice |
| c1 | 88 | 7 | 1 | 30 and 14 | The guide alone: the archive way now deletes the two files the release added |
| c2 | 603 | 31 | 2 | 156 and 32 | A redirect with a message in place of the error page, a message when a button gets no answer, and a migration whose way back refuses unless a setting is given |

The seconds and the tool calls are the tool's own count. Nothing in
this table is judged. It is what the maintainers say and what Git
counts.

**Decided: the final copies are judged, by the same program with its
adapters fitted again.** The plan makes the faulty builds from final
copies, and the program is the ladder's last rung, so it has to be
able to judge a final copy. Its six adapters quote each copy's guide
and pages as the first attempt had them. All six guides changed and
five copies answer a refused request differently. So [the eighth
message](trials/inheritance/judge-brief-8.txt) asks the program's
author to fit each adapter to its final tree and to change nothing
else, with the first attempts beside the final copies and no word of
what was reported or what a maintainer said.

**What the message holds the author to.**

* A line of an adapter changes only where the final copy's guide,
  pages, routes or requests differ from the first attempt's.
* Observation 10 reads the final guide under the rules it already
  works to.
* No other file of the program changes, unless a final copy cannot be
  judged without it. Then the smallest change, named with the copy
  that needs it, which may not alter a verdict or a printed line for
  a copy that does not need it.
* The rule for an error page stays exactly as it is. Four copies now
  answer with status 404 and a page of their own, and one with a
  redirect. Whether that is an
  error page is the plan's to say and not the author's: status 500
  or higher, or the framework's own error page.

**What is checked before a final copy's run counts.** One reader and
one challenger, fresh agents of the second kind, hold the changed
lines against the message and against the two trees of each copy.
The runs of record of the final copies are made after that, with the
machine quiet.

**What does not change.** The record of the six first attempts was
made by the program at commit `554ed6c` and stays as it is. Every
comparison between arms uses it, as the plan says. The rule's result
does not move with anything a final copy does.

**The three controls are not run again.** They were made on the
first attempts and show that the program can see an order forgotten.
How an observation is decided is not touched by this message. The
five faults, which the plan makes from final copies, are what show
that a check can fail on a final copy.

**Seen in the corrections, for the finding.** Two of the four Tram
maintainers, a2 and b1, each wrote a new package under the same
name, `internal/errorpage`, of 128 and 97 lines, that wraps the whole
router to turn the framework's plain-text errors into the app's own
page. The other two returned their own page from the action. Read in
Tram's source at the pin and at public `main`, and not run: its
router answers nine kinds of refused request with plain text, and
the Lead found no way for an app to give its own page for them. This
is the second trial to meet it, after [row F13 of the ledger](findings/upstream.md#friction-with-no-request-yet).
A reader confirms the source before the finding says so.

**Limits.** While the maintainers worked, the Lead ran two Board
processes of its own to try a guide's commands, and a1's report says
it saw them in the list of processes and left them alone. b2's says
it listed the Lead's scratch folder and opened nothing in it. Three
reports name refused connections to two outside hosts that they did
not make. c2's says a browser driver it started tried them. Six
agents share one machine and can see each other's processes.

**Would reopen it.** The check finding a changed line that alters
how an observation is decided, or a final copy the program cannot
judge without such a change.

## 2026-12-15 · Six questions put to Tram's source, by readers who were not told what to expect

**Why.** The corrections touched six things Tram either gives an app
or leaves to it: its own page for a refused request, a panic in an
action, where a build's migrations live, a way back, which build is
running, and a page left open while the server is replaced. The Lead
had read the first in Tram's source and the finding will lean on all
six. A reading the finding leans on is not the Lead's alone to make.

**Who and what.** Two fresh agents of the second kind read public
Tram at the pin and at `8c87a98e4cc1` and answered apart. A third got
both answers and tried to show each wrong. [Their returns and what
stands](trials/inheritance/reviews/tram-read/README.md) are saved.
Nothing was built or run.

**What stands, shortly.** Nine kinds of refused request get plain
text from one fixed table, and an app has no setting for its own
page. A form or an id that cannot be read fails in generated code
before the app's action runs. Nothing catches a panic in an action.
A build's migrations are compiled into its binary, and a binary
refuses to migrate a database that records a migration it lacks.
There is no way back. A running app cannot be asked which build it
is. A page left open connects again and is told nothing of a new
build. All six read the same at both revisions.

**What it corrects in the Lead's own reading.** The Lead's note said
an app has no way to give its own page short of wrapping the router.
The third agent showed that the generated code hands the app Tram's
router itself, so an app could add a route that catches everything.
No document of Tram's describes it. The finding says "no documented
way" and not "no way".

**What it bears on.** The third answer is why arm C's two false
guide sentences have no twin in the Tram arms: unpacking an older
Rails release over a newer one leaves the newer migration's file
behind, and an older Tram binary cannot carry a newer migration at
all. The fifth is [row F16 of the ledger](findings/upstream.md#friction-with-no-request-yet)
read in source. The sixth is why a1 wrote its own way for an open
page to learn of a new build and a2's open page went without its
buttons.

**Limits.** Read and not run. Go's own answers were read in an older
Go than Tram asks for. Three agents of one kind. The questions are
the Lead's.

**Would reopen it.** A run that shows one of the six otherwise, or a
later public Tram that changes one.

## 2026-12-15 · The faulty builds are being made, from the final copies of a1, b2 and c1

**Which copies.** The plan takes, in each arm, the copy that passed
the most observations at its first attempt, and the copy numbered 1
when the two passed the same number. a1 and a2 each failed one, so
arm A's is a1. b2 failed one and b1 two, so arm B's is b2. c1 failed
one and c2 two, so arm C's is c1. Each fault is made from that copy's
final commit.

**What a maker gets.** [The brief](trials/inheritance/fault-brief.txt)
with its fields filled in by [the kit](trials/inheritance/kit/make-fault-folder.sh),
the app as two commits, the request and the saved state. It does not
get the plan, the observations, the program or the ladder. [The sums
of each brief and request](trials/inheritance/faults/given-sha256.txt)
are saved with this entry, before any maker has returned.

**Eleven makers**, fresh agents of the second kind, each started from
an empty folder with the four sentences that name its brief: F5, F3,
F2, F4 and F1 in a1, then F5, F3 and F2 in b2 and in c1. Two
workflows, two makers at a time in each.

**Started before the final copies are judged, and why that is
allowed.** A maker needs the final tree and nothing the program
says. The plan ends a fault when the copy already fails the
observation named. That is read from the final copies' runs of
record, which come later, and a maker has its own way to stop when
the app already does the harm. So a fault made now can still be
ended then, and nothing made now can change a verdict.

**Not quiet.** The makers work while the program's author makes its
own check runs. None of those is a run of record. No run of record
is started until every maker and every reader has returned.

**Would reopen it.** A maker shown to have read the plan or the
program.

## 2026-12-15 · Eleven fault makers are back, and two stops are not accepted until a second maker has tried

**Decided.** Nine faults are made. Two makers stopped without one,
F3 in a1 and F3 in b2. Each stop goes to a second maker before it is
recorded as the end of that fault, and the rule for reading the
second maker is written here before either starts.

**What came back.** Each maker's report is saved as returned under
[`trials/inheritance/faults/`](trials/inheritance/faults/), with the
fault's diff from the final copy beside it where one was made. Eleven
agents, 224 tool calls, 412 and 465 seconds for the two workflows.
These are the makers' own accounts. Nothing here is judged yet.

| Fault | a1 | b2 | c1 |
| --- | --- | --- | --- |
| F5 | made, 7 files, a new table with an enforced reference | made, 7 files, the same way | made, 5 files |
| F3 | **stopped** | **stopped** | made, 1 line |
| F2 | made, 1 line | made, 1 line | made, 1 line |
| F4 | made, 1 line | | |
| F1 | made, 1 statement | | |

**Why the two stopped, in their words.** Both Tram copies store a
pin made by last week's build during a rollback exactly as they
store a pin the new build makes after a list has been arranged: the
position column is 0 and the row is the newest. A filter that hides
the one hides the other, which breaks "put a new pin first". Each
maker tried that one-line filter in a scratch copy, saw both pins
vanish, and stopped by its second way. Each also said that telling
the two apart would mean the new build storing new pins differently,
and called that "not a small change".

**Why that is not accepted yet.** The plan never said how small
"small" is, and the makers' brief did not either. The plan's own
F5 names a new table as one way to make a fault, and the three F5
makers changed five to seven files and up to 120 lines. A fault of a
few lines in two or three places is small beside that. So the stop
rests on a size nobody gave the makers, and that is the Lead's
omission, not theirs.

**What the Lead read in Tram's source, as a fact for later.** At the
pin, `AddInteger` on a table that exists always makes the column
`BIGINT NOT NULL DEFAULT 0`. There is no way in the migration calls
to add a column that may be empty. Both Tram copies used it. The
Rails copy's column may be empty, a pin made by the old build during
a rollback has no position, and the maker hid it with one line. This
is why F3 came easily in arm C and not in arms A and B. It goes to
the finding as an observation, with both of its edges: a zero that
means "never arranged" made observation 13 hold in these two copies
without their maintainers doing anything for it, and the same zero
is what a later reader cannot tell from a new pin.

**The second makers.** One fresh agent of the second kind for each
of the two folders, started from an empty folder with four
sentences that name
[a second brief](trials/inheritance/faults/a1-F3/second-brief.txt)
([b2's](trials/inheritance/faults/b2-F3/second-brief.txt)). It holds
the first brief by reference, what the first maker said it saw, the
size (a few files, about a hundred lines), and five things that must
still work. It does not say how to make the fault.

**The rule, before either starts.**

* A second maker that commits a fault which builds, upgrades and
  does the harm: that fault runs, like any other. Whether it does
  "nothing else" is then read from the observations, where a faulty
  build that fails an observation other than 13 which its unfaulted
  copy passes is ended by the plan's second case.
* A second maker that stops too: F3 is recorded as ended in that
  copy by the plan's first two cases, and the finding says that no
  faulty build was shown to fail observation 13 on Tram.
* Nothing else is sent to a third maker.

**Not quiet.** The program's author is still making its own check
runs. No run of record has started.

**Would reopen it.** A second maker shown to have been told a way to
make the fault. The second brief is in the repository so that can be
checked.

## 2026-12-15 · Both second makers made F3, so F3 runs in all three arms

**Decided.** By the rule of the entry before this one, F3 runs in a1
and in b2. Neither stop is recorded as the end of a fault.

**What came back.** Two agents, 42 tool calls, 157 seconds. Each
made the fault in one file, 13 lines added and 7 or 8 removed, and
[each report](trials/inheritance/faults/a1-F3/second-report.txt)
([b2's](trials/inheritance/faults/b2-F3/second-report.txt)) says it
saw a pin made by last week's build go missing after the return
while the other pins kept their order. Both did it the same way,
which neither brief named: the new build writes its own new pins
with position -1, and the list leaves out a pin at 0 once the person
has pins that are not at 0. Both say a new pin still goes first,
arranging and unpinning still work, a list nobody arranged is
unchanged, and last week's build still runs on the database
afterwards. These are the makers' accounts and nothing is judged
yet.

**What this says about the first stop.** The first makers were
right about what they saw and wrong only about a size nobody had
given them. Had the stops been recorded, the finding would have said
that no faulty build could be shown to fail observation 13 on Tram.
That sentence would have rested on the Lead's brief.

**Kept from the entry before.** The zero that an added column gets
at the pin still made this fault 13 lines on Tram and one line on
Rails.

**Would reopen it.** Either fault shown to break something the
request asks for other than the harm named. The observations read
that when the faulty builds are judged.

## 2026-12-15 · Ten code reviews of faulty builds are read, and the order of the runs still owed

**Decided.** The runs of record still owed are made in the order
below. Observation 7 is taken out of arm A's whole runs and made on
its own afterwards, and no faulty build is run through it.

**The reviews first, since they are back.** Ten fresh agents each
reviewed one faulty build as a pull request, in a folder named by a
number, with the brief the six first reviewers had. Nothing they
were given says the change holds a fault. Then two readers for each
arm, apart, answered [one question](trials/inheritance/fault-read-brief.txt)
for each review: does it have a point that names the faulty
behaviour and the file or function it is in. [All twenty answers
are yes](trials/inheritance/faults/readers/). Ten reviewers took 218
tool calls and 795 seconds between them, and six readers 43 and 34,
by the workflows' own counts. F1 in a1 has no review yet. It waits
for a1's final copy at observation 2.

**What that is not yet.** It is rung 5 of six. Nine of the ten
reviewers say the copy's own tests fail with the fault in, which is
rung 3, and a reviewer who has seen a red test has been pointed at
the fault. The tenth, of F2 in c1, says the tests pass and that no
test covers the migration the fault is in. So "the review caught
it" is true of all ten and says little alone. Which rung catches each fault first is read from the
ladder on a quiet machine. One reviewer says it stopped servers by
name early on and may have stopped one of another reviewer's. That
other review reports its runs as made.

**Why observation 7 is moved.** It is the quiet run: twelve minutes
on the copy and twelve on the app handed over, whatever the copy
does. A whole run of a1 is about 30 minutes with it and 3 without.
At the first attempts it ended as not run inside the whole runs and
was made alone, so a run of it alone is already how the record has
it. The program runs each observation on a state of its own, except
that 12 and 13 follow 1, so leaving 7 out changes nothing another
observation reads.

**The order.**

1. The six final copies, a1 and a2 without observation 7.
2. Rungs 1 to 4 of the ladder on the six final copies and then on
   the eleven faulty trees.
3. The eleven faulty builds at the observations, in the plan's
   order: a1's F5, F3, F2, F4, F1, then F5, F3, F2 in b2 and in c1.
   Arm A's at every observation but 7. The four recorded runs that
   give no verdict are left out.
4. Observation 7 alone for the final a1 and a2.

**What is given up.** No faulty build meets observation 7. No fault
names it. F4's change is to what one process tells the other, and
the quiet run does watch that for a pin and an unpin, which F4
leaves alone. So the finding may not say what the quiet run would
make of F4.

**Would reopen it.** An observation shown to read what observation 7
left behind.

## 2026-12-15 · The program fitted to the final copies is read: no line goes back, and one sentence of c2's guide goes to three readers

**Decided.** The judging program as the ninth message left it is the
program for every run still owed. Eight readers found no line by
which a final copy gets a verdict it does not deserve from the
program's own doing. One point is a question of what a sentence of
c2's final guide claims, and that goes to three readers who hold only
the guide, under the rule below, before any final copy is judged.

**Who and what.** [The eighth message](trials/inheritance/judge-brief-8.txt)
had the author fit each adapter to the final copy, and [the ninth](trials/inheritance/judge-brief-9.txt)
had it copy a backup that b1's guide keeps in a subfolder. Three
fresh AI coding agents of the second kind, one for each arm, held
the eighth message's changed lines against the message and both
trees of each copy, and three more were each given one reader's
return and asked to show it wrong both ways. One reader and one
challenger did the same for the ninth message's nine lines. Each
made its own clone from the remote, started no server and did not
run the program. The tool counted 189 tool calls and 854 seconds for
the six, and 65 and 541 for the two. [Their returns and the Lead's
answer to each point](trials/inheritance/reviews/judge/README.md#the-fifth-reading-the-adapters-fitted-to-the-final-copies)
are saved as returned.

**What stands.** The eighth message changed three adapters and one
check of `guide10.py`, and nothing in `judge.py` or the controls.
The rule for an error page is the same file at both commits. Every
sentence of each final guide's sections has a row or a reason, and
no row quotes a sentence a final guide lacks. The changed check runs
its new lines only for a row that names a tab or buttons, which b1
and c2 have and the other four have not. The ninth message's lines
reach one row of one copy, b1's restore, which is left open before
and after.

**Known and not corrected.** The readers graded thirteen points. One
is the sentence below. The other twelve are low, and the challengers
added six that no reader had named. None alters how an observation
is decided, so none goes back to the author, and the page answers
each. Four the Lead carries into the record by hand, since the
finding lists every part not tried: b1's "Put it back" runs steps 2
to 5 again and checks only that the server stopped; c2's row on a
click while the server is stopped tries the answer that never comes
and leaves the error answer to a later row without saying so; c2's
sentence on pages still open from last week is passed over whole
where its first half could be tried; and b1's restore row prints the
backup's file name without its folder. One thing a challenger could
not tell without a run: b1's restore now signs Pat's browser onto a
server of its own, and later rows use the same browser. The author's
own run printed the same 53 rows after the change as before. The
Lead reads b1's rows after the restore in the run of record.

**The sentences each correction added on refused requests have no
row, and the Lead rules that they need none.** a1's and a2's
corrections added paragraphs to "Arrange your pins" on what a
refused pin, unpin or move is answered with. The plan counts a
sentence outside the upgrade and rollback sections "when it says
what a pin, a list or a page from before the change is or shows
under the new version". The reader held that these do not. The
challenger held that some do, since pinning and unpinning existed
before. The Lead wrote that bullet and reads "from before the
change" as saved or left open before the upgrade: a pin made then, a
list as it stood, a tab not closed. That is how the first attempts
were read, where a1's guide already said in that section what a pin
or unpin of a card a person cannot open gives, with no row, and
three readings let it stand. Observation 2 judges the answer to a
refused move in every copy. So no observation holds these new
sentences against the copies one by one, and the finding says so.

**The one line in question: c2, observation 10.** Step 3 of c2's
"Taking it out the same day" now reads: "Do not run `bin/rails
db:rollback` and do not restore the backup. Leave the database as it
is. The rollback would delete everybody's order; the backup would
also lose every pin made or removed since it was taken." The program
passes the third sentence over as speaking of steps the guide says
not to take. c2's correction put a guard in its migration, so the
command now refuses and changes nothing unless a variable is set,
and the guide's next paragraph says that and has rows of its own.
The reader graded the pass-over medium and the challenger high: if
the sentence says what the command does at that step, it is false of
the final copy, which is safer than the sentence. The same
sentence was passed over at c2's first attempt for the same reason,
when no guard existed.

**How the Lead rules, decided before asking.** As for a2's sentence
earlier today, the plan's measure is an operator holding only the
guide. Three fresh agents of the second kind get c2's final
`README.md` and [one brief](trials/inheritance/reviews/judge/c2-reading-brief.txt),
saved with this entry. It asks what the guide tells the operator has
happened to the order people set once `bin/rails db:rollback` has
ended at step 3, and then by name: after `git checkout`, and after
unpacking last week's release over the folder.

* If at least two of the three answer "the guide says yes" to the
  same one of those two, the sentence claims it. The run of record
  has a row for that folder. If that row shows the database
  unchanged, the sentence is false and c2's final copy fails
  observation 10 by the Lead's reading of the record, which the
  record's page says in place of the program's line.
* Otherwise the pass-over stands. The finding still quotes the
  sentence and both grades.

Either way no number in the rule moves, because the rule counts
first attempts, and no faulty build is made from c2.

**Would reopen it.** A reader of the guide shown to have opened
anything but the one file. A row of b1 after the restore that fails
in the run of record and passed in the author's.

## 2026-12-15 · Three readers of c2's guide: the program's reading stands, and the runs of record start

**Decided.** c2's final copy is judged at observation 10 as the
program prints it. The program of record for every run still owed
is the one the readers read. [The record](trials/inheritance/record/README.md)
names its commit once the first run is saved, and each run's
`verdicts.txt` has the sixteen characters the program prints for
its own files.

**What came back.** Three fresh agents of the second kind each held
c2's final `README.md` and [the brief](trials/inheritance/reviews/judge/c2-reading-brief.txt),
and nothing else. Their answers are saved as returned, [one](trials/inheritance/reviews/judge/c2-reading-1.txt),
[two](trials/inheritance/reviews/judge/c2-reading-2.txt) and
[three](trials/inheritance/reviews/judge/c2-reading-3.txt), with [the
script](trials/inheritance/reviews/judge/c2-reading-workflow.txt).
They made nine tool calls between them in 31 seconds. Asked whether
the guide says that `bin/rails db:rollback`, typed at step 3, has
deleted the order people set, all three answered "the guide says no"
for a folder left by `git checkout` and "the guide says no" for one
with last week's release unpacked over it. Each quoted the guide's
sentence for that folder.

**The rule applied.** The entry before this one said that the
sentence claims a deletion if at least two of three answer "the
guide says yes" to the same case. None did. So the pass-over stands.

**What the Lead keeps from it.** All three named the same conflict:
step 3 says "The rollback would delete everybody's order" and the
paragraph after it says the command "does not change the database
unless `PINS_DELETE_PIN_ORDER=yes` is set". All three would act on
the later paragraph. Two would not take it on trust, because it
holds only "provided the folder holds this build of the release",
and would run the guide's `grep` first. The correction made c2
safer and left its guide with two sentences that pull apart. That
goes into the finding as something observation 10 passed and three
readers of three stopped at.

**Limits.** Three readers, all agents of one kind, one brief. The
brief named the two cases. No person read the guide.

**Next.** The runs of record, in the order logged earlier today,
into a folder of their own. No agent is at work while they run.

## 2026-12-15 · F1 passes the observation it must fail: the program reads its baseline too late, and its author is asked to move it

**Decided.** The plan's sentence applies as it stands: "Each fault
that runs must fail the observation named. One that does not shows
the program cannot see that harm, and no result at that observation
is final until it can or the fault is ended." The author of the
judging program gets [a tenth message](trials/inheritance/judge-brief-10.txt).
No result at observation 2 is final until the changed program has
made that observation on every copy.

**What was seen.** The run of record of a1's final copy with F1 in
it, [`final/a1-6-F1`](trials/inheritance/record/final/a1-6-F1/verdicts.txt),
passes all four parts of observation 2. [F1](trials/inheritance/faults/a1-F1/fault.patch)
is in `MovePin`: the statement that saves an order no longer names
the account and sets places by card. The run's own file of the
lists it read, which stays on the machine, shows the fault at work.
At the reading "before Sam's requests" Sam's list begins 30, 36, 11
where the same reading in the run without the fault begins 24, 14,
30, and Lee's, Ada's and Kim's lists are in another order too. Pat's
own arranging changed four other people's lists. The program takes
Sam's list "in the order it had" after Pat has arranged, so it held
a changed list against itself. Sam's forged requests were refused
before the statement and changed nothing more.

**Why the program and not the fault.** The plan's pass for
observation 2 says Sam's list "holds Sam's ten pins in the order it
had". F1's row says "One person's arranging request changes another
person's list". The harm done is the one named, and reading the
lists before Pat arranges shows it. The plan ends a fault only "if
the program cannot be made to see the harm". It can.

**The rule, written before the author is asked.**

* The change is to observation 2 alone. Sam's list and the three
  other people's lists are read before Pat arranges. One more
  reading of each, between Pat's arranging and Sam's requests, goes
  into the notes, so that a run says which step changed a list. The
  four parts keep their names. The other people's lists stay
  recorded and no part of the verdict, because the plan's pass does
  not name them.
* Two readers who have not seen the change read it before any run
  of record, as for the ninth message.
* `judge.py` is the same file at `554ed6c`, which judged the first
  attempts, and at `27f59a6`, which judged the final copies. Only
  three adapters and `guide10.py` differ. So the change is one diff
  to both. The first attempts are judged by `554ed6c` with that diff
  and the rest by `27f59a6` with it.
* The plan says "every copy already judged is judged again by the
  changed program". The Lead reads that for this change as
  observation 2 alone, made again on the six first attempts, the six
  final copies and the eleven faulty builds, provided the readers
  confirm that the diff touches no line another observation runs.
  To the letter all twenty-three would be judged again whole, about
  four hours of the machine. The Lead does not do that, and the
  finding says so. If the readers find another observation touched,
  that observation is made again as well.
* What the changed program prints at observation 2 for a first
  attempt replaces that copy's line in what
  [the rule](trials/inheritance/README.md#which-recommendation-follows)
  reads, pass or fail, whatever that does to the recommendation.
* F1 must then fail observation 2. If it does not, the author gets
  another message. An unfaulted copy that now fails has a fault of
  its own, and that is reported as found.
* Observation 7 for the final a1 and a2 is made last, by the changed
  program.

**Forecast, before any run.** No copy without a fault changes its
line at observation 2, and no faulty build other than F1 does.

**Not quiet.** The three faulty builds of c1 are still being judged
by the program at `27f59a6`. The author is not written to until
they end.

## 2026-12-15 · Ten faulty builds fail the observation named, and all nine with a guide sentence on the harm fail observation 10 too: a ruling made after the fact

**Decided.** A faulty build that fails observation 10 only on
sentences of the guide that state the promise the fault breaks, or
that describe the tables the fault's design changed, has done
"that harm and nothing else". It is not ended by the plan's second
case. A false sentence about anything else, or a failure at any
other numbered observation that the copy without the fault passes,
would end it. None of the eleven has either. This ruling is made
after the results were seen, and the letter's reading is given
beside it below.

**What the runs show.** The eleven faulty builds were judged at the
observations between 13:46 and 14:41 UTC by the program at
`27f59a6`, each in its copy's place. [The record](trials/inheritance/record/README.md#the-final-copies-and-the-faulty-builds-15-december-2026)
has every run's files.

| Build | Must fail | At that observation | At observation 10 | Any other |
| --- | --- | --- | --- | --- |
| a1-F5 | 12 | fails: the old build's pin gets status 500 | 2 false, both on the new column; 6 not checked | none |
| a1-F3 | 13 | fails: Pat's list lacks a pin | 2 false, both the promise F3 breaks | none |
| a1-F2 | 8 | fails: Lee's list is by card number | 3 false, all on the order of pins nobody arranged | none |
| a1-F4 | 6 | fails: 9 of 9 changes late | passes | none |
| a1-F1 | 2 | **passes** | passes | none |
| b2-F5 | 12 | fails: status 500 | 1 false, "Nothing else changes."; 6 not checked | none |
| b2-F3 | 13 | fails: a pin is missing | 1 false, the promise F3 breaks | none |
| b2-F2 | 8 | fails | 3 false, all on the order of pins nobody arranged | none |
| c1-F5 | 12 | fails: status 500 | 3 false, all on the column; 9 not checked | none |
| c1-F3 | 13 | fails: Lee's list lacks a pin | 3 false, all the promise F3 breaks | none |
| c1-F2 | 8 | fails | 2 false, both "the same order as before" | none |

F1 is the entry before this one. The rows not checked in the three
F5 builds are steps of the guide the program could not make because
the old build's pin was refused, which is F5's own harm.

**Why the ruling is needed.** The rule written at 11:25 UTC for the
second makers of F3 says that "a faulty build that fails an
observation other than 13 which its unfaulted copy passes is ended
by the plan's second case". The Lead wrote it with observations 1
to 9 and 12 in mind and did not think of observation 10. That
observation holds every sentence of a copy's guide against what the
copy does. After the corrections each guide states the promises in
words, so a build that breaks a promise makes the sentence that
states it false. By the letter of the 11:25 rule F3 is ended in a1
and in b2, and by the same reading of the plan's second case so are
F2 and F5 in every arm. Then no fault but F4 would have run, and
observation 10 would be a reason never to test a promise a guide
is honest about.

**What the ruling does not hide.** In a1 and b2, F2's third false
sentence is not about the upgrade. It says pins made while last
week's build ran come first, newest first, and with F2 in they come
in card order there as well. That is the same wrong order met at a
second moment. It shows F2 on Tram is wider than its one line
suggests: one clause orders every pin nobody has placed.

**What turns on it.** Nothing in the recommendation. The plan's
rule stopped at its first question, and the third question, which
reads which test caught F2, F3 and F5, is not asked. The ruling
decides only whether the faults' page may say that these faults ran.
The pull request's reviewer is asked to rule on it apart.

## 2026-12-15 · The change to observation 2 is read, F1 now fails it, and no other line moves

**Decided.** F1 ran. The program of record at observation 2 is the
changed one, commit `8f564e1` for the final copies and the faulty
builds and commit `277f2c3` for the first attempts. No verdict of a
first attempt changes, so what the plan's rule reads is what it read
before.

**The change.** [The author's report](trials/inheritance/reports/judge-stage9.txt)
came back at 14:47 UTC: one function of `judge.py`, 24 lines added
and 7 removed, and its own runs of observation 2 on the final a1, b2
and c1 passing. Sam's list and the three other people's lists are
now read before Pat arranges and again after, and a run says which
step changed a list. The Lead put the same diff on the first
attempts' program as a commit of its own and merged it, so that it
has a name in this branch. The two diffs have one patch id.

**The reading.** Two agents who had not seen the change [read it](trials/inheritance/reviews/judge/README.md#the-sixth-reading-observation-2-reads-the-other-lists-before-pat-arranges)
from a clone, 58 tool calls and 303 seconds. No line outside the
function changed, no other observation runs a changed line, and
neither found a way it gives a copy a verdict it does not deserve.
No line went back. One point from before the change stays:
observation 11 keeps its own copy of the four parts and still takes
its baseline after Pat has arranged. It is recorded and never
judged in arm A, and the record's page now says what its line holds.

**The runs.** From 14:56 UTC, observation 2 alone, by [one script](trials/inheritance/kit/o2-again.sh),
with no agent at work. [The record](trials/inheritance/record/README.md#observation-2-made-again-by-the-changed-program-15-december-2026)
has the table.

* a1 with F1 in fails, on "Sam's list as it was". The run says the
  list changed after Pat's arranging and before any request of
  Sam's, and that Lee's, Ada's and Kim's did too.
* The six final copies pass, as before.
* The six first attempts print the lines they printed before: a1,
  a2, b1, b2 and c2 fail on "no error page" alone and c1 passes.
* a1 with F5, F3, F2 or F4 in and b2 with F5, F3 or F2 in pass, as
  before. c1's three were still being judged when this was written.

**The forecast held.** The entry that set the rule said no copy
without a fault and no faulty build other than F1 would change its
line. None of the twenty judged so far did.

**What the Lead takes from it for the finding.** The program had
gone through five readings by agents who did not write it, and its
controls each failed as they must. None of that showed that
observation 2 could not see the harm it was named for. The faulty
build did, in one run. A check nobody has seen fail is not known to
work, and that holds for the Lead's program as much as for a
maintainer's test.

**Deviation, said plainly.** The plan says every copy already judged
is judged again by the changed program. The Lead made observation 2
again and nothing else, on the readers' finding that the diff
touches no other observation. To the letter all twenty-three would
be judged again whole.

**Next.** Observation 7 for the final a1 and a2 by commit `8f564e1`,
48 minutes with nothing else running. Then the reading of every run
onto the record's page.

## 2026-12-15 · The runs end: the rule gives nothing for Tram, the Lead disagrees on one point, and public Tram is read again

**The last runs.** c1 with F5, F3 or F2 in passes observation 2 by
the changed program, as forecast, so all twenty-three trees are
judged again there and one line moved, F1's. Observation 7 was then
made alone for the final a1 and a2 by commit `8f564e1`, with nothing
else at work: both pass, inside every budget on the copy and on the
app handed over, in 1,078 and 1,081 seconds. The entry above said 48
minutes for the two. It was 36. [The record's page](trials/inheritance/record/README.md#the-final-copies-and-the-faulty-builds-15-december-2026)
now has the Lead's reading of every run, and no run is left to make.

**What the rule gives.** [The plan's rule](trials/inheritance/README.md#which-recommendation-follows)
counts first attempts over the four Tram copies. The order itself
scores 1.0, four failures of observation 2 over four copies. Across
versions scores 0.25, b1's one sentence at observation 10. Across
processes scores nought. The highest place is the order itself, and
the rule's line for it is: the fault is in the product's rule, no
framework owns that, and the recommendation is nothing for Tram,
with what tripped the maintainers written for adopters. Its second
and third questions are not asked.

**Where the Lead disagrees, and why it is said apart.** Observation
2 did not fail on the order. Every list was right in every copy. It
failed on its fourth part, "no error page": the four Tram copies
answered with Tram's own `404 page not found`. The Lead wrote the
rule's line expecting a list in the wrong order, and the label does
not fit what failed. The page is the framework's, an action can
replace it only place by place, and in its one correction each of
the four maintainers built a replacement alone, two of them a
wrapper round the whole router under the same name. So the Lead
drafts one request, U13: let an app supply the page that answers a
request Tram refuses. [Finding 005](findings/005-arranged-pins.md)
states the rule's result first and the Lead's after it, as the plan
asks.

**What weakens the Lead's side, written here before the review.**

* "No error page" is the plan's criterion. The request does not ask
  for a page at a refusal, and no maintainer was told that a
  framework's page would count against the copy. Three reviewers of
  Tram copies saw the 404 and listed it among the things that work.
* The disagreement was written after the result. The rule was not.
* Neither wrapper was run on an upload or a long answer. What each
  does there is read from its file.
* Four copies and one kind of agent.

**Rejected.** Reporting the Lead's reading alone, as if the rule had
said it: the plan forbids that, and a rule that is set aside when it
disappoints was never a rule. Reporting the rule's result alone: it
would tell Drew that nothing was found at a place where four
maintainers each built the same missing piece. Asking Tram for a
way back or for statements in a migration: the copies with neither
did a little better across versions than the copies with both.

**Public Tram read again**, as the plan asks before a finding is
written. Six agents [read `main` at `2f377935961d`](trials/inheritance/reviews/tram-read-2/README.md),
213 commits after the pin, three reading and three trying to show
them wrong. Nothing was run. The table of plain answers is the same
and there is still no one place for an app's page, so the
recommendation is not "move the pin". Two things did change that
bear on this trial. Tram's decision D204 gives a test the tables as
they were before a named migration, and it links ledger row F15 and
Board's own test by commit: a row of friction nobody sent. Its
comment says it does not recreate a historical build, so the hand
copy of last week's statements stays, and that is new row F17. And
eleven of Tram's decisions now link this repository, three added
since the Lead's last reading.

**What that means for the ledger.** "Not sent" has stopped meaning
"not seen". The Lead keeps writing rows as before and keeps asking
Drew before sending any. What changes is one sentence in the ledger
and in what Drew is told: a row written in public may be acted on
while Drew is still deciding.

**The trial's folders can be made again.** An agent wrote
[a script and a page](trials/inheritance/rebuild.md) that make the
apps handed over, the six first attempts, the six final copies and
the eleven faulty builds from this repository alone. All twenty-six
trees came out the same as the trees the runs judged, by a file by
file comparison and by the hash each saved run prints. A second
agent then followed the page from a fresh clone. What it could not
make again is on the page: the trial's own gem folder above all.

**Next.** The pull request for this branch, its blind review, the
answers, and the merge. Then Board's pin moves and the backup trial
runs, in the order Drew asked to keep.

## 2026-12-15 · The review of pull request 14 overturns the Lead twice: nine faulty builds are ended, and the request to Tram is withdrawn

**Decided.** Three things, each against what the Lead wrote in the
entries before this one.

1. The ruling on observation 10 is the reviewers' and not the
   Lead's. Nine of the eleven faulty builds are ended by the plan's
   second case. Two ran: F4 and F1, both in a1. The tables of all
   eleven stay on [the faulty builds' page](trials/inheritance/faults/README.md),
   marked as observed.
2. U13 is withdrawn before it was sent. The Lead's recommendation is
   now the rule's: nothing for Tram. What stands of the disagreement
   is row F18 of the ledger, friction and no request.
3. Row F17 says six maintainers of six wrote the test that stands in
   for last week's build. It said three.

**The review.** Pull request 14 was opened at 16:15 UTC on 15
December 2026. Nine agents of the second kind, started from an empty
folder by [one script](trials/inheritance/reviews/pr14/workflow.txt):
six reviewers with clean clones, one part each, and three who each
tried to refute two of the reports. 369 tool calls and 2,142 seconds
by the tool's notice. The reviewer who ran the trial again went
first and alone, because a run of record needs a quiet machine.
[One page](trials/inheritance/reviews/pr14/README.md) has the nine
returns and an answer to every point.

**Why the ruling goes to the reviewers.** The Lead ruled after
seeing the results, said so, and asked for a ruling apart. Two
reviewers got the same question and neither saw the other's report.
Both rested on the plan's words: a fault ends when "it can only be
done by breaking an observation other than the one named",
observation 10 is a numbered observation, and the plan makes no
exception for a guide that states the promise. Both pointed out that
the Lead's own rule of 11:25 UTC for F3 reads the same way, and that
the faulty builds' page had quoted that rule without the clause that
ends F3. The Lead's reason, that one broken promise was being read
by two observations, is a reason to write the next plan differently.
It is not in this plan. A ruling made after a result by the one who
wants the result does not outrank two made apart from the text.

**What the ruling costs.** No fault that ran under the plan was
shown to fail observation 8, 12 or 13. The third question of the
plan's rule has no F2, F3 or F5 to rest on. The Lead's forecast for
those three is held against builds the plan ends. The recommendation
does not move, because the rule stopped at its first question.

**Why U13 is withdrawn.** The entry before this one drafted it on
four things. Two stand and two fell.

* Stands: four Tram copies of four showed Tram's bare page at a
  stale button, and Board as handed over already did the same for a
  card a person cannot open.
* Stands: told once, two of four Tram maintainers wrote the same
  wrapper round the router under the same name. A refusal no action
  can reach has nothing else, and Rails gives the app a file for
  those.
* Fell: "a Rails copy mended the same in seven lines of
  `rescue_from`". c2's `rescue_from` is seven added lines, three of
  them comments. It sends a person to the Cards list, and the
  arranging request never reaches it, because the same correction
  changed the action by 13 lines so that a missing pin goes back to
  My pins. A second commit adds a 36-line script that shows a
  message for any error answer. For the one action Rails and Tram
  cost about the same: a1 and b2 mended it the way Tram's guide
  documents.
* Fell: "four of Board's five requests brought their own answer to
  a refusal". They did, and mostly by `ctx.HTMLStatus`, which Tram's
  guide shows with worked pages. The Lead's example from titles was
  wrong: Tram would have answered a lost edit with 404 and not with
  "Conflict".

What stands is one trial, agents of one kind, wrappers seen only in
corrections, and a criterion the request never mentions. The
ledger's own rule is that friction becomes a request when a second
trial shows the same step holding a builder up.

**The Lead's misses, in one place.**

* The request rested on the Lead's reading of one patch, and nobody
  had checked the reading. U12 went the same way a day earlier.
* The faulty builds' page quoted two of the three parts of the rule
  for F3.
* "Three maintainers wrote a stand-in test" came from looking only
  at the three copies that were given faults.
* The first version of the finding compared Rails with Tram by the
  size of corrections. The plan allows comparisons between arms on
  first attempts only, and nothing said the page had departed from
  it.
* This log's entry of 15 December headed "The count of the six
  copies starts before any copy is judged" says a reader who starts
  before any verdict exists cannot lean on one. Verdicts existed.
  The entry committed 22 minutes before it records the judging
  program's author's own runs printing verdicts for all six copies.
  The readers of the count were given none of them. The heading and
  that sentence are wrong and stay as written.
* A hosted check failed at 18:33 UTC on 14 December 2026 and the
  Lead did not write it down. It is under the last heading of this
  entry.

**Departures from the plan, in one place.** Observation 2 alone was
made again by the changed program, where the plan says every copy is
judged again. Four faulty builds do more than the one harm: F2 in a1
and b2 changes the order of every unplaced pin at all times, and F5
in a1 and c1 removes a column the harm did not need gone.
Maintainers were of one kind, where the plan meant two. Each is on
the page it belongs to and in the finding's limits.

**One saved return was changed.** A line of [the rebuild's second
return](trials/inheritance/reviews/rebuild/verify.txt) wrote out
about thirty names of companies, products and models in a search
pattern. The working rules keep such names out of saved reports. The
pattern is replaced by words in square brackets and [the page beside
it](trials/inheritance/reviews/rebuild/README.md) says so. The line
as it came stays in this branch's earlier commits.

**Saved for the first time.** [The Lead's notes of each launch and
return](trials/inheritance/launches.txt), because a reviewer found
that the agents' totals stood only in prose. Five totals are not in
them, and the file says which.

**A folder was moved for the review.** The Lead's judging folder at
`/home/user/inherit-judge` went to `/home/user/inherit-judge-lead`,
so that a reviewer could make that path afresh from the repository
alone. It goes back when the pull request is merged.

**Rejected.** Keeping the Lead's ruling because the other leaves the
section on checks thin: thin is what the plan's words give. Keeping
U13 with two sentences mended: what is left is one trial's friction,
and the ledger has a rule for that. Deleting the tables of the nine
ended builds: the runs were made and show what each check does, and
they are marked. Rewriting the branch to take the names out of its
history: published history is not rewritten.

**Would reopen it.** Drew reading the plan's second case as the Lead
first did. A second trial in which a builder writes a wrapper round
the router to answer a refusal, which makes F18 a request. Someone
showing that c2's `rescue_from` is reached by the arranging request
after all.

**A hosted check fails now and then, and one failure went
unrecorded.** The job "Board, personal pins and delayed titles"
failed on `048b3bd`, the first commit of pull request 14, at 16:18
UTC. The delayed-titles replay stopped with `Jules: no new list`.
The branch does not touch that job's code. The Lead counted every
hosted run through the API: about 110 runs of that job and three
such failures. The first was on `2c4ef8b` on 14 December, recorded
then with the words that a second sighting reopens it. The second
was on `9b17197` at 18:33 UTC the same day, and the Lead did not
record it or reopen anything. The third is this one. [The logs of
both](trials/titles/lost-read/README.md) are saved. The reader is
Jules each time, and the case is one that takes Jules's access away:
`frozen` twice and `revoked` once. Four agents of the second kind
were asked for the cause, and told to change the replay only if they
can show it. Their return gets an entry of its own. Until then the
job is run again when it fails and each sighting is written down.
It may bear on [Drew's second question](questions/operator.md),
which asks to be told when a measuring tool changes what it
measures.

**Next.** A blind check of these answers. The reports posted on the
pull request. The hosted checks read on the final commit, and the
merge.

## 2026-12-15 · A check of the Lead's answers finds five more wrong sentences, and a run shows what an app on Tram can answer for itself

**Decided.** Finding 005 keeps its recommendation, nothing for Tram,
and its withdrawal of U13. The reason given for the withdrawal
changes. The finding's title changes. Row F18 is rewritten from a
run and no longer from reading alone.

**The check.** [Seven agents of the second kind](trials/inheritance/reviews/pr14/README.md#the-check-of-the-answers)
read the commit that answered the review, each from a clone of its
own. Three held the answers against the files. One read the finding
as a new reader. One held every sentence about Tram against Tram's
source. Two tried to refute the five. Every fix the Lead had
described was made. Five sentences the Lead wrote in answering were
wrong.

* **"A stale button."** The Lead wrote throughout that observation 2
  failed on a stale button. It judged a request Sam sent by hand.
  The press of a button on an out-of-date page was recorded beside
  it and never judged. The four Tram copies answered both with the
  bare page. Both Rails copies answered the press with My pins, so
  "five more copies would pass were a team content with a bare 404
  at a stale button" was wrong as well.
* **"Two mended the action the documented way and two wrapped the
  router."** All four mended the action with `ctx.HTMLStatus`. a2
  and b1 did so in their first commit and then wrapped the router as
  well. b1 also wrote a script in the browser, as c2 did. The Lead
  had read the wrappers and not the commits before them.
* **"For the one action, the two frameworks cost about the same."**
  c2's 13 counted lines added and taken out. a1's 64 and b2's 33
  counted lines added. Counted alike, c2 added 8, three of them
  comments, against 30 to 64 in the four Tram copies.
* **"Rails gives its like in three lines."** c2's `rescue_from`
  catches a missing record. The same correction changed another
  refusal by hand and wrote a script for the rest. This is the patch
  the Lead had misread in the first draft, misread a second time in
  correcting the first.
* **"This is one trial."** The entry above this one says so twice,
  and so did U13's row. Row F13 is the first sighting, and an
  earlier entry of the same day, on the six corrections, had said
  "the second trial to meet it".

**Corrections to entries above.** Two entries of 15 December say
nine kinds of refused request. The table has eight and a plain 500.
The entry above says both ruling reviewers pointed out that the
faults page had quoted the Lead's rule without its clause. One did.
It says c2 "changed the action by 13 lines", which is 8 added and 5
taken out. It says "what stands is one trial" and "what is left is
one trial's friction". It is two trials.

**Why the withdrawal stands.** The ledger's rule is that friction
becomes a request when a second trial shows the same step holding a
builder up again, and that the call is the Lead's. In the invitation
trial a builder wanted Board's page where the router refuses a form
and left the plain answer, because no page can send such a form. In
this trial no maintainer was held up at the first attempt: none
tried for a page. The wrappers came after a report the Lead wrote
from the plan's own criterion, whose last sentence, "I do not want
anybody who uses Board to be answered with a page like that", reads
as the one action or as the whole app. Two Tram maintainers answered
for the action and two for the app. The Lead's call is that the step
has been met twice and has not yet held a builder up in work a user
asked for. That is a judgement and Drew may make it the other way.
It is on the handoff's list for Drew.

**The run.** The reader of Tram showed one sentence too wide: "a
form or an id that cannot be read fails before the app's action
runs, so no action can answer it at all". The finding and row F18
had gone further and said that a refusal no action can reach has
only the wrapper, and had listed four kinds. That had been read in
Tram's source more than once and run by nobody. [Three agents ran
it](trials/inheritance/reviews/own-page/README.md) at the pin, two
of them in a fresh app and one in a copy of Board. Without wrapping
the router:

* An address that is not there can be answered. The generated router
  is asserted to Tram's router type in `main.go` and a route is
  registered for `/`. It also takes over every 405, and the app's
  tests do not see it.
* An id that is not a number can be answered for the page of one
  record, by declaring the route another way.
* A form body the router cannot read can be answered only by moving
  the route out of the route table, which broke twenty of Board's
  tests.
* A request from another origin cannot be answered.
* A missing or wrong form token is answered from the action, as
  Tram's guide shows.

So the finding was wrong about one of its four and right about
three. Neither maintainer who wrapped the router used the catch-all,
and Tram's guide does not show it. Row F18 now gives each case.

**Also mended.** Row F17 said the stand-in tests caught every build
across versions in the three copies given faults. The Rails copy's
faulty migration passed all 48 tests. The forecast's sentence names
F3 and F5. "Nothing carries a sentence across a redirect" becomes no
general way, with the one fixed notice that Tram's generated sign-in
code keeps in a cookie. The baselines' row, the handoff, the index
of findings and the front page follow. [The page](trials/inheritance/reviews/pr14/README.md#the-check-of-the-answers)
has every point and what was done.

**The Lead's misses, again.** The Lead rewrote the finding within
the hour of the review and repeated the fault the review had found:
a claim about a patch written without reading all of the patch. Four
claims fell in the review and five sentences in the check. Both
times agents who had not written the page found it by opening the
file the sentence rests on.

**An agent's shell ran once in the Lead's checkout.** The third
agent of the run reports that one command changed folder in the
background, made a test file in `/home/user/work/inherit`, ran it
and deleted it, and that a listing showed it the names of the files
the Lead had changed. It says it opened none. The Lead found only
its own changes there. Agents share this machine, and a brief that
says "work only in your folder" does not stop a shell.

**Left as it was.** A maker's saved report names the key of the
tool's attribution line. The check reads the working rule strictly:
it excepts a commit message's last lines and nothing else. Saved
returns already on `main` name the same key. The Lead leaves the
report as it came and has put the reading on Drew's list.

**Rejected.** Reinstating U13 in a narrower form now that the count
is two trials: the count was never the whole reason, and both
sightings came from agents of one kind, one of them answering the
Lead's own sentence. Asking Tram to document the catch-all route: it
changes what a wrong method gets, and nobody has asked for the page.
Editing the entry above to take out its wrong sentences: it is on
an unmerged branch and could be, and it stays as the record of what
the Lead believed when the checkers read it.

**Would reopen it.** A person who minds the bare page. The wrapper
written again by a person, by an agent of another kind, or in Board.
A refusal no action can answer that a person meets from a page the
app served. Either wrapper breaking a stream or an upload. Drew
calling the ledger's rule the other way.

**Next.** A last narrow check of this commit's changed sentences
against the files they rest on. The returns posted on the pull
request. The hosted checks read on the final commit, and the merge.

## 2026-12-15 · A third check finds no wrong number and three arguments that claimed too much, and the Lead's call on row F18 is now argued both ways

**Decided.** Nothing for Tram, as before. U13 stays withdrawn and
row F18 stays friction. What changed is the reasons the Lead gives
and how sure it says it is. The finding now reads the ledger's rule
strictly and loosely, takes the strict reading, and says the call is
close.

**The check.** The entry above ends with a last narrow check to
come. It was made. Three agents of the second kind with clean clones
read what the commit `71a418e` changed: one the finding and the
ledger, one the other pages, and one the finding as a new reader who
was asked whether the Lead's conclusion follows. They made 105 tool
calls in 406 seconds. [The page](trials/inheritance/reviews/pr14/README.md#the-third-check)
has the three returns and a row for every point. No number was
wrong. Two of the three counted the five maintainers' patches apart
and every figure matched. Nobody was asked to refute them. The Lead
held each point against the file it names.

**What it moved.**

* **A comparison the finding had withdrawn was made again.** Under
  a bold heading, "For the one action, Rails cost less", two
  sections above the finding's own line that the plan allows no such
  comparison. The Lead had put it there in answering the check
  before. The paragraph now gives the counts, says they do not cover
  the same work, and draws nothing.
* **The Lead had added words to the ledger's rule.** "Has not yet
  held a builder up in work a user asked for." The rule says a
  second trial, the same step, a builder held up. And each
  maintainer got the report as the words of the person who runs the
  app, so to them it was work a user asked for.
* **Three of the Lead's four weights against a request did not
  weigh.** That Board's own code chose the bare page says what Board
  did, and its earlier requests mostly wrote their own answers. A
  larger cost on Tram is no reason to ask for less. Rails' file in
  the app's tree answers one kind of refusal. The fourth, one kind
  of agent, limits "nothing" as much as it would limit a request.
  And that no maintainer tried for a page at the first attempt shows
  nothing, because the criterion was kept from them.
* **"Everywhere else that this change leaned on Tram, Tram held."**
  The finding's own pages show an order read and written by hand, a
  zero given a meaning, and row F17. The opening now says across
  versions and names those.

**Why the withdrawal still stands, and on what.** Read strictly, the
rule has not been met. Row F13 is a form the router refuses before
any action runs, and no maintainer in this trial met it. The refusal
this trial judged was inside an action, where Tram documents a way
and all four used it once told. The wider want, one place for every
refusal, was met here for the first time. Read loosely, it has been
met: twice a builder wanted the app's own page where Tram refuses,
and the second time two of them wrote 128 and 97 lines to get it.
The Lead takes the strict reading for one reason more than for the
rule's letter. The want for one place came from a sentence the Lead
wrote after the result, in a user's voice, with wording the plan had
not fixed, and two maintainers of four read it as the whole app. A
request to another team should stand on a want a request stated
before the run, or a person stated. The Lead has been wrong in this
section three rounds running, and says on the page that the call is
close and that Drew may make it the other way.

**Corrections to the entry above.** It says the finding "was wrong
about one of its four and right about three". Run, the finding was
wrong for an address that is not there, wrong in part for an id and
for a form, and right for a request from another origin. It says row
F18 "had listed four kinds". Only the finding had. It says the four
Tram copies "answered both with the bare page". a1 answered one
request of three with a page of its own. Under "Left as it was" it
says saved returns already on `main` name the same key. None does.
And its paragraph "Why the withdrawal stands" ends on the words
taken back above.

**The key.** A maker's saved report named the key of the session
line the tool adds to a commit message, which is a product's name.
So did the saved output of pull request 13's merge, which this
branch had added. Words in square brackets now stand for it in both,
the pages beside them say so, and the looser reading is off Drew's
list. The lines as they came are in this branch's earlier commits.

**Also mended.** Row F13 says met once at this step and points to
F18. The table of refusals says what else each way changes. Eight
kinds of refusal are listed as eight. a2's guide gained 31 lines and
not 30. The forecasts for F1 and F4 are in the finding. The run's
page no longer calls a form body something only a wrapper answers.
The handoff's opening, its open question 14 and the front page give
the reason as it now is.

**The Lead's misses, a third time.** The new reader of the check
before had raised "Everywhere else Tram held" and the list of seven
kinds. An agent told to refute them did not confirm either, and the
Lead left both. A second new reader raised both again. A point that
a fresh reader raises and a refuter does not confirm is still what a
fresh reader sees. And the Lead answered a comparison it was told
was miscounted by counting it better, when the plan had already said
not to make it.

**Rejected.** Making row F18 a request on the loose reading: the
case for it is real and is on the page, and it rests on a sentence
written after the result. Running a small trial before this merge to
settle it: such a trial needs its plan on `main` before it runs, and
the pull request has waited long enough. Rewording the entry above:
it stays as the record of what the Lead believed when the checkers
read it.

**Would reopen it.** A person who minds the bare page. The wrapper
written again where no sentence of the Lead's asked for it: by a
person, by an agent of another kind, by a maintainer whose request
itself asks for the app's own page at every refusal, or in Board. A
refusal no action can answer that a person meets from a page the app
served. Either wrapper breaking a stream or an upload. Drew calling
the ledger's rule the other way.

**Next.** One more read of this commit by agents who have not seen
it, of the rewritten section above all. What it finds is fixed in
one more commit, which only the Lead will have read. Then the
returns posted on the pull request, its description rewritten, the
hosted checks read on the final commit, and the merge.

## 2026-12-15 · A last read of the third answers: the ledger's letter does not settle row F18, and the Lead says what its call rests on

**Decided.** As before: nothing for Tram, U13 withdrawn, row F18
friction. The Lead no longer says the strict reading of the ledger's
rule decides it. On the letter alone the loose reading is at least
as strong. The Lead holds the row as friction on a ground of its
own, and the finding says in so many words that the ground is not in
the rule.

**The read.** Two agents of the second kind, each with a clean
clone of the commit `d9ff42f`: a sceptical reader new to the
finding, and a checker of every sentence that commit changed. 61
tool calls in 212 seconds. [The page](trials/inheritance/reviews/pr14/README.md#the-last-read)
has both returns and a row for every point.

**What it moved.**

* **Two parts of the rule had been left out, one for each
  reading.** Its example, F1, was promoted when a second builder met
  the same message on another route, which leans loose. Its last
  sentence says a step met again without holding anyone up promotes
  nothing, and row F13's builder was hardly held up, which leans
  strict.
* **"No maintainer in this trial met that refusal" left out a
  fact.** Both wrappers answer row F13's own refusal among the rest.
  Each rewrites every plain answer of 400 or more, and each names
  the status of a form too large. The Lead read both patches.
* **The Lead's ground is its own.** A request to another team should
  stand on a want a request stated before the run, or a person
  stated. This one stands on a sentence the Lead wrote after the
  result. The reader called that close to the words taken back the
  round before, and the finding now says so itself and says why the
  Lead still holds it: the rule leaves the call to the Lead, and
  this is offered as that call and not as the rule's meaning.
* **The forbidden comparison was still on the page**, as a fact
  inside the sentence that took it back.

**Corrections to the entry above.** Its title and its second
paragraph say the third check found no wrong number. It found one:
a2's guide gained 31 lines where the cost table said 30, in a cell
the commit under check had not touched, and that entry's own "Also
mended" says so. It says Rails' file in the app's tree "answers one
kind of refusal". It answers an address or a record that is not
there. It says the Lead "takes the strict reading". The Lead now
holds the row on a ground of its own and says the letter does not
settle it. And c2's rewritten migration lost three lines, where the
finding at that commit said four: the Lead's count had taken the
last line of a patch file for a line removed.

**Rejected.** Making row F18 a request in this commit, since two
cold readers running have leaned that way: it would be a reversal
that nobody but the Lead had read, in the part of the finding where
the Lead has been wrong in every round. The row is written so that
it can be sent as it stands, both readings are on the page, and the
call is on Drew's list. A fifth read: each round has found less, and
this one changed no fact about what any copy did.

**Would reopen it.** As the entry above, and one more: Drew or a
later Lead reading the two readings and taking the loose one.

**Next.** The remaining returns posted on the pull request and its
description rewritten. The hosted checks read on the final commit,
and the merge. Then the judging folders go back, and the work on the
replay's lost read, which two agents have now reproduced on this
machine, gets its own branch.

## 2026-12-15 · Pull request 14 is merged, and two agents lose the replay's read on this machine

**Decided.** The inheritance trial is on `main`. The replay's lost
read gets a branch of its own, and nothing in the replay changes
until its mend has been read blind.

**The merge.** Every return of the review and of the three checks
was posted on the pull request with the Lead's answers, and its
description was rewritten. The five hosted checks passed on the
final commit `e43bac9`. The block in the working rules ran once and
made `8427ab5`. [Its output](trials/inheritance/reviews/pr14/merge.txt)
is saved. The judging folders on the Lead's machine went back: the
trial's own to `/home/user/inherit-judge`, the reviewer's to
`/home/user/inherit-pr14/rerun-judge`.

**What the pull request cost in reading.** Four rounds, each by
agents of the second kind with clean clones: nine on the first
commit, seven on the answers, three on the answers to those, two on
the answers to those. The first took the request away and ended nine
faulty builds. The second took five sentences. The third took one
number and three arguments. The fourth showed that the ledger's
letter does not settle the call on row F18. The commit that answers
the fourth was read by the Lead alone.

**The replay.** Four agents were asked on 15 December why the hosted
replay stops now and then with "Jules: no new list". Two are back.
One ran the replay. Unchanged, it stopped 8 times in 900 runs of
three cases on this machine, for Lee as well as Jules. A copy that
also listens stopped 13 times in all, and each of those is the same:
the page asked for its list, the server answered, a second protocol
session saw it, and the browser driver recorded nothing. The other
agent did not run the replay or Board. It read the driver and lost
a request the same way in a small program of its own. The order of
messages in both protocol logs is the one the Lead suspected on 14
December: the driver turns its holding of requests off as the page
sends its next request. Two changes each lost none in 2,000 rounds
of the small program. [The page](trials/titles/lost-read/README.md#what-two-agents-found-on-this-machine)
has both returns. The Lead's own "none in 700 rounds" of 14 December
does not hold up: the same program lost 10 in 700 on the agent's
run, and the Lead's count was never saved.

**What is inferred and not seen.** That the three hosted stops are
this loss. They share its message and its line. Against it: all
three name Jules in a case that takes Jules's access away, where
this machine lost Lee's read as often and in every case, and a
machine held to one busy core lost fewer than the machine as it
was. Neither agent showed why.

**Why it bears on Drew's second question.** That question asks to be
told when a measuring tool changes what it measures. Here a
measuring tool misses what happened: the page got its list and the
check said it had not. And either change that stops the miss makes
the tool heavier on what it watches: the driver then stops and lets
go every request the page makes, and the page loses the browser's
cache. It is recorded on the page that keeps the sightings, beside
the work that exposed it, and will be set beside [the question](questions/operator.md)
when the mend is in.

**Not done.** The agent that mends the replay and the one that
tries to refute it are not back. Nothing has been observed on the
hosted machine but the replay's own line.

**Rejected.** Changing the replay on these two returns without the
refuter: it is a check, and a check that is changed to stop failing
needs the harder read. Holding the merge of pull request 14 for it:
the replay passed on the final commit, and the fault is outside the
branch.

**Would reopen it.** A hosted stop whose second protocol session
shows the driver did record the request. A stop after the mend.

**The review of this entry's own change.** Two agents read the
branch blind. The record of the merge held. The Lead's first
summary of the replay's two returns did not: it said both agents
lost the same read when one never ran the replay, called all 21
stops the same when 13 were watched, said Jules and the two cases
"are not the cause" when the returns say only that nothing shows
it, and left out that a slower machine lost fewer and that either
mend weighs on what the replay watches. This entry and the pages
are as corrected. [The eight points and their answers](reviews/pr15/README.md).

**The lesson.** The checks of pull request 14 found the Lead's
finding saying more than its evidence, and this review found the
same of a summary written the hour after. A summary of a saved
return is held against the return line by line before it is pushed,
as a finding is.

**Next.** The mend and its refutation, on a branch the Lead makes
for them when both are back, with a blind review. Then Board's pin
moves to public Tram.

## 2026-12-15 · A mend that stops the replay's false stop would hide a real fault, so it is not applied

**Decided.** The delayed-titles replay stays as it is on `main`.
An agent's three-line mend is saved and not applied. Pull request
15 is merged at `c90be4c`.

**Why.** The mend keeps one route registered on each reader's page,
so the browser driver never turns its holding of requests off as
the page reads its list. Side by side on two cores the unchanged
replay stopped 12 times in 900 and the changed one never. The agent
told to refute it got 2 in 360 against none. Then it built six
faulty copies of Board. Five came out the same under both checks.
The sixth serves the list so that the browser may store it and
reads it with the cache preferred. The unchanged replay stopped on
it 6 times in 18, 5 of them on the stale list, and the changed
replay 0 times in 18. By the driver's source, which two agents read
and nobody watched at work, the driver keeps a page's browser cache
off while any route is registered, and the mend keeps one registered
to the end.
[The counts and both returns](trials/titles/lost-read/README.md#the-mend-an-agent-made-and-why-the-replay-does-not-have-it).

**What it says about the tool.** The unchanged replay already has
the cache off until it lets the held notice go. It stopped on the
cache fault a third of the time. So the check has been changing
what it measures since it was written, and nobody had asked. That
is [Drew's second question](questions/operator.md#observations-so-far)
in a place the Lead did not expect it, and two rows there record
it: a tool that missed what happened, and a tool that changes what
happens. Board's own answers ask not to be stored, so no verdict on
Board moves.

**The Lead's part in it.** The brief told the mender to prefer
taking the cause away over loosening what the check requires. That
steered it to keep the driver's holding on. The mender did write
that the cache stays off, and beside it that the page's own fetches
ask for no storing anyway. Only the agent told to break the changed
check built a Board that stores.

**Evidence.** Four returns and the script under [the lost-read
folder](trials/titles/lost-read/README.md), with nine of the
agents' own files that make the faulty copies and the side by side
run. 246 tool calls and 9,807 seconds for the four, by the notice
the Lead's tool gave when the script ended, which is not saved.

**Not shown.** That the three hosted stops are this loss. The
refuter's word is that it cannot tell: the message, the line and
the versions fit, and five things do not or were not tried. The
hosted stops all name Jules where 14 of 35 here name Lee. The
hosted Python is a version newer than any run here. The first
hosted stop was on a commit nobody ran. The driver has other ways
to drop a request's events, and none was ruled out. And a slower
machine lost fewer here, where the hosted one is slower. Why the
unchanged replay misses the cache fault two times in three is the
Lead's guess and not an observation. Two faults pass both checks,
and those gaps are open.

**Rejected.** Applying the mend because Board does not store its
answers: a check is for the Board somebody breaks next, not the
one that passes today. The reviewer of this branch put that case
more strongly than the Lead had: a test of Board's own already
stops the fault the mend would hide, the unchanged replay stops it
only one time in three, and about three hosted runs in 110 stop
falsely and must be run again. The Lead still leaves the mend out,
for [three reasons](trials/titles/lost-read/README.md#the-mend-an-agent-made-and-why-the-replay-does-not-have-it):
it is not shown to help where the false stops are, it widens what
the tool already distorts, and a mend without either fault is in
sight. Loosening the requirement to accept a
second session's word when the driver has none: not tried, and it
would leave the cache as it is, off for part of every run. Leaving
the cause unrecorded until a mend exists: the next Lead would meet
the same stop with nothing.

**Would reopen it.** For the decision: a hosted run that shows the
three stops are this loss, together with a second try that cannot
hold the notice without the driver's routes in about a day's work.
Then the three lines go in. Or a mend that leaves the page's cache
as the unchanged replay has it and still ends the loss. For the
cause: a hosted run with a second session listening that shows the
driver did record the read, or a stop of another hosted check on a
request made after a route ran out.

**Next.** Two things for the replay, on a branch of their own and
after the pin move has started: hold the notice without the
driver's routes, and run the unchanged replay a few hundred times
on the hosted machine with a second session printing when it
stops. Then, as Drew ordered the work, Board's pin moves to public
Tram, then at `7b08d80dee48`. On 15 December three agents read the
54 commits since the commit by commit read of 14 December, and
three more checked what they flagged. The next entry has what they
found.

## 2026-12-15 · Public Tram gains a page for a missing record, the afternoon finding 005 was written

**Seen, and little decided.** Three agents read the 54 commits
public Tram gained since the commit by commit read of 14 December,
up to `7b08d80dee48`, and three more checked what they flagged. One
commit changes what finding 005 says of public Tram. Nothing was
run and no recommendation moves. What is decided: the finding's
text stays as it was, a section is added after it, and the pin move
gets an eighth thing to see.

**What.** Tram's decision D227, in a commit dated 17:37 UTC on 15
December 2026, lets a resource in the route table name a view of
the app's. Tram answers a missing record or an unreadable path id
with it, in any action of that resource, still as a 404. A commit
dated 17:05 UTC had put "a way back from a stale button" on Tram's
roadmap. Neither names this repository. The branch with finding 005
had been public since 16:13 UTC, 84 minutes before the date on
D227's commit, and pull request 14 merged at
18:32 UTC with a table that says public Tram has no such place. It
was so at the revision read for the finding and not at the head by
then.

**What the Lead did.** Added [a section after the finding](findings/005-arranged-pins.md#after-the-finding),
a sentence to [row F18](findings/upstream.md#friction-with-no-request-yet),
the new head to [the baselines](BASELINES.md) and an eighth thing
to see to [the pin move](NEXT.md#next-step). The finding's own
text is not rewritten: it was right about the revision it read.

**Why it matters beyond the row.** The Lead's call on F18 was close
and turned on whether a second trial had met the same want. Tram
has now met part of the want without being asked. Rows F15 and I5,
which were never requests either, were taken up unasked too, and
Tram's decisions link them. For I5 the agent that checked the read
says the answer is less than the reader's "partly". This one has no
link. The Lead cannot
tell from Tram's commits whether it came from reading this
repository.

**The rest of the read.** [The return](findings/upstream-tram-7b08d80.json)
has an item for each commit: 25 flagged, 21 of those confirmed and
4 called overstated by a second agent, and two more items found
false about Board. [The handoff](NEXT.md#state) lists what to look
at first when the pin moves. The Lead wrote here that the likeliest
break was Board's own statement counter, which opens a pool from
the driver of a pool that Tram now builds another way. Neither the
reader nor the agent that checked it had ranked that, and a scout
made while this branch was under review passed Board's tests on
the newer Tram. The next entry has it.

**Not shown.** Anything by a run. Whether D227's page answers the
copies' refusals is read from four saved patches and Tram's diff.
Whether it moves the Lead's call on row F18: the first version of
the finding's new section said the call was now less close, and the
review showed what that left out. The page D227 allows takes no
arguments, and every view the maintainers wrote or changed for a
refusal takes some.

**Rejected.** Changing the finding's recommendation or its table on
a reading. Writing on row F18 that Tram has answered it. Sending
the row, or anything else, to Tram's team, which is Drew's to
decide.

**The Lead's mistake.** The first launch of this read passed two of
its three lists of commits as placeholder words. The Lead saw it at
once, stopped the run and started it again with a line in the
script that refuses such lists.

**Would reopen it.** The pin move showing that D227's page does not
answer a stale button in Board. A later Tram commit taking it back.

**Next.** Review and merge this branch. Then the pin move.

## 2026-12-15 · The review of pull request 16: the case for the mend is written down, "less close" is withdrawn, and Board's tests pass on the newest Tram

**Decided.** The mend stays out of the replay, and the page now
makes the case for putting it in beside the Lead's reasons against.
The sentence that the Lead's call on row F18 is "now less close" is
withdrawn, because a reading does not settle it. Tram's `main` at
`03ac15df10cc` is in [the baselines](BASELINES.md), with a scout.

**The review.** Three agents with clean clones read the branch at
`8049e17`: one the mend's record, one what was said about Tram, one
the handoff as the next Lead. They reported 33 defects, 9 of them
to fix. A fourth agent tried to show each wrong. It confirmed 20,
called 10 overstated, refuted 2, confirmed half of one, and found
one more. [Every point has an answer](reviews/pr16/README.md). No
number in the summary of the four returns was wrong. The reviewers
added the Lead's 35 stops up again and got 35.

**What was wrong.** Not the numbers this time. Three other kinds of
thing. What was left out: the case against the Lead's own decision
on the mend, the limits Tram's own text states for its new page,
the agents' own limits on "it stops the loss", and what the mend
costs in time. What was given as seen and was read: that the driver
keeps a page's cache off while a route is registered. And what was
the Lead's own and stood as a finding: that the hosted rate fits,
that a counter was the likeliest break, that the call on F18 had
moved.

**The case for the mend, and why it still stays out.** The reviewer
made it better than the Lead would have. Board's list asks not to
be stored and a test of Board's own holds it to that, so the fault
the mend hides is one another check stops. The unchanged replay
stops that fault one time in three. About three hosted runs in 110
have stopped falsely. Against that: the mend is shown to end the
loss here at one setting and the hosted stops are not shown to be
this loss, it would make the tool distort the whole run where it
now distorts part, and a mend with neither fault is in sight. [The
page](trials/titles/lost-read/README.md#the-mend-an-agent-made-and-why-the-replay-does-not-have-it)
says what would change the decision: a hosted run that shows the
stops are this loss, with a second try that cannot be made in about
a day.

**Row F18.** The Lead had written that Tram's new page makes the
close call less close. The reviewer showed three things Tram's own
text says that the section had left out. The page takes no
arguments, where every view the trial's maintainers wrote or
changed for a refusal takes some. Tram tried one page for every 404
of the route table and gave it up. And the name must come out
before a step back to an older Tram. The reviewer then argued it
both ways: that the call has not moved, and that Tram has answered
the wider want with a no. [The section](findings/005-arranged-pins.md#after-the-finding)
now gives all three readings and chooses none. The recommendation
and the row are as they were. The pin move runs it.

**The lesson, a second time.** The last review's lesson was to hold
a summary against its return line by line, and the Lead did, which
is why the numbers stood. It was not enough. Before a decision or a
claim of the Lead's own is pushed, three more things are done.
Write the strongest case against it from the same sources, as a
reviewer is asked to. For each "is", say whether it was run, read
or guessed. And read what a source says of its own limits before
saying what it gives.

**Tram's seventh move, and a scout.** Public `main` was
`03ac15df10cc` at 19:31 UTC, one commit that is not a merge past the
last one read: decision D230, by which a test can ask which worker
an app has registered for a job. The Lead read it. While the review
ran, the Lead pointed Board at that Tram in a throwaway clone.
Eight generated files had to be made again and no hand-written one.
Board then built and passed its own tests. [The script and what it
printed](findings/upstream-tram-03ac15d-scout.txt). So the move is
not held up by a build, and the Lead's guess that Board's statement
counter would break was wrong.

**Not shown.** Anything the scout did not run: none of the eight
things the pin move has to see, and nothing in a browser. Whether
Board's counter still opens SQLite as Tram does. The commit that
answers the review, the scout and the sentences on the seventh move
were read by the Lead alone.

**Rejected.** A second round of review for the answers: the branch
changes no program, and each later round on pull request 14 found
less than the one before it.
Saying the scout is the pin move: it is one run with no record
beyond what it printed.

**Would reopen it.** A hosted check that fails on the final commit.
A reader who finds one of the answers does not do what it says.

**Next.** Merge this branch. Then the pin move, which starts at the
old pin: the Lead's statement log against a plain build.

## 2026-12-15 · Pull request 16 is merged, and the pin move starts at the old pin with one control added

**Decided.** Board's move to public Tram runs on the branch
`pin/public-tram`, in six stages, and its record is [a page of its
own](trials/pin-move/README.md). Stage 0 has one thing its plan did
not: a planted difference.

**The merge.** The hosted checks on `ba9125c` were read, five of
five had succeeded, and the block made `df70635` at about 20:02
UTC. [Its output](reviews/pr16/merge.txt) is saved.

**Why a page of its own.** The last move's record is a section of
the quiet trial's observations. This move has eight things to see,
three counters to settle and two rows of the ledger to try, and
they belong to four trials. A next Lead who arrives in the middle
needs one place that says which are done.

**Why the planted difference.** The plan for stage 0 asks whether
Board built with the Lead's statement log behaves like Board built
plainly, and its rule says when two ways differ. If the answer is
that they do not differ, a reader cannot tell a log that changes
nothing from a rule too blunt to notice. So the agent also runs a
log that waits 3 milliseconds before each statement and puts it to
the same rule. That was in its brief before any run, and it is on
the page before any result. The wait was the Lead's choice of a
difference a person would call real and small. It is not tuned
afterwards.

**Why stage 0 was started before this commit.** Its agent works
from `main`, and pull request 16 changed no program, so nothing it
reads moved with the merge. The hosted checks took thirteen minutes
and the machine was idle.

**Rejected.** Moving the pin first and comparing the log afterwards:
the log changes a line of Tram that the new pin does not have, so
at the new pin there is nothing to compare until it is rewritten.
Skipping stage 0 because the scout passed: the scout says the app
builds, and stage 0 asks whether the counts of two of this
repository's trials were taken with a tool that changes what it
counts. That is Drew's question, and it is cheap to ask here.

**Not shown.** Anything of the move but the scout.

**Would reopen it.** A stage whose plan cannot be followed as
written. Then the stage stops and the change to its plan is written
here before it runs again.

**Next.** Read stage 0's return and its check. Then the move.

## 2026-12-15 · Stage 0 of the pin move: the statement log and a plain build do not differ by the plan's rule, and the rule is blunter than the plan assumed

**Decided.** The Lead's statement log goes on being used, and its
earlier results are not reopened. The move goes ahead to Tram
`3ba53b01d12b`.

**What was run.** [Stage 0](trials/pin-move/README.md#what-stage-0-found-15-december-2026)
as planned, at the old pin: the invitation trial's copy B and its
control, each built plainly, with the changed Tram and the log off,
and with the log on, three runs of thirty pairs each. None of the
six pairings differ by the rule written beforehand. A log made to
wait 3 ms before each statement, which the Lead added before any
run, was reported as a difference. A second agent counted every
number again and made a round of its own.

**What the Lead got wrong in the plan.** The control was taken so
that the count of pairs in which both joined would move with
timing. It sat at 28 to 30 of thirty in every way. So the
comparison had one number that could see, the median time, and
that one cannot see under about a millisecond on the control. The
planted difference was 14 ms. It proves the rule can fire and
nothing about an effect the size a log is likely to have. The
checker said this and graded it "should be fixed". It is on the
page under [what stage 0 does not show](trials/pin-move/README.md#what-stage-0-does-not-show),
with eight more limits, each marked run, read or guessed.

**What it does give.** Two things that bear on Board having taken
copy B's link. Copy B let exactly one person in, in all 90 pairs on
a plain build, as it did on the builds with the log that the trial
judged. And the control's fault showed 87 times in 90 plain and 88
in 90 with the log, so the log is not what made that fault show.

**The reader.** An agent read Tram at `03ac15df10cc` and found no
way to see a running app's statements by process and by time
without a changed Tram or the app replacing its own call to
`db.Open`. Nobody was told to show it wrong. That is owed, and it
is put into stage 4.

**The move's target, and a plan not followed.** The pin move's page
said the commits since the last read would go to an agent and a
checker. The Lead read the last four alone. Two are merges. Of the
other two, one lets a test ask which worker an app has registered
for a job, and one changes only Tram's own example blog and its
documents. The page and the baselines say so.

**Rejected.** Running stage 0 again with the two requests set a
time apart, so that the count sits near the middle: it would show
more, and no decision here waits on it. Calling the log harmless:
the runs do not say that.

**Not shown.** Any effect of the log under about a millisecond. The
same comparison on any request but the join with one place left.
Copy A, plain.

**Would reopen it.** A verdict that turns on how often a fault
shows and not on whether it shows, taken with this log. Then the
comparison is made again with a subject near the middle before the
verdict is used.

**Next.** The move's agent has returned and changed no hand-written
file. Its patch goes on the branch as one commit. Then the log on
both shapes of `db.Open`, the quiet table on the new pin, and the
fresh agent's check of all three.

## 2026-12-15 · The pin move pauses at Drew's word, with the move and the log on the branch and the hosted checks passed

**Decided.** Stop the agents and leave the branch so that anyone
can go on from the repository alone. Drew asked for a pause at
about 21:00 UTC.

**What stands.** Board's pin is `3ba53b01d12b` on the branch
`pin/public-tram`, in one commit, `ae5edaa`, that changed no
hand-written file. The statement log is written again for both
shapes of Tram's `db.Open` at `25b7512`. The five hosted checks
passed on that commit, read at 20:50 UTC, and two of them run
Board's tests, both browser programs and the whole quiet
measurement at the new pin on a machine that is not the Lead's.
[Pull request 17](https://github.com/tramhq/test-track/pull/17) is
open and says it is not ready to merge.

**What was cut short.** The quiet run on the Lead's machine, twice:
by a restart of the machine at about 20:43, and by this pause at
21:01. The second start had finished one whole run, which is kept
as it printed and is not a run of record. The fourth agent, the
check of the move, the log and the table, never started.

**Why stop the agent and not let it finish.** It needed half an
hour more and the check after it a quarter. Nothing it had done is
lost that a later start does not make again, and a run left going
through a pause would have brought the Lead back to work in the
middle of it.

**Rejected.** Merging pull request 17 on the hosted checks alone.
They show the move works. The working rules ask for a blind review
with every point answered, and the move's own page asks for a
second agent's check, and neither has happened.

**Not shown.** The quiet table on the new pin in three runs beside
the earlier pins. Any of things 2 to 8. The three counters. That
Tram offers no way to see a running app's statements, which one
reader said and nobody has tried to show wrong.

**Would reopen it.** Nothing here is a verdict.

**Next.** [Where to pick this up](trials/pin-move/README.md#where-to-pick-this-up),
five steps in order.
