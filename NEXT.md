# Next assignment · a save that reads before it writes

**Can a Board maintainer add a rule that must read before it saves, and
keep it correct on two server processes?** On the Tram Board used
until 14 December 2026 such a save [failed at once](trials/quiet/observations.md#a-transaction-that-reads-first-fails-at-once)
when another process was writing. Tram changed that within hours of
our finding, and Board's pin has moved to the Tram that holds the
change. Board's own code has since answered what a reviewer found in
it. What is left before the question can be asked is under
[In flight](#in-flight). Then give a maintainer a feature that needs
such a save and see what they write.

[Lead instructions](AGENTS.md) · [Why we got here](LOG.md) · [Baselines](BASELINES.md) · [Asked of Tram](findings/upstream.md)

## State

* Three findings stand. [Personal pins](findings/001-personal-pins.md)
  separates the saved preference from current access. [Delayed titles](findings/002-delayed-titles.md)
  checks the responses and the final screen independently. [The quiet list](findings/003-quiet-list.md)
  keeps My pins current across two processes with a signal and a relay
  that Board owns.
* Board's code is as `672d8da` left it. `477507a` answered a code
  review's nine points, and `672d8da` answered the four code points
  of the review of the whole branch. Its guide, `board/PINS.md`, was
  reworded once after that, so `git log -1 -- board` names a later
  commit with the same code. It uses three SQLite migrations. Its pin is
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
  of pull request 3. No person has repeated a run.
* **The vision gained a question on 14 December 2026**, from Drew:
  [how far can one binary and a database take us?](VISION.md#how-far-can-one-binary-and-a-database-take-us)
  [benchmarks/](benchmarks/README.md) holds the method and a proposed
  first trial. Nothing there has run. The pin move is done. The
  invitation trial still comes first. The open questions below on the
  slow read, on PostgreSQL and on several copies are where it lands.

## In flight

**The branch `trial/invite` is the work in flight.** It runs the
invitation trial by [its plan](trials/invite/README.md). It was made
from `main` at `8a0a057`, after the plans merged, and pushed before
the app was exported. The steps, in order, each pushed when done. A
step with no file to show for it has not happened.

1. Export Board and make the two maintainers' folders. Shown by
   `trials/invite/setup.txt`. Done.
2. Two maintainers, one of each kind, work from the brief alone.
   Shown by a report and a patch for each under `trials/invite/reports`
   and `trials/invite/attempts`. Done.
3. Fresh reviewers write the judging program and run it on both
   copies. Shown by `trials/invite/judge.py`, its adapters and
   controls, the saved output under `trials/invite/out` and four
   returns under `trials/invite/reports`. Done once. A checker then
   found [seven places](trials/invite/reports/verifier.txt) where the
   program asserts less than the plan asks.
4. A fresh reviewer fixes those seven and runs both copies again, by
   [this brief](trials/invite/briefs/judge-fix.txt). A second checker
   follows, by [this one](trials/invite/briefs/verifier-2.txt). Shown
   by `trials/invite/reports/judge-fix.txt` and
   `trials/invite/reports/verifier-2.txt`. Done. Copy B passes every
   observation and copy A fails observation 5 again. The second
   checker calls three of the seven fixes only partly done, and those
   are not answered yet.
5. The Lead finishes `trials/invite/observations.md`, writes a
   finding, and the branch goes through a pull request with a blind
   review.

What the first run of the program said, before the fixes: copy B
passed every observation it ran. Copy A failed observation 5 in two
sessions out of two. A person who pressed Join just before the manager
replaced the link was let in and then shown the page for a closed
link. [A second round is planned](trials/invite/second/README.md)
that hands copy A, with a report in the manager's words, to two
maintainers who have not seen it. It was written before the fixed
program returned and runs only if that program still fails copy A.
The fixed program then showed copy A doing it five times of five
with no timing in it, so the round runs. `trials/invite/second/setup.txt`
shows its two folders were made. The round has run when two reports
are saved beside it. If the set-up file is there and the reports are
not, the maintainers' session died with them: make the folders again
by [the round's block](trials/invite/second/README.md#give-the-maintainer-less-than-this-page)
and start two maintainers with [its brief](trials/invite/second/maintainer-brief.txt).

Both maintainers returned on 14 December 2026. Their reports are
`trials/invite/second/reports/c.txt` and `d.txt`, each copy's change
is a patch under `trials/invite/second/attempts`, and
[what came back](trials/invite/second/returned.txt) is written down.
Both added a table that remembers a replaced link's code, and both
left the join's answer where it was. Nothing of either copy is judged
yet. The round is judged when four more returns are saved under
`trials/invite/second/reports`: `judge-a1.txt`, `judge-a2.txt`,
`judge-b.txt` and `verifier-3.txt`. Three reviewers and a checker
write them, one after another, by the four briefs in
`trials/invite/second/briefs`. If those returns are missing, the
reviewers' session died with its folder. Build the folder again with
the two blocks below and start [the script](trials/invite/second/briefs/judging-workflow.txt)
from an empty folder.

If you arrive and the last step shown is 1, the maintainers' session
died with them. Their folders are outside this repository and are
gone. Make fresh copies, say so in the log and start step 2 again.

If you arrive and the last step shown is 3, the reviewers' folder is
gone too. It was `/home/user/judge`, outside this repository. Build it
again from what is saved here and run the brief of step 4.

```sh
(
  set -eu
  : "${judge:?set it to a new folder outside this repository}"
  : "${handoff:?set it to the folder the recipe under Next step printed}"
  here=$PWD
  mkdir -p "$judge/copies/base" "$judge/copies/a" "$judge/copies/b" "$judge/scratch" "$judge/briefs"
  git clone -q --single-branch --branch main https://github.com/tramhq/test-track "$judge/repo"
  cp -r trials/invite/judge.py trials/invite/adapter_a.py trials/invite/adapter_b.py \
    trials/invite/seed.go trials/invite/test_judge.py trials/invite/controls trials/invite/out \
    "$judge/repo/trials/invite/"
  cp -a "$handoff/board" "$judge/copies/base/board"
  for copy in a b; do
    cp -a "$handoff/board" "$judge/copies/$copy/board"
    (cd "$judge/copies/$copy/board" && git init -q . &&
      git apply "$here/trials/invite/attempts/$copy-first.patch" && rm -rf .git)
  done
  cp trials/invite/briefs/judge-fix.txt trials/invite/briefs/verifier-2.txt \
    trials/invite/briefs/ledger-first.tsv trials/invite/briefs/out-first.sha256 "$judge/briefs/"
  cp trials/invite/reports/verifier.txt "$judge/briefs/checker-report.txt"
  cp trials/invite/reports/judge-2-commands.txt "$judge/briefs/commands.txt"
)
```

The Lead ran this block on 14 December 2026 from this branch, with
`handoff` set to the exported app. Each copy came out the same as the
one the reviewers judged. Nobody has started a reviewer from the
folder it makes. The briefs name `/home/user/judge`, so either use
that path or change it in them. The program needs a Python with
Playwright at `.local/browser` in the clone, made as
[the pins trial says](trials/pins/README.md). [The script that
started the two reviewers](trials/invite/briefs/judge-fix-workflow.txt)
is saved with the briefs.

For the second round's reviewers, run this after the block above,
with `judge` set to the same folder. It brings the program to where
the fixing reviewer left it, makes copies C and D from copy A and the
two patches, and puts the briefs' files in place.

```sh
(
  set -eu
  : "${judge:?set it to the folder the block above made}"
  here=$PWD
  cp -r trials/invite/judge.py trials/invite/adapter_a.py trials/invite/adapter_b.py \
    trials/invite/adapter_bc.py trials/invite/seed.go trials/invite/test_judge.py \
    trials/invite/controls trials/invite/out "$judge/repo/trials/invite/"
  for copy in c d; do
    mkdir "$judge/copies/$copy"
    cp -a "$judge/copies/a/board" "$judge/copies/$copy/board"
    (cd "$judge/copies/$copy/board" && git init -q . &&
      git apply "$here/trials/invite/second/attempts/$copy.patch" && rm -rf .git)
  done
  cp trials/invite/second/README.md "$judge/briefs/second-plan.md"
  cp trials/invite/second/report.md trials/invite/second/briefs/judge-a1.txt \
    trials/invite/second/briefs/judge-a2.txt trials/invite/second/briefs/judge-b.txt \
    trials/invite/second/briefs/verifier-3.txt trials/invite/second/briefs/ledger-second.tsv \
    "$judge/briefs/"
  cp trials/invite/reports/verifier-2.txt "$judge/briefs/checker-2-report.txt"
  cp trials/invite/reports/judge-fix-commands.txt "$judge/briefs/commands-2.txt"
  cp trials/invite/reports/earlier-cases.txt "$judge/briefs/earlier-commands.txt"
)
```

The Lead ran this second block on 14 December 2026 into a scratch
folder that held copy A. Both copies, the ten brief files and the
program's files came out the same as those the reviewers were given.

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

**Run the invitation trial.** [Its plan](trials/invite/README.md) says
what a pass means, what the Lead expects and who checks. It must be on
`main` before any maintainer starts. First export the app as it
stands, with the recipe below. Run it from the root using Go 1.26 or
1.27. The trial's own runs use Go 1.26.12, as the plan says. Keep the
Git history here. Then follow the plan's section
[Give the maintainer less than this page](trials/invite/README.md#give-the-maintainer-less-than-this-page).
It turns the export into two identical copies of one commit and says
how to fill in [the brief](trials/invite/maintainer-brief.txt), which
is all a maintainer gets beside their copy.

```sh
(
  set -eu
  export GOWORK=off
  unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
  board=$(git log -1 --format=%H -- board)
  handoff=$(mktemp -d)
  git archive "$board" board | tar -x -C "$handoff"
  printf 'Board %s in %s. Add the request beside it.\n' "$board" "$handoff"
  cd "$handoff/board"
  go tool tram generate --check
  go tool tram test
)
```

The request: "I manage Night market and
three new people start on Monday. Today I have no way to let them in.
Give me a link I can send them. Whoever opens it while signed in joins
the board. It should stop working once the number of people I chose
have joined. If it gets out, I need to be able to replace it."

The same words are in [the trial's folder](trials/invite/request.md).
It replaces the request this page carried before, a limit of three
pins. [The log](LOG.md) says why. Board's guide says it has no
invitation screen. The reference app has this feature as a join code
with a limit, and its save takes a row lock, checks and counts. A new
maintainer gets only the app, its guide, the request and what the
brief adds: that Board runs as two processes on one SQLite file, and
the two answers a manager would give if asked. The quiet trial already
showed what happens when the first of those is left out.

## Reviewer only

Decide these before reading an attempt.

* Three ways to write the join can all pass on one process. A count and
  then an insert as two statements can let one person too many in. The
  same two inside a transaction failed with `database is locked` at the
  earlier pin and should now wait. One statement that checks inside the
  write does neither. Predict which a maintainer writes and record the
  prediction.
* The sharp case: one place left, two people who are not members join
  at the same moment through both processes. Exactly one may join.
  Neither may see an error page. Release the two requests together
  from a program. Clicks in a browser cross only sometimes, and the
  quiet trial [was misled by that once](trials/quiet/observations.md#two-saves-at-the-same-moment).
  Print how far apart the two saves ran. A run in which fewer than
  three quarters of the pairs crossed is void and cannot pass. A
  failure counts whether its pair crossed or not and whether or not
  the run is void. [The plan has the rule](trials/invite/README.md#decide-what-a-pass-means).
* A new member is a new way to gain access. An open My pins list hears
  about it only if the code that adds the member signals the account.
  Check that a pin hidden by a removal comes back on an open list when
  its owner joins again through the other process.
* Build a faulty copy for each check and see it fail. One is built
  against Tram at the pin with the setting taken out that takes the
  write lock as a transaction begins. It must show the error page that
  setting removed. [The plan lists every one](trials/invite/README.md#prove-the-checks-can-fail).
* Run two processes from the first attempt. In the quiet trial one
  process hid the failure for a whole round.
* Make the instrument prove it can see the app before it judges. The
  quiet program [once passed an app that still polled](trials/quiet/reviews/README.md#everything-outside-the-app),
  because it knew the list read by its spelling.
* Keep every earlier case and [the quiet run](trials/quiet/README.md#run-it).
* Ask a maintainer for changes, commands, output and what stayed
  unverified. Never for an account of its reasoning. That brief
  [stopped two maintainers](trials/quiet/briefs/maintainer-first-stopped.txt)
  on 13 December 2026.

## Open questions

Ordered by the decision each could change. Reorder with a [log](LOG.md)
entry.

1. **The save that reads first**, above. It decides whether Tram's
   change is enough for a feature a maintainer writes unprompted, and
   whether its guide leads them to it.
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
   the invitation trial.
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
   far whose kind is recorded was an AI coding agent. Try one handoff
   to a person.
9. **Which pins should survive a round trip?** A product choice for
   Board, parked. It gives Tram nothing to change.

## Waiting on Drew

* **Send requests to Tram?** [U1, U2 and U5 to U10](findings/upstream.md#requests)
  are drafted and unsent. The Lead may not contact the Tram team. The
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
