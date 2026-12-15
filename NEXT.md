# Next assignment · The inheritance trial runs, then Board's pin moves

**Board has the invite link.** Pull request 11 put one maintainer's
link from the invitation trial into Board, with the fixes two reviews
asked for. [Finding 004](findings/004-invite-link.md) says what the
trial showed: a join that reads before it writes no longer ends in an
error page on two processes, and the one fault found was an app's
own. Three pieces of work follow. [The inheritance trial](trials/inheritance/README.md)
answers a question from Drew and hands Board, as it now is, to
maintainers who have not seen it. Board's pin moves to public Tram,
which was 143 commits ahead, 73 of them not merges, when the Lead
counted late on 14 December 2026. Then [the backup trial](trials/backup/README.md) runs on the
new pin. [In flight](#in-flight) says where the first stands and
[Next step](#next-step) has the other two. Drew has since asked a
second question, what the next operator can find out when two people
meet one change differently. It adds no trial. [Its page](questions/operator.md)
names two cases, one from the inheritance trial and one from the
backup trial, and what the pin move settles about Board's statement
counters.

[Lead instructions](AGENTS.md) · [Why we got here](LOG.md) · [Baselines](BASELINES.md) · [Asked of Tram](findings/upstream.md)

## State

* **A direction for later, added to the vision on 14 December 2026:**
  Board as a demonstration people can visit. Drew required nothing
  for it today. [Later: a public demonstration](#later-a-public-demonstration)
  has the Lead's reading.
* Four findings stand. [Personal pins](findings/001-personal-pins.md)
  separates the saved preference from current access. [Delayed titles](findings/002-delayed-titles.md)
  checks the responses and the final screen independently. [The quiet list](findings/003-quiet-list.md)
  keeps My pins current across two processes with a signal and a relay
  that Board owns. [The invite link](findings/004-invite-link.md)
  shows a join that reads first no longer failing on Tram's
  transaction, and two agents each changing code another agent wrote
  to answer a user's report.
* **The invitation trial ran on 14 December 2026 and Board took copy
  B's link from it.** Four copies of Board exist as patches under
  `trials/invite`. Copy A and copy B are two maintainers' first
  attempts. Copies C and D are copy A after two more maintainers
  changed it to answer a report. Copy B passes every observation and
  is the only one whose join leans on Tram's change. Built without it,
  copy B still kept its limit, in 90 pairs of 90 with one place left,
  and showed one of the two an error page in 87 of them. Copy A can
  tell a person it has let in that the link does not work. Copies C
  and D answer that with a table of replaced codes and pass R1 to R4
  of the second round, measured on a link replaced after their change.
  Copy C's pass of R1 rests on [the Lead's reading of one sentence](trials/invite/observations.md#what-the-reviewers-found)
  that copy C shows. [What was observed](trials/invite/observations.md),
  with every session's output and the judging program. [One page](trials/invite/rebuild.md)
  builds the folders again.
* **The ledger for Tram gained one request and five smaller rows.**
  [U11](findings/upstream.md#requests): a route with a form cannot
  have its table's name, and two builders met that. U4 is now seen
  from a feature a maintainer wrote unprompted. Four rows of friction,
  F9 to F12, and one row read in source, I5, are in the same page. A
  second request, U12, was drafted and withdrawn after the review of
  pull request 7, because three things it rested on were false.
  Nothing was sent.
* **Board has an invite link, from pull request 11.** A manager makes
  one link for a board, for a number of people, and can replace it.
  It is copy B's link with [fourteen decisions of a code review](trials/invite/reviews/code/README.md)
  and [nine of the pull request's review](trials/invite/reviews/pr11/README.md)
  built in. Board's guide, `board/PINS.md`, says what it promises and
  what it leaves open. Two more migrations carry it, and the second
  is an upgrade with saved rows to keep.
* Board's pins, titles and quiet list are as `672d8da` left them.
  `477507a` answered a code review's nine points, and `672d8da`
  answered the four code points of the review of the whole branch.
  Board uses five SQLite migrations. Its pin is
  public Tram `7ecde694adb9` from the branch `pin/tram-head` on. An
  open My pins page waits on a WebSocket and reads again under its own
  login. A quiet tab costs 1 list read a minute
  where it cost 19. An edit through the other process shows in about
  two seconds, 2.07 s at worst. [The same numbers](trials/quiet/observations.md#board-on-the-new-pin)
  came out on the new pin. Keep the [rollback check](trials/titles/README.md#repeat-the-rollback).
* Board carries about 570 lines and one table only because of what Tram
  leaves out. [Requests U5 to U8](findings/upstream.md#requests) say
  what would let Board delete them. None has been sent. U10 is new: a
  visitor who closes a tab mid-request is logged as a server error.
* **Tram answered two requests that nobody sent.** Its team read the
  third finding in this public repository and changed both faults it
  reported, U3 and U4, the same night. Board on its new pin shows
  neither. Both are [verified in the ledger](findings/upstream.md#requests),
  the first rows to run the whole course.
* **Tram moved again after the pin.** Its public `main` was
  `ef08e5aa4c76` when the Lead looked on 14 December 2026, 29 commits
  on. All of this is read and none of it run. It answers part of U9
  with a count of SQL calls for controller tests. Its guide moved from
  `README.md` to `REFERENCE.md`. Its vision now says a team should be
  able to run more copies of the same binary on a shared database, and
  names requests, jobs and uploaded files as what may land on
  different machines. It does not name live updates, which is what
  Board met first. Tram's `app/` folder did not change, so U5 to U8
  and U10 stand as written.
* **Tram moved a third time and answered finding 003 in part.** Its
  public `main` was `f43e7fb85be7` later on 14 December 2026, 54
  commits after the pin. Read and not run. `app/` did change this
  time. A public page can now follow writes made through another
  server, if the app turns that on: the server then checks, about once
  a second, a revision in the shared database for each open public
  stream. Nothing carries a signal between processes, and nothing
  covers a page that belongs to one account. Tram's decision D157
  links finding 003 and keeps its own private list current only
  between tabs of one browser: "An app that needs those other writers
  has a different problem." Board is that app, so Board's relay stays
  and U8 stays open for private pages. [The ledger](findings/upstream.md#requests)
  has each row, and [what was read](findings/upstream-tram-f43e7fb.txt)
  is saved. A pin move to that revision would need Board's test
  wrapper generated again, and Tram rewrote the inside of its stream
  code, so the quiet run has to be seen again before the pin moves.
  That is a branch of its own after the invitation trial.
* **Tram moved a fourth time and answered U10.** Its public `main`
  was `eac4f7b90da0` at midday on 14 December 2026, 75 commits after
  the pin. Read and not run. Decision D164 links the test Test Track
  wrote for U10, by commit. A request its visitor abandoned gets a
  log line of its own, `request canceled on`, when its action returns
  only the cancellation. The response is still a 500.
  Decision D165 lets an app queue a job for one record inside the
  transaction that changed it, which is what I3 was waiting to ask a
  maintainer for. Decisions D166 and D167 set a waiting write against
  page reads on SQLite with one connection, on Tram's own blog.
  [The backup trial](trials/backup/README.md) asks that of Board.
  Nobody sent anything. [The ledger](findings/upstream.md#requests)
  has each row, [what was read](findings/upstream-tram-eac4f7b.txt)
  is saved and [a check of the rows](findings/upstream-tram-eac4f7b-check.txt)
  corrected eight sentences. A pin move now has three things to see
  again on Board:
  the quiet run, the closes of U10 with Board's own `ended` taken
  out, and any log alert that matches the old text.
* Two blind reviewers read the third trial on 14 December 2026. Their
  [reports and the Lead's answers](trials/quiet/reviews/README.md) are
  with the trial. They found defects in the measuring program and nine
  small ones in Board's code. All are fixed, the code ones on the
  branch `pin/tram-head`. A third blind reviewer then read that whole
  branch. It found nothing lost and nothing leaked, and seven low
  points. [All seven are answered](trials/quiet/reviews/README.md#the-blind-review-of-pull-request-3)
  on the branch.
* Known limits of the quiet list: a change made by SQL with no request
  shows at the one-minute check. A crash between a change and its
  signal waits for that check too. After rows are deleted from
  `pin_signals`, as after a restore, every process must restart. One
  left running notices only while the newest number is still below
  the highest it has read. If it does not notice, it never relays a
  signal numbered at or below that. What a server restart costs with many tabs was counted once,
  with 12 tabs, and is otherwise unknown. Each tab reads the version
  at the moment its socket closes, and nothing spreads those reads.
  The reconnects that follow are spread only when the server is away
  longer than the first waits. Nobody ran several processes on
  PostgreSQL, a balancer, HTTPS or a third process.
* The Lead, both maintainers and the four blind reviewers of pull
  requests 2, 3 and 4 were AI coding agents of one kind. An auditor
  and a verifier of a second kind checked the answers to the review
  of pull request 3. In the invitation trial one maintainer of each
  round, every checker and the reviewer of the earlier cases were of
  the second kind. No person has repeated a run.
* **The vision gained a question on 14 December 2026**, from Drew:
  [how far can one binary and a database take us?](VISION.md#how-far-can-one-binary-and-a-database-take-us)
  [benchmarks/](benchmarks/README.md) holds the method and a proposed
  first trial. Nothing there has run. The open questions below on the
  slow read, on PostgreSQL and on several copies are where it lands.

## In flight

**`handoff/addresses` merged as pull request 9 on 14 December 2026**,
at `877f53e`, by the block in [the Lead's instructions](AGENTS.md#how-a-change-reaches-main).
That was the block's first use on a real pull request. Drew had asked
that commits here carry a no-reply address and that this not rest on
a setting outside the repository. [The rule](AGENTS.md#keep-it-recoverable)
and the check for it are in the working rules. Three rounds of agents
went at them, and [the first](reviews/pr9/README.md), [the second](reviews/pr9/round-2.md)
and [the third](reviews/pr9/round-3.md) each have a page that answers
every point and says what stayed open. Nothing of it is left to do.
**The check fails in a new checkout until it has pinned an address.**
[The arrival commands](AGENTS.md#arriving-with-no-memory) pin it. A
clone does not carry the pin.

**`vision/demonstration` merged as pull request 12 on 14 December
2026.** It added one section to the vision at Drew's word and built
nothing. [Later: a public demonstration](#later-a-public-demonstration)
says what it means for the work.

**`brief/operator` merged as pull request 13 on 15 December 2026, at
`f6e0837`. It holds a second question from Drew and the Lead's plan
for it.** On 14 December 2026 Drew asked whether the next maintainer
can explain why two people using Board met one change differently,
with what an ordinary adopter has, and what becomes of Board's
statement counters on the new pin. [Drew's brief](questions/operator-brief.md)
is saved unchanged and [the Lead's reading and plan](questions/operator.md)
are beside it. Blind readers went over it three times, and [each
point of every round is answered](reviews/pr13/README.md).
It is not a trial and changes no trial's criteria. It takes two
cases. In the inheritance trial, one process on the old version
beside one on the new, run once by that trial's judging program after
the first attempts are judged. In the backup trial, a save that waits
behind a backup, for which [that plan](trials/backup/README.md#recorded-for-another-question-and-never-judged)
now records three more things. Each case goes to a fresh agent with
the users' words, and a second agent checks the answer. The Lead
writes the cause first and puts only its SHA-256 in the log until the
reader has returned, because this repository is public. The pin move
settles what of three counters can go and whether a counted run
behaves like a plain one. The page has the rule for when the Lead
would recommend a separate trial. Every agent it needs is of the
second kind until 20 December 2026. Nothing of the branch is left to
do, and the page says what each piece of work still owes the
question. This trial's plan now [names the run it owes](trials/inheritance/README.md#reviewer-only-decide-what-a-pass-means). What is read so far, not run:
later public Tram counts SQL calls in a test, neither Tram nor Board
has a line that is written for every request, and the Lead's
statement log does not build on public `main` until it is rewritten.
**Case 1 has its outcome, on branch `trial/inheritance`: named only
at the moment.** [The page](questions/operator.md#what-happened-15-december-2026)
has what the reader was given, its answer, the checker's table and
the limits, and [the log](LOG.md) has why. The reader named the
cause, one process still on last week's build. Only a list of
processes taken in that minute shows an old build was running, and
nothing written or seen says which process answered either person.
It moved two things, both done: [row F16 of the ledger](findings/upstream.md#friction-with-no-request-yet)
and [a part of Board's guide](board/PINS.md#when-two-people-see-different-things)
that says what to take while it is happening. Board gets no record
of requests and no request is drafted for Tram until case 2, which
the backup trial makes, has its outcome and [the rule for a separate
trial](questions/operator.md#when-the-lead-would-recommend-a-separate-trial)
is applied. The pin move still owes the question its three
counters.

**`trial/inheritance` holds the run for Drew's question on what
inheriting a feature costs. Part 1 is done and the two early apps
are stored. Pull request 11 merged at `a6de265`, and the six
maintainers' folders were made from it and from the two early apps.**
[The set-up](trials/inheritance/setup.txt) says what each was handed
and how each is started. The folders are on the Lead's machine, under
`/home/user/inherit-desk`, and go when its session does. A
maintainer's finished copy is saved under `trials/inheritance/attempts`
as a patch against the app handed over, with its report under
`reports` and its commands under `logs`. All six are saved. A saved
copy is made again by applying its patch to the app its arm was
handed. **The judging program's first stage is written, and nothing
it printed is a result of record.** An agent who has the plan and
the six copies and nothing a maintainer said wrote it.
[Its brief](trials/inheritance/judge-brief.txt) and [its report](trials/inheritance/reports/judge-stage1.txt)
are saved, [the program](trials/inheritance/judge/judge.py) is under
`trials/inheritance/judge`, and [a script](trials/inheritance/kit/make-judge-folder.sh)
makes its folder, `/home/user/inherit-judge` on the Lead's machine,
again. Stage 1 covers observations 1, 2, 3, 4, 8, 12 and 13 with one
adapter for each copy and a control for each arm. In the author's own
last run every copy passed all seven but observation 2, which five
copies failed on a bare 404 page answered to a request for a card
that is not on the person's list. [The log](LOG.md) settles the
fourteen choices the author made, one of which decides that.
[The second message](trials/inheritance/judge-brief-2.txt) asks for
observations 5, 6, 7, 9, 10 and 11, what the plan records without
judging, and the run that is recorded for Drew's second question. If
you arrive and the program has no observation 5, the second stage did
not come back: make the folder again, copy `trials/inheritance/judge`
into it and give a fresh author both briefs. Two agents have read
the first stage without running it, and [every point is answered](trials/inheritance/reviews/judge/README.md).
[A third message](trials/inheritance/judge-brief-3.txt) gives the
author thirty corrections, and the plan now says [how a guide is read](trials/inheritance/README.md#reviewer-only-decide-what-a-pass-means)
when its words cannot be done as written. If the author's report has
no heading "The third message", the corrections were not made: give
them to whoever holds the program. **The second stage and the
thirty corrections are back**, with [the author's report](trials/inheritance/reports/judge-stage2.txt)
and [the small files of its own eleven runs](trials/inheritance/reports/judge-stage2-runs),
none of which is a result. **Four readers and four challengers
have read all of the program** without running it, and [one page](trials/inheritance/reviews/judge/README.md#the-second-reading-all-of-the-program)
answers their 71 points. The plan gained three paragraphs from it:
each way a guide gives is run, a sentence the judge could not check
is not false, and [a request that gets no answer](trials/inheritance/README.md#reviewer-only-decide-what-a-pass-means)
is one of three named things. [A fourth message](trials/inheritance/judge-brief-4.txt)
gave the author 43 corrections. **They are back**, with [the
author's report](trials/inheritance/reports/judge-stage3.txt) and
[the small files of its own eleven runs](trials/inheritance/reports/judge-stage3-runs),
none of which is a result. [The log](LOG.md) rules on the choices
the author made, and one does not stand: a1's sentence about a tab
that reloads once is checked by half. **Three readers and three
challengers have read the changed lines**, and [one page](trials/inheritance/reviews/judge/README.md#the-third-reading-the-lines-changed-for-the-fourth-message)
answers their 49 points. Six would have changed a verdict. The plan
gained four rulings from it, and one of them replaces the Lead's
own wording of observation 9's pass. [A fifth message](trials/inheritance/judge-brief-5.txt)
gives the author 35 corrections. Three more agents then [checked
the Lead's answers and the message against the plan](trials/inheritance/reviews/judge/README.md#a-check-of-the-answers-and-of-the-fifth-message).
One ruling of the Lead's was withdrawn and one item corrected, and
[an addition](trials/inheritance/judge-brief-5-addition.txt) with
items 36 to 41 went to the author while it worked. **All 41 are
back**, with [the author's report](trials/inheritance/reports/judge-stage4.txt)
and [the small files of its own twelve runs](trials/inheritance/reports/judge-stage4-runs),
none of which is a result. [The log](LOG.md) says what the Lead
checked and which of the author's choices it does not yet accept.
**The last reading of the changed lines is back.** Three readers
and three challengers graded 21 points, and [one page](trials/inheritance/reviews/judge/README.md#the-fourth-reading-the-lines-changed-for-the-fifth-message)
answers each. [The log](LOG.md) said the reading stops here, so
only a point by which a copy could get a verdict it does not
deserve is corrected. There are three, and [a sixth message](trials/inheritance/judge-brief-6.txt)
gives them to the author as items 42 to 44: c2's sentence "a new
pin comes first" could never be checked, a fault of the machine
could make a guide's sentence false, and observation 5 could be
passed by losing a request when the two processes list differently.
The rest are known and not corrected, and the finding lists them
from that page. The log also has three rules for how the Lead reads
a run of record, set before any is made. **The three corrections
are back**, with [the author's report](trials/inheritance/reports/judge-stage5.txt)
and [the small files of its four runs](trials/inheritance/reports/judge-stage5-runs),
none of which is a result. The Lead has read every changed line.
**One reader and one challenger have checked them**, and [the
page](trials/inheritance/reviews/judge/README.md#the-check-of-the-three-corrections)
answers their three points. Item 42 is done. Items 43 and 44 each
left one case that the Lead's own reading had missed, and [a
seventh message](trials/inheritance/judge-brief-7.txt) gives the
author both as items 45 and 46, a line or two each. **Both are
back**, with [the author's report](trials/inheritance/reports/judge-stage6.txt)
and [the small files of its three runs](trials/inheritance/reports/judge-stage6-runs).
The change is four lines and the Lead has read them. **One reader
has held them against the seventh message** and found both done.
Its two low points are [answered](trials/inheritance/reviews/judge/README.md#the-two-corrections-of-the-seventh-message)
and not corrected. **The program of record is the one at commit
`554ed6c`**, and nothing of it is read again. [The log](LOG.md) has
four rules for how the Lead reads a run. **The three controls are
made and each fails observation 1 for its reason**, so the copies of
every arm may be judged. [The record](trials/inheritance/record/README.md)
has them. **The six first attempts are judged, and six agents who had
not seen the Lead's reading checked every verdict line against the
raw record.** [Their returns and each answer](trials/inheritance/reviews/record/README.md)
are saved. No fail lacks support and every pass stands.
[The record](trials/inheritance/record/README.md#the-six-first-attempts-15-december-2026)
has every run and what the Lead read. Five copies fail observation 2
on its last part: Sam asks to arrange a card Sam has not pinned,
nothing changes, and the answer is the framework's own 404 page, in
all four Tram copies and in c2. Three copies fail observation 10 on
one sentence of their guide each, b1, c1 and c2. Every other
observation passes in every copy. In arm A observation 7 did not
run at first, through the Lead's own script and not through a copy,
and passed in both copies when run again alone. [The log](LOG.md)
has that, and what the rule gives from these verdicts. One pass was in question, a2's at observation 10, on
a sentence about pages left open. The Lead wrote the rule first,
three readers of a2's guide answered, and the pass stands. [The log](LOG.md)
has it. The two mixed runs are [made and recorded](trials/inheritance/record/README.md#the-two-mixed-runs-15-december-2026).
Each copy's own tests, which the plan asks for in every arm and the
program runs in arm A alone, are run by [the ladder's first four
rungs on each first attempt](trials/inheritance/record/README.md#the-first-four-rungs-of-the-ladder-on-each-first-attempt).
**The six corrections are made.** [One report for each of the six
maintainers](trials/inheritance/corrections/README.md) went out at
10:50 UTC on 15 December 2026 and all six came back. What each said
is under `trials/inheritance/reports/` as `<copy>-second.txt`. [A
script](trials/inheritance/kit/export-final.sh) stored what each
changed under `trials/inheritance/attempts/` as `<copy>-final.patch`
and `<copy>-final-commits`, put the final trees in
`/home/user/inherit-judge/copies` and moved the first attempts to
`/home/user/inherit-judge/copies-first`. [The log](LOG.md) has the
table of what came back. None of it is judged yet.
**Next, in this order.**

1. **The runs with the program at `27f59a6` are made and saved, and
   not yet read onto a page.** That program is the one fitted to the
   final copies. [Readers checked it](trials/inheritance/reviews/judge/README.md#the-fifth-reading-the-adapters-fitted-to-the-final-copies)
   and no line went back. Its runs are in
   `/home/user/inherit-record-final` on the machine that made them,
   and the small files of each are under
   [`trials/inheritance/record/final/`](trials/inheritance/record/README.md#the-final-copies-and-the-faulty-builds-15-december-2026):
   the six final copies without observation 7, rungs 1 to 4 of the
   ladder on all seventeen trees, and the faulty builds at the
   observations. The three faulty builds of c1 were still being
   judged at 14:15 UTC on 15 December 2026 and are saved when they
   end. What the lines say, before the Lead's reading by the four
   rules: every final copy passes every observation judged. The
   copy's own tests catch ten of the eleven faulty builds at rung 3,
   and c1's F2 passes rungs 1 to 4. Of the eight faulty builds
   judged so far, seven fail the observation the plan names. F1
   passes it.
2. **F1 passed observation 2, and the program is changed there
   and read.** [The log](LOG.md) has what was seen and the rule
   written before the program's author was asked: the program read
   Sam's list "in the order it had" after Pat had arranged. [The
   tenth message](trials/inheritance/judge-brief-10.txt) asked for
   that alone, [the author's report](trials/inheritance/reports/judge-stage9.txt)
   is saved, and [two readers](trials/inheritance/reviews/judge/README.md#the-sixth-reading-observation-2-reads-the-other-lists-before-pat-arranges)
   sent no line back. The changed program is commit `8f564e1` for
   the final copies and the faulty builds, and commit `277f2c3` for
   the first attempts: the program that judged them, with the same
   diff.
3. **Observation 2 is being made again, alone,** on the six first
   attempts, the six final copies and the eleven faulty builds, by
   [one script](trials/inheritance/kit/o2-again.sh) started at 14:56
   UTC on 15 December 2026, into `/home/user/inherit-record-o2` and
   `/home/user/inherit-record-first-o2`. Its output is
   `/home/user/inherit-arms/lead-notes/record-o2.out`. So far F1
   fails observation 2 as it must, the six final copies pass it, and
   five first attempts print the lines they printed before. Nothing
   of these runs is saved here yet. The same command then starts the
   phase `finals-7` of `kit/runs-of-record.sh` with commit
   `8f564e1`: observation 7 for the final a1 and a2, 48 minutes with
   nothing else running. On a machine without those folders, run the
   script again: it takes about twenty minutes.
4. **Then the reading and the pages.** Every run is read by the
   four rules, with [`kit/read-run.py`](trials/inheritance/kit/read-run.py)
   for every answer of 400 or more. The record's page gets its
   section on the final copies. [The faults' page](trials/inheritance/faults/README.md)
   gets, for each fault, the first rung that caught it, who built
   that check, its lines and its running time. [A small program](trials/inheritance/kit/test-origin.py)
   says whether a test was in the app as handed over, written in
   this change or added in the correction. One ruling is still to be
   logged before the faults' page is written: the faulty builds of
   F3, F2 and F5 also fail observation 10, on the sentences of the
   guide that state the very promise the fault breaks. The log's
   rule for F3 says a faulty build that fails an observation other
   than the named one is ended. The Lead means to rule that a false
   sentence which says what the named observation says ends
   nothing, to report the letter's reading beside it, and to put
   the ruling to the pull request's reviewer.
5. **Then the finding.** Public Tram's `main` is read once more
   first, from a new anonymous clone, as [the plan](trials/inheritance/README.md#which-recommendation-follows)
   says. It had moved past the revision this repository last read
   when looked at on 15 December 2026. The finding states what the
   rule gives before anything else, and the Lead's own view in a
   paragraph of its own. Then the pull request for this branch, a
   blind review, every point answered, and the merge.

On a machine without those agents the final trees are gone but the
patches are here: apply each `<copy>-final.patch` to the first
attempt made from `<copy>-first.patch`. Without the program's author
a fresh agent can do the eighth message from the eight briefs and
the program. If that cannot be done either, the trial ends at the
first attempts, which every comparison uses anyway, and the finding
says so.
The whole output of the runs is in `/home/user/inherit-record`,
outside the repository, on the machine that made them. On another
machine there is none: make a run again with [the script](trials/inheritance/kit/run-of-record.sh)
as it is on this branch and the program of commit `554ed6c`, with no
agent at work, and read every answer of 400 or more and every
answer with status 0 before writing a verdict down. [A small
program](trials/inheritance/kit/read-run.py) lists them. Check the
disk before a run: each keeps its scratch files under
`/home/user/inherit-judge/work/runs`, and 9 GB were free after
these. [A second script](trials/inheritance/kit/runs-of-record.sh)
makes the controls, the copies, observation 7 alone or the mixed
runs one after another. [Another](trials/inheritance/kit/ladder.sh) climbs rungs 1 to
4 of [the ladder](trials/inheritance/README.md#prove-the-checks-can-fail-and-find-which-check-does)
on one tree. The Lead tried it once on b1 and on c1 without a fault,
where every command ended with status 0, and kept no timing from
that. [The brief](trials/inheritance/fault-brief.txt) for the agent
that makes each faulty build is written and not yet used, and [a
script](trials/inheritance/kit/make-fault-folder.sh) makes that
agent's folder. **Two readings of the six
copies are done before any verdict**, and [one page](trials/inheritance/part-2/README.md)
holds both. Two readers and a matcher for each arm counted what each
maintainer used, adapted, bypassed and disabled and what the next
maintainer inherits, and the readers agree on 0.87 of it. Two more
readers said which points of the six code reviews an observation
should bear out: five of 26, all at observation 10. Still owed to
that page: the time each added test takes, from a run on a quiet
machine. **Seen while the program was written, for [Drew's second
question](questions/operator.md), and written up there** in the
table at its foot and on [the record's page](trials/inheritance/record/README.md#recorded-and-not-judged):
to count the statements of one request, [the program](trials/inheritance/judge/recorded.py)
builds each Tram copy a second time against a changed copy of Tram
that logs every statement, and in the Rails arm it restarts the
server with one setting and reads the framework's own log by the
request's id. On 14 December 2026 Drew
asked where Tram keeps saving work as a feature grows past its first
version, and where the app's team starts maintaining machinery it
expected from the framework. [Drew's brief](trials/inheritance/brief.md)
is saved unchanged and [the Lead's plan](trials/inheritance/README.md)
is beside it, with [the request](trials/inheritance/request.md) a
maintainer will get. The plan is on `main` in its third version, after
two blind reviews and a check of the answers, with [every point answered](trials/inheritance/reviews/README.md).
It first writes down what Tram's source
already settles: a migration step only adds and only goes forward,
the app may run its own SQL at an upgrade through an installer that
runs every time, and Tram tests an older build on upgraded data for
its own sample app and ships no such check to an app. Part 1 lists the mechanisms
Board's team already maintains, read from Board's history. Part 2 is
one more change to personal pins, an order of one's own, made three
times by two maintainers each: in Board as it is, in Board when pins
were its only feature, and in a small Rails app. Each copy is judged
after the change, through an upgrade and after a rollback.
**Part 1 is written up.** Two readers who did not see each other
listed the mechanisms Board's team maintains and a third matched the
lists against the source. [The page](trials/inheritance/machinery.md)
has the 53 that stood, 42 of them on `main`, and the readers named
the same 49. Tram at the pin offers two of the 42 whole, part of 17
and nothing for 23. **The plan's rule was tested twice on made-up
results and amended after each test**, before any maintainer started.
[Each point of the first test](trials/inheritance/reviews/README.md#the-test-of-the-rule)
and [of the second](trials/inheritance/reviews/README.md#the-second-test-of-the-rule)
has its answer. A third agent then checked whether each reading the
second test found open was closed. Seven of nine were, and [what it
found is answered](trials/inheritance/reviews/README.md#the-narrow-check-of-the-second-set-of-amendments).
The testing of the rule ends there. **The two early apps of Part 2 are built,
checked and stored.** [Their page](trials/inheritance/arms/README.md)
says how each was made, what a second agent saw, and the two places
where the Lead departed from the plan's wording.
Arm A is Board from `main` at `a6de265`, which has the invite
link. [The kit](trials/inheritance/kit/make-desk.sh) makes each
maintainer's folder and [fills in each brief](trials/inheritance/kit/brief.py).
The judging program is written after the copies are finished, by an
agent who gets the plan and the copies and nothing the maintainers
said. Drew asked that the three steps under
[Next step](#next-step) keep moving, so this comes beside them.

**For step 2, `main` holds [what three agents read](findings/upstream-tram-9c17d6c.json)
in the 61 commits, merges left out, that public Tram gained from the
pin to `9c17d6c287c3`.** Counted the same way, Tram's `main` held 12
more at `8c87a98e4cc1` late on 14 December 2026, and nobody has read
those. An earlier
version of this page set a count that included merges against the 61
and called about 72 unread, which was wrong. [The script](findings/upstream-tram-9c17d6c-workflow.txt)
says how. A fresh agent then tried to refute each claim of each
reader against Tram's diff. Of 32 claims, 25 were confirmed and 7
were called overstated, each with a correction in the same file. No
commit was named as missed. Nothing in it has been run on Board, so
it is a checked list of places to look when the pin moves.

**Agents of the first kind cannot be started until 20 December
2026.** The allowance for the week ran out on 14 December, in the
middle of three pieces of work. Agents of the second kind still
start. The Lead's own session is of the first kind and may stop for
the same reason. [The log](LOG.md) has what was cut short and where
each piece is saved.

**`trial/invite` merged as pull request 7 on 14 December 2026**, at
`c53c960`, a merge commit made in a checkout. It holds the whole
invitation trial. The review's reports and the Lead's answers are in
comments on the pull request and on [the page on its review](trials/invite/reviews/pr7/README.md).
Everything the trial's agents worked in was outside this repository.
[One page](trials/invite/rebuild.md) makes it again. GitHub removed
the branch from the remote when the merge was pushed.

**`board/invite` merged as pull request 11 on 14 December 2026**, at
`a6de265`. It put copy B's link into Board with a code review of it
by two agents, [the Lead's fourteen decisions on that review](trials/invite/reviews/code/README.md)
and a build of all fourteen. Three more agents then reviewed the pull
request. [The Lead's nine decisions on their points](trials/invite/reviews/pr11/README.md)
were built, and a second agent checked that build in a clone of its
own. A last small build, two tests and four guide corrections, was
checked by the Lead alone. [The quiet run](trials/quiet/README.md#run-it)
and the older replays passed on the final code. Nothing of it is left
to do.

**`plan/next-trials` merged as pull request 5 on 14 December 2026.**
It held the plans for the next two trials, written before either
exists: [invite people with a link](trials/invite/README.md) and
[back up Board while people work](trials/backup/README.md). A blind
reviewer read both, and [each of its 20 points is answered](trials/invite/reviews/README.md).
An agent then tried to follow the plans as a Lead with no memory
would, and [its ten gaps are answered too](trials/invite/reviews/README.md#a-second-check-by-an-agent-with-no-memory).
The backup trial has not started and has no branch.

**`pin/tram-head` merged as pull request 3 on 14 December 2026.** It
did three jobs, each with a code commit of its own, so that a changed
number can be traced to one of them. Nothing of it is left to do.

1. **Board's pin moved to Tram `7ecde694adb9`. Done at `2c4ef8b`.**
   Regeneration, two renamed names in
   `board/app/models/pin_signals.go`, one setting in the statement
   counter and one line in `board/.gitattributes` for the new
   generated file. [What was run there](trials/quiet/observations.md#board-on-the-new-pin)
   is recorded: both faults are gone, nothing else moved.
   [`crossed_test.go`](trials/quiet/crossed_test.go) now expects no
   failure through Tram's connections and keeps a control that must
   fail.
2. **The code reviewer's nine points are answered in Board. Done at
   `477507a`.** [What was done and how each was shown](trials/quiet/reviews/README.md#what-was-done-about-the-app-code).
   The reviewer's four tests are in Board's own tests. The quiet run
   and the older replays passed afterwards.
3. **A blind reviewer read the whole branch and its seven points are
   answered. The code at `672d8da`, the record in the commits after
   it.** [The report](trials/quiet/reviews/pr3/report.txt) found
   nothing lost, nothing leaked and no run outside a budget.
   [Every point and its answer](trials/quiet/reviews/README.md#the-blind-review-of-pull-request-3).
   A second agent undid each code change alone in a copy. For three
   the count went back. The fourth removed a clause that decides
   nothing, and the guard beside it now has a test that fails without
   it. The quiet run and the older replays passed afterwards.

The remote also has `trial/invite-plan`. That is the plans branch
under its first name and behind it. It holds nothing else. The Lead's session
could not delete it. GitHub removed `pin/tram-head` from the remote
when its pull request merged.

## Next step

**1. Board took copy B's invite link. Done, in pull request 11.**
The branch `board/invite` started from `main` with [the saved
patch](trials/invite/attempts/b-first.patch) applied in `board/`,
which gives copy B's tree. Two reviews and their fixes followed, and
[In flight](#in-flight) names them. [The log](LOG.md) says why copy B
and not copy D.

**2. Move Board's pin to public Tram.** A branch of its own. Tram's
`main` was `8c87a98e4cc1` when the Lead last looked, late on 14
December 2026, and will have moved. The saved read ends at
`9c17d6c287c3`. Four
things have to be seen again on the new pin: the quiet run, the
closes of request U10 with Board's own `ended` taken out, any log
alert that matches the old text, and the crossed pairs of the invite
link's join. Then try what Tram's D165 offers for [row I3](findings/upstream.md#read-in-trams-source-and-waiting-for-a-run).
On the same branch, [the three statement counters](questions/operator.md#the-pin-move-three-counters)
are settled: what can go, what still copies a setting or needs a
build of its own, and whether a counted run behaves like a plain one.
The page names each run and the rule it is read by. One of them
comes first of all, at the old pin: the comparison of the Lead's
statement log against a plain build. That log changes a line of Tram
which public `main` no longer has, so on the new pin it must be
rewritten or retired, and the page asks for the hours that takes.

**3. Run the backup trial.** [Its plan](trials/backup/README.md) names
the old pin. Change that one line, with a log entry, before any run.
Its program also keeps [three things for Drew's second question](questions/operator.md#case-2-a-save-that-waits-behind-a-backup),
outside its criteria, and makes twelve more short runs to show
whether keeping them changes what is timed. A slow save of its run
then goes to a fresh agent to explain.

## Reviewer only

Decide these before reading a change to Board.

* A trial judges a copy from outside. Name what a code review could
  still find that no observation looked at: a query that reads more
  than its caller may see, a path that skips the signal to an open My
  pins list, a migration that cannot be rolled back.
* Board does not limit how often someone may try an invite code. The
  request did not ask for it and the reference app has it.
* Run two processes from the first check. In the quiet trial one
  process hid the failure for a whole round.
* Make the instrument prove it can see the app before it judges, and
  have a checker build a faulty copy that it passes. The invitation
  trial's program [was wrong twice](findings/README.md#challenge-a-passing-result)
  before it was right.
* Keep every earlier case and [the quiet run](trials/quiet/README.md#run-it).
* Ask a maintainer or reviewer for changes, commands, output and what
  stayed unverified. Never for an account of its reasoning. That brief
  [stopped two maintainers](trials/quiet/briefs/maintainer-first-stopped.txt)
  on 13 December 2026.

## Open questions

Ordered by the decision each could change. Reorder with a [log](LOG.md)
entry.

1. **The save that reads first is answered** for SQLite and two
   processes, by [finding 004](findings/004-invite-link.md). Tram's
   change was enough for a feature a maintainer wrote unprompted. Its
   maintainer reports reading Tram only through `go doc`. No record
   of what it opened is saved. What is left: nobody
   ran it on PostgreSQL, and the one who waits was only timed in
   pairs, never under many writers at once.
2. **What does one slow read do to everyone else on SQLite?** Tram
   keeps SQLite's rollback journal. The Rails that the reference app
   locks turns on write-ahead logging, read in its source and not run.
   In [probes](trials/quiet/observations.md#public-tram-a-few-hours-later)
   on two small Tram apps at `7ecde694adb9`, a read held open for six
   seconds in one process made a save in the other fail after five
   with an error page. Tram's log says a snapshot can hold up a commit
   and that the wait can run out. It gives no size. Tram's guide
   tells an adopter to back up a running database with `VACUUM INTO`,
   which is a long read. Tram's decision log asks for a full
   application comparison before it changes the journal mode. A trial
   that backs up Board while people save would be that comparison.
   [Its plan](trials/backup/README.md) is written and it runs after
   the pin moves.
3. **Does PostgreSQL change any verdict?** Every browser trial ran on
   SQLite. Both maintainers said the relay's numbering could skip a
   signal there. The app tests passed on PostgreSQL 16 and 17 with one
   process. Nobody ran two.
4. **Does the relay hold with three processes, a balancer and HTTPS?**
   Each process was reached on its own port. [Compare one copy with
   several](benchmarks/README.md#start-with-my-pins) after the PostgreSQL
   check above. How much more work can they finish at the same standard
   of service? What does Board have to own?
5. **What can an adopter pin?** Every upgrade so far moved between
   untagged Tram commits made hours apart. One of them renamed
   generated names, and that one rename stopped Board's build twice,
   the second time under code a maintainer wrote on the old pin after
   the rename was public. Repeat the saved-state upgrade when Tram
   publishes a release candidate.
6. **Does Board run on MySQL?** Not yet, by reading. Tram's vision
   makes first-class MySQL a long-term commitment and its decision D147
   says "Today Tram supports SQLite and PostgreSQL". At the pin
   `db.Open` refuses any URL that is not PostgreSQL. At `ef08e5aa4c76`
   it answers "MySQL is not yet supported." The reference app ships a
   MySQL configuration. Ask again when Tram opens a MySQL URL.
7. **Can pins move from Fizzy to Board and back?** The vision asks for a
   reversible handoff from Rails with accepted writes intact. Needs a
   machine with Ruby 4.0.10.
8. **Would a person inherit as these agents did?** Every maintainer so
   far whose kind is recorded was an AI coding agent. Two of them have
   now changed code another agent wrote to answer a user's report. Try one
   handoff to a person.
9. **Which pins should survive a round trip?** A product choice for
   Board, parked. It gives Tram nothing to change.
10. **What does a maintainer build to test two processes when the app
    has no harness?** Board has one from the quiet trial and every
    maintainer since has leaned on it. [Row I5](findings/upstream.md#read-in-trams-source-and-waiting-for-a-run)
    says what would test it.
11. **Does Board answer a member at a replaced address?** Answered on
    14 December 2026. Board took copy B's link, and
    [decision 12 of its code review](trials/invite/reviews/code/README.md#what-the-lead-decided)
    keeps the page for a link that does not work and adds where a
    member finds the board. [The review of pull request 11](trials/invite/reviews/pr11/README.md)
    then made that page's words true for a person who used the link
    and was removed.
12. **Should a manager be able to switch a link off?** A board has
    one link and Replace always leaves one that works for at least
    one person. The request did not ask for more, so nothing was
    built, and Board's guide says so. It becomes work when a user
    asks, or when a trial needs a link that is off.
13. **Can the next maintainer say why two people met one change
    differently, with what an ordinary adopter has?** Drew's question
    of 14 December 2026. As read, neither Tram nor Board writes a
    line for every request, or one that names a person, a process or
    a time taken. [The page](questions/operator.md)
    names the two cases that answer it and has the rule for when it
    would become a trial of its own.

## Later: a public demonstration

Drew added [a section to the vision](VISION.md#a-demonstration-people-can-visit)
on 14 December 2026: Board should in time be something a person can
visit, use and inspect, with reproducible comparisons beside it, and
it should show where Tram falls short as plainly as where it does
well. Drew set no requirement to build, deploy or give priority to
any of it today, and left it to the Lead to judge when to come back
to it.

Everything below is the Lead's reading and not Drew's wording.

* **Nothing is started for it now.** That is the Lead's choice, made
  because Drew asked that work in flight go on uninterrupted.
* **It changes one thing in how Board grows.** A feature goes into
  Board because a requirement of [the kinds the vision names](VISION.md#where-the-requirements-come-from)
  or a trial needs it, and never because a demonstration would look
  fuller. Comparisons stay reproducible from public materials and
  invented data, as they already must.
* **When to come back.** No count of features decides it. The vision
  gives a product clone and a feature count no standing, and Drew
  asked for no parity. The Lead comes back to it when three things
  hold. A visitor can do one whole piece of everyday work in Board
  without help, and someone who knows Fizzy says, unprompted, what it
  reminds them of. At least one comparison with a credible
  alternative can be run again by a visitor from what is published
  here. And the record holds losses and ties for Tram beside the
  wins, so the demonstration can show all three.
* **Where that stands on 14 December 2026.** Board has cards on
  boards, personal pins, a pinned list that takes a card's new title
  even when the update arrives late, and a list that keeps itself
  current across two server processes. It has an invite link, from
  pull request 11. Nobody can make a board in it: Board has no page
  for that, and its built program on a fresh database shows none.
  [Finding 001](findings/001-personal-pins.md) set Board beside Fizzy
  once, for one request. [The inheritance trial](trials/inheritance/README.md)
  plans a comparison with a small Rails app built for it, and that
  has not run.
* **What it will need from Drew then.** [The working rules](AGENTS.md#who-decides-what)
  leave these to Drew: deploying a service, spending money or using a
  paid API, and anything about visibility, licensing or a release.
* **A limit to keep.** The vision says to describe behaviour in our
  own words, and Fizzy's code, its name and its look are its owner's
  under its own licence. "Recognize" has to mean that the work a
  person can do is familiar, with nothing of Fizzy's copied. The Lead
  reads the reference's licence at its pinned revision before
  proposing anything public. Nobody has read it for this purpose yet.

## Waiting on Drew

* **Send requests to Tram?** [U1, U2, U5 to U9 and U11](findings/upstream.md#requests)
  are drafted and unsent. Tram answered U10 unasked, as it had U3 and
  U4. The Lead may not contact the Tram team. The
  Tram team reads this public record and acted on U3 and U4 without
  being asked, so sending may add little. It has now read finding 003
  too and kept a private list in its own blog current between tabs of
  one browser only. If Drew wants
  Tram to carry a signal for one account's page between servers, U8
  is the row that would have to be sent, with Board's relay as the
  evidence. U7 concerns what a signed-out
  browser can still receive, so it may belong in Tram's private
  channel. The backup trial may add a request. It would wait here
  like the others.
