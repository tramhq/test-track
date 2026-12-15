# Next assignment · Board's pin is moving to public Tram

**The inheritance trial has run and its finding is written.**
[Finding 005](findings/005-arranged-pins.md) answers Drew's question
on where Tram keeps saving work as a feature grows and where the
app's team starts maintaining what it expected the framework to
give. By the rule fixed before the trial ran, the recommendation is
nothing for Tram, and after a blind review of the pull request that
is the Lead's recommendation too. The Lead had disagreed on one
point and drafted a request, U13. The review took two of its
supports away and it was withdrawn before it was sent. What is left
of it is a row of friction, F18, on a call the Lead says is close
and has put to Drew. All of it merged as pull request 14 on
15 December 2026, at `8427ab5`, and [In flight](#in-flight) says how
it was reviewed. Two pieces of work follow, in the order Drew
asked to keep. Board's pin moves to public Tram, which was 227
commits ahead when it was last looked at, at 19:31 UTC on 15
December 2026. Then
[the backup trial](trials/backup/README.md) runs on the new pin.
[Next step](#next-step) has both. Drew's second question, what the
next operator can find out when two people meet one change
differently, adds no trial. [Its page](questions/operator.md) names
two cases. The first is done, the second comes out of the backup
trial, and the pin move settles what becomes of Board's statement
counters.

[Lead instructions](AGENTS.md) · [Why we got here](LOG.md) · [Baselines](BASELINES.md) · [Asked of Tram](findings/upstream.md)

## State

* **A direction for later, added to the vision on 14 December 2026:**
  Board as a demonstration people can visit. Drew required nothing
  for it today. [Later: a public demonstration](#later-a-public-demonstration)
  has the Lead's reading.
* Five findings stand. [Arranged pins](findings/005-arranged-pins.md)
  is the newest, and merged with pull request 14. It
  recommends nothing for Tram. It also says [where the Lead
  disagreed and what a review left of that](findings/005-arranged-pins.md#where-the-lead-disagreed-and-what-a-review-left-of-it):
  every copy on Tram refused a request with the framework's bare
  page, and two maintainers of four went on to write the same
  wrapper round the router. The four before it:
  [Personal pins](findings/001-personal-pins.md)
  separates the saved preference from current access. [Delayed titles](findings/002-delayed-titles.md)
  checks the responses and the final screen independently. [The quiet list](findings/003-quiet-list.md)
  keeps My pins current across two processes with a signal and a relay
  that Board owns. [The invite link](findings/004-invite-link.md)
  shows a join that reads first no longer failing on Tram's
  transaction, and two agents each changing code another agent wrote
  to answer a user's report.
* **The inheritance trial ran on 14 and 15 December 2026, and no
  run of it is left to make.** Six maintainers who had not seen the
  app added an order of one's own to My pins: two in Board as it is,
  two in Board when pins were its only feature, two in a small Rails
  app. At the first attempt every list was right in every copy, and
  no copy on Tram lost a pin or an order through an upgrade, a
  rollback or a return. Five copies answered a refused request with
  a page the framework ships, which the plan counts as a failure and
  the request never mentions, and three guides held one false
  sentence each. Each maintainer corrected its copy once and all six
  then pass. Eleven faulty builds were made from three corrected
  copies. The copy's own tests caught ten, a code review caught all
  eleven, and one passed the observation named for it until the
  judging program was changed. **By the plan's letter only two of
  the eleven are faults that ran.** Nine also fail the observation
  that holds a guide's sentences against the build, and two
  reviewers ruled, apart, that the plan ends those nine. What they
  did is reported as observed and decides nothing. [The plan](trials/inheritance/README.md),
  [the runs of record](trials/inheritance/record/README.md),
  [the faulty builds](trials/inheritance/faults/README.md),
  [what each maintainer used and wrote](trials/inheritance/part-2/README.md)
  and [what Board's team already maintained](trials/inheritance/machinery.md)
  each have a page. [One page](trials/inheritance/rebuild.md) makes
  the trial's folders again from this repository. Agents showed all
  twenty-six trees come out the same, and a reviewer made two short
  runs from a folder built that way.
* **The ledger gained two rows of friction from it, and a request
  that was withdrawn.** [U13](findings/upstream.md#requests) asked
  Tram for one place where an app supplies the page that answers a
  refused request. The review of pull request 14 showed that two
  things it rested on were wrong, and the Lead withdrew it before it
  was sent, as U12 was. What stands of it is [row F18](findings/upstream.md#friction-with-no-request-yet).
  Whether that row should be a request is a close call under the
  ledger's rule, and [the finding argues it both ways](findings/005-arranged-pins.md#where-that-leaves-the-lead).
  F17 is the test that stands in for last week's build, which all
  six maintainers wrote unasked. Nothing was sent.
* **Tram moved a fifth time, and acted on a row nobody sent.** Its
  public `main` was `2f377935961d` on 15 December 2026, 213 commits
  after the pin. [Six agents read it](trials/inheritance/reviews/tram-read-2/README.md)
  and nothing was run. It still answers a refusal in plain text from
  one table and has no place for an app's page. Its decision D204
  links ledger row F15 and Board's own test by commit and gives a
  test the tables as they were before a named migration. D208 links
  row I5 and gives two copies of a compiled app one database to
  share. Eleven of Tram's decisions now link this repository. So a
  row written here may be acted on before Drew decides whether to
  send it.
* **Tram moved a sixth time, the afternoon finding 005 was written,
  and now gives part of what row F18 wants.** Its public `main` was
  `7b08d80dee48` at 19:08 UTC on 15 December 2026, 225 commits after
  the pin. [Three agents read the 54 commits](findings/upstream-tram-7b08d80.json)
  since the commit by commit read of 14 December, three more checked
  what they flagged, and nothing was run. Its
  decision D227, dated 17:37 UTC that day, lets a resource name a
  page of the app's for a missing record or an id it cannot read.
  It names neither this repository nor the row. [Finding 005 has a
  section on it](findings/005-arranged-pins.md#after-the-finding),
  row F18 records it, and the pin move runs it.
* **Tram moved a seventh time, by one commit.** Its public `main`
  was `03ac15df10cc` at 19:31 UTC on 15 December 2026, 227 commits
  after the pin. The one commit that is not a merge is decision
  D230: a test can ask which worker an app has registered for a job
  and whether it still takes new work. The Lead read it. Board
  starts Tram's job server and queues no job of its own, so by
  reading it changes nothing for Board today. It bears on [row I3](findings/upstream.md#read-in-trams-source-and-waiting-for-a-run)
  when that row is tried.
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
  Board uses five SQLite migrations. Its pin was
  public Tram `7ecde694adb9` from the branch `pin/tram-head` on. On
  the branch `pin/public-tram` it is `3ba53b01d12b` from `ae5edaa`
  on, and [the move's page](trials/pin-move/README.md#what-is-done-so-far)
  says which checks of that move are made. An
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
  the second kind. In the inheritance trial every agent but the Lead
  was of the second kind. Its plan meant maintainers of two kinds,
  and the week's allowance for the first ran out before they
  started. No person has repeated a run.
* **The vision gained a question on 14 December 2026**, from Drew:
  [how far can one binary and a database take us?](VISION.md#how-far-can-one-binary-and-a-database-take-us)
  [benchmarks/](benchmarks/README.md) holds the method and a proposed
  first trial. Nothing there has run. The open questions below on the
  slow read, on PostgreSQL and on several copies are where it lands.

## In flight

**`pin/public-tram` is Board's move to public Tram, and it is the
work in hand.** [Its page](trials/pin-move/README.md) has the order,
what each of the eight things has to show, and what is done so far.
Stage 0, the Lead's statement log against a plain build at the old
pin, is done and on that page: by the plan's rule the two do not
differ, and the rule turned out blunter than the plan assumed,
which the page says in full. Stages 1 and 2, the move itself and
the statement log on the new pin, were started at about 20:20 UTC
on 15 December 2026 with four agents one after another. Agents may
not push, so until a result is on that page their work is only in
folders on the machine of the Lead who started them, under
`/home/user/pinmove`. If you arrive and those folders are gone,
start the stage again from its page. The move is cheap to make
again: the first agent's return, which the page quotes, changed no
hand-written file. **[Pull request 17](https://github.com/tramhq/test-track/pull/17)
is this branch.** It was opened early so the hosted checks would
run on the move, and five of five passed on `25b7512`. It is not
ready to merge: the quiet run's table and a fresh agent's check are
still to come, and then a blind review. The Lead's machine
restarted once during this work, at about 20:43 UTC, and nothing
pushed was lost. **The work is paused since 21:01 UTC on 15
December 2026, at Drew's word, with nothing running.** The quiet
run's agent was stopped part of the way through.
[Where to pick this up](trials/pin-move/README.md#where-to-pick-this-up)
is five steps in order, and each script they need is saved beside
that page.
The branch also records the merge of pull request 16.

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
cases. The first was in the inheritance trial: one process on the
old version beside one on the new, run once by that trial's judging
program after the first attempts were judged. It is made, and its
outcome is below. The second is in the backup trial: a save that
waits behind a backup, for which [that plan](trials/backup/README.md#recorded-for-another-question-and-never-judged)
now records three more things. Each case goes to a fresh agent with
the users' words, and a second agent checks the answer. The Lead
writes the cause first and puts only its SHA-256 in the log until the
reader has returned, because this repository is public. The pin move
settles what of three counters can go and whether a counted run
behaves like a plain one. The page has the rule for when the Lead
would recommend a separate trial. Every agent it needs is of the
second kind until 20 December 2026. Nothing of the branch is left to
do, and the page says what each piece of work still owes the
question. The inheritance trial's plan [named the run it owed](trials/inheritance/README.md#reviewer-only-decide-what-a-pass-means), and that run is made. What is read so far, not run:
later public Tram counts SQL calls in a test, neither Tram nor Board
has a line that is written for every request, and the Lead's
statement log does not build on public `main` until it is rewritten.
**Case 1 has its outcome, merged with pull request 14: named only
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

**`titles/keep-a-route` merged as [pull request 16](https://github.com/tramhq/test-track/pull/16)
on 15 December 2026, at `df70635`. It was named for a change it
does not carry.** It recorded the merge of pull request 15 and
saved the last two returns on the replay's lost read: [a mend of three lines](trials/titles/lost-read/mend.txt)
that keeps one route registered on each reader's page, and [the
attempt to refute it](trials/titles/lost-read/refute.txt). The mend
stopped the loss, 12 stops in 900 against none. It would also have
stopped the replay seeing a faulty Board that it stops on now, one
whose page shows a stale list out of the browser's cache, because
a kept route keeps the page's cache switched off. So the Lead did
not put it in, and the replay on this branch is the replay on
`main`. [The page that keeps the sightings](trials/titles/lost-read/README.md#the-mend-an-agent-made-and-why-the-replay-does-not-have-it)
has the counts and what the next try must do. The branch changed
no program. Three agents read it blind and a fourth tried to refute
them: 33 defects, 20 confirmed, and [an answer to every one](reviews/pr16/README.md).
The same page has [the merge](reviews/pr16/README.md#the-merge).

**`handoff/after-inherit` merged as [pull request 15](https://github.com/tramhq/test-track/pull/15)
on 15 December 2026, at `c90be4c`.** It recorded the merge of pull
request 14, brought this page up to date, and saved the first two
returns on the replay's lost read. It changed no program and no
finding. Two agents read it blind. They found the record of the
merge right and eight things wrong in the Lead's summary of the
replay's returns, which said more than the returns do. [Each has
its answer](reviews/pr15/README.md), and the commit with the
answers was read by the Lead alone.

**`trial/inheritance` merged as [pull request 14](https://github.com/tramhq/test-track/pull/14)
on 15 December 2026, at `8427ab5`. It holds the whole inheritance
trial and [finding 005](findings/005-arranged-pins.md).** Nothing of
the trial is left to run, and nothing of the pull request is left to
do. **The blind
review is back and changed the finding.** Six reviewers with clean
clones each read one part, and three more agents tried to refute
their reports. [One page](trials/inheritance/reviews/pr14/README.md)
has all nine returns, every point and what was done about it. What
the review moved:

* **The Lead's ruling on the faulty builds is overturned.** Nine of
  eleven also fail observation 10. Two reviewers ruled apart, from
  the plan's words, that its second case ends them. Their ruling
  stands.
* **The Lead's request to Tram is withdrawn.** U13 said a Rails copy
  mended the bare page in seven lines at one documented place. It
  did not: that copy's fix was in the action, as Tram's documented
  way is. What is left is row F18.
* **The test that stands in for last week's build is in six copies
  of six**, where the finding had said three.
* About fifty smaller points, each fixed or answered with a reason.

**The Lead's answers were then checked, and five more of its
sentences fell.** Five agents with clean clones held the answers
against the files and against Tram's source, and two more tried to
refute what the five reported. [The same page](trials/inheritance/reviews/pr14/README.md#the-check-of-the-answers)
has all seven returns and what was done about each point. What it
moved:

* **What observation 2 judged is a request sent by hand.** The Lead
  had written of a stale button throughout. A button pressed on an
  out-of-date page was recorded and never judged.
* **All four Tram maintainers mended the action the documented
  way.** Two then wrapped the router as well. The Lead had written
  that two did the one and two the other.
* **The Rails copy's fix to the one action added 8 lines and Tram's
  documented way 30 to 64**, where the Lead had written that they
  cost about the same. The two counts do not cover the same work,
  and the plan lets no arm be set against another by them. The Rails
  copy's `rescue_from` catches one kind of refusal, not all.
* **Two trials have met a refusal with no page of the app's, not
  one.** Row F13 was the first, at another step. Whether that makes
  row F18 a request is the Lead's call under the ledger's rule, and
  that call is on [Drew's list](#waiting-on-drew).
* **What an app can and cannot answer with its own page was run**
  for the first time, in a fresh app and in a copy of Board. [That
  page](trials/inheritance/reviews/own-page/README.md) has it.

**A third check then read what the Lead's second answers had
changed.** Three agents with clean clones, one of them new to the
finding. [Its section of the same page](trials/inheritance/reviews/pr14/README.md#the-third-check)
has the three returns and what was done about each point. It found
one number wrong, in a cell the round before had not touched. It
moved three things in the finding's reasoning.

* **The finding made again a comparison it had withdrawn**, under
  the heading "For the one action, Rails cost less". It now gives
  the counts, says they do not cover the same work, and draws
  nothing from them.
* **The Lead had added words to the ledger's rule.** It had written
  that neither trial held a builder up "in work a user asked for".
  The rule has no such words, and to the maintainers the report was
  a user's. Three of the four things the Lead had listed against a
  request did not weigh either. [The section](findings/005-arranged-pins.md#where-that-leaves-the-lead)
  now reads the rule strictly and loosely and says the call is
  close.
* **"Everywhere else Tram held"** claimed more than the finding
  shows. The opening now says across versions, and names what Tram
  did not give: an order read and written by hand, a zero given a
  meaning, and the test that stands in for last week's build.

**Two more agents then read the Lead's answers to the third
check**, one of them a sceptical reader new to the finding. [Their
section](trials/inheritance/reviews/pr14/README.md#the-last-read)
has both returns. What they moved:

* **The rule's letter does not settle the call on row F18.** The
  Lead had left out two parts of the rule, one for each reading, and
  a fact: both wrappers answer row F13's own refusal among the rest.
  On the letter alone the loose reading is at least as strong. The
  Lead holds the row as friction on a ground of its own, which the
  finding now says is not in the rule: the want for one place came
  from a sentence the Lead wrote after the result.
* **The third check had found one wrong number**, a2's guide at 30
  lines for 31, where four pages said it found none.
* **The forbidden comparison was still stated as a fact** in the
  very sentence that took it back.

The commit that answers those two, `e43bac9`, has been read by
nobody but the Lead, and the Lead stopped there. The last stretch of
[how a change reaches main](AGENTS.md#how-a-change-reaches-main) is
done:

1. Every return of the review and of the three checks is posted on
   the pull request, labelled with who wrote it, with the Lead's
   answers. The pull request's description says what the checks
   moved.
2. The five hosted checks passed on `e43bac9`, and the block in the
   Lead's instructions merged it. [Its output](trials/inheritance/reviews/pr14/merge.txt)
   is saved.
3. On the Lead's machine the judging folders are back where the
   trial's pages say they are. The trial's own is at
   `/home/user/inherit-judge`, and the one the reviewer made is at
   `/home/user/inherit-pr14/rerun-judge`.

Each round has found less than the one before. The first took the
request away, the second five sentences, the third one number and
three overreaching arguments, and the last read two more sentences
and what the Lead's call rests on. The page says for each point what was
done.

**If you doubt the finding**, start at the section where the Lead
makes its call on row F18. It is the part every round of checking
changed, and its last version was read by the Lead alone.

**One hosted check fails now and then for a reason outside any
branch.** The job "Board, personal pins and delayed titles" has
stopped three times in about 110 runs with `Jules: no new list`, in
[the delayed-titles replay](trials/titles/replay.py): at `2c4ef8b`
on 14 December 2026, which was recorded, at `9b17197` later that
day, which the Lead did not record at the time, and at `048b3bd`,
the first commit of pull request 14. Each time the reader is Jules
and the case is one that takes Jules's access away. The replay asks
the app nothing new there, so the suspect is the instrument and not
Board. Four agents were started on it: two to find the cause, one
to change the replay only if the cause is shown, and one to refute
the other three. All four are back. One ran the unchanged replay on
this machine and it stopped 8 times in 900. In every stop that was
watched, the page asked for its list, the server answered, and the
browser driver recorded nothing. A second did not run the replay.
It lost a request the same way in a small program of its own, and
two changes each stopped the loss there. That the
hosted stops are this loss is inferred and not seen: all three name
Jules, where this machine lost Lee's read two times in five, and a
slower machine lost fewer here. [The page that keeps the sightings](trials/titles/lost-read/README.md#what-two-agents-found-on-this-machine)
has their returns. A third agent made a mend and a fourth showed
that it would hide a fault, so the replay is unchanged, as
[In flight](#in-flight) says under `titles/keep-a-route`. The
agents may not push or make a branch, so their own files, the
faulty copies of Board among them, are only in folders on the
machine of the Lead who started them, under `/home/user/titles-fix`.
What they returned is saved in the repository, and each return says
how its copies were made. **What is left to do, on a branch of its
own:** hold the notice without the driver's routes, and run the
unchanged replay a few hundred times on the hosted machine with a
second protocol session listening, which would show whether the
hosted stops are this loss. Until a mend is
merged the rule is the old one: run the job again, and write every
sighting down on that page.
It bears on Drew's second question, which asks to be told when a
measuring tool changes what it measures.

**What a reader of the finding should check first.** Six things
the Lead would press on, were it reading cold.

* The failure that decides the rule's result is "no error page" at
  observation 2. That is the plan's criterion. The request does not
  ask for it and no maintainer was told. The finding says so in its
  opening, in the disagreement and in its limits.
* The Lead drafted a request to Tram after the result and withdrew
  it after the review. The rule was written before either. The
  finding says what fell and what stands.
* The Lead was wrong about its own evidence two rounds running. The
  finding lists four claims that fell in review and five sentences
  that fell when its answers were checked.
* What observation 2 judged is a request sent by hand. The stale
  button, which is what a person would press, was recorded beside it
  and never judged.
* Only two of the eleven faulty builds count by the plan's letter.
  The tables of all eleven are kept and are marked as observed.
* Neither of the two wrappers that maintainers built round the
  router was run on an upload or a long answer.

**The trial's folders were on the Lead's machine** and go when its
session does: the maintainers' folders, the judging program's
folder, the faulty builds and the full output of every run. The
small files of each run of record are under
`trials/inheritance/record`. [The rebuild page](trials/inheritance/rebuild.md)
makes the apps handed over, the first attempts, the final copies and
the faulty builds again from the repository alone, and says what it
cannot make: above all the gem folder the Rails arm ran on.

**For step 2, `main` holds [what three agents read](findings/upstream-tram-9c17d6c.json)
in the 61 commits, merges left out, that public Tram gained from the
pin to `9c17d6c287c3`.** Counted the same way, Tram's `main` held 12
more at `8c87a98e4cc1` late on 14 December 2026. Those 12 are among
the 54 of the next paragraph. An earlier
version of this page set a count that included merges against the 61
and called about 72 unread, which was wrong. [The script](findings/upstream-tram-9c17d6c-workflow.txt)
says how. A fresh agent then tried to refute each claim of each
reader against Tram's diff. Of 32 claims, 25 were confirmed and 7
were called overstated, each with a correction in the same file. No
commit was named as missed. Nothing in it has been run on Board, so
it is a checked list of places to look when the pin moves. On 15
December 2026 six more agents [read `main` at `2f377935961d`](trials/inheritance/reviews/tram-read-2/README.md)
for the inheritance trial. They answered that trial's questions and
did not go commit by commit. The read of the next paragraph did.

**Later on 15 December 2026 three agents read the 54 commits after
`9c17d6c287c3`, up to public `main` at `7b08d80dee48`, one item a
commit.** A fresh agent on each third was then told to refute every
item its reader had flagged and to open five it had not. [The
return](findings/upstream-tram-7b08d80.json) and [the script](findings/upstream-tram-7b08d80-workflow.txt)
are saved. The readers flagged 25 commits. The refuters confirmed
21 of those, called 4 overstated with a correction each, and found
two more items that said something false about Board. So 25 items
were held against Tram's diff by a second agent, and of the other
29 only some were opened. One the return names was read by its
list of files alone: the commit that put a stale button on Tram's
roadmap, which the Lead read afterwards. Nothing in it has been
run. What it says to look at first when the pin moves, each by
reading:

* **`db.Open` now builds its pool on a connector.** Board's own
  statement counter calls `db.Open`, takes the driver of the pool it
  gets and opens a pool of its own with that driver. What the driver
  of a connector gives there was not read. The Lead called this the
  likeliest place for Board's tests to break. Neither the reader nor
  its refuter had ranked it, and the scout below shows the tests do
  not break there. Whether the counter still opens SQLite as Tram
  does is another matter, and [the four changes](questions/operator.md#the-pin-move-three-counters)
  are what shows that.
* **A generated `Create` now reads the row back in a transaction of
  its own** and refuses an executor it does not know. Board's test
  contexts hand it a pool or a transaction, so by reading none is
  refused. A `Create` outside a transaction gains a begin and a
  commit, which Board's counter does not count.
* **Every test database now runs the checks of a deployment** on
  each pending migration. By reading none of Board's five is
  refused.
* **Both `apptest.NewDatabaseBefore` and `db.ApplyBefore` fit
  Board's upgrade test.** A reader said only the second does. Its
  refuter showed that the test starts one server and not two.
* **`apptest.PendingEmails` would find nothing in Board's harness**,
  which sends mail to a list in memory and not to Tram's queue. So
  D208 gives that harness a file name and little else.
* **Tram has a second counter, `apptest.NewDatabaseWithSQLCounts`**,
  for work outside a request. It still counts one pool in one
  process.
* **The app's commands now check the Go workspace**, unless `GOWORK`
  is `off`, which Board's guide sets. `db:migrate` now stops if the
  app's migrate command did not replace `db/schema.json`.
* **A resource can name a page for a missing record**, in D227.
  [Row F18](findings/upstream.md#friction-with-no-request-yet) and
  [finding 005](findings/005-arranged-pins.md#after-the-finding)
  have what it covers and what it does not.
* **The scaffold generator changed** what it accepts in a parent's
  page when a resource is added under it, in D197. [Board's guide](board/README.md)
  tells a maintainer to scaffold exactly that. The reader marked
  the commit as nothing for Board, and its refuter corrected it.

**The Lead's scout, 15 December 2026.** In a throwaway clone of
`main` at `c90be4c`, Board was pointed at public Tram
`03ac15df10cc`. Eight generated files had to be made again: the
seven models, by two lines each, and the test harness, by a dozen.
No hand-written file changed. Board then built, passed `go vet`,
passed its three test packages and the waiting-job test, and the
generation check came out clean. [The script and all it printed](findings/upstream-tram-03ac15d-scout.txt).
One run on one machine, and no run of record. It shows that a build
does not hold the move up. It shows none of the eight things under
[Next step](#next-step).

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

**1. Done on 15 December 2026: the inheritance trial is merged.**
[In flight](#in-flight) has how. One thing runs beside the next
step: [the replay's lost read](trials/titles/lost-read/README.md),
which on this machine is a fault in a check and not in Board. The
first mend was turned down and the second is not started.
[In flight](#in-flight) says where it stands.

**2. Move Board's pin to public Tram.** On the branch
`pin/public-tram`, and [its page](trials/pin-move/README.md) is
where to read what is done. The move itself is one commit of that
branch, `ae5edaa`, to `3ba53b01d12b`, which was Tram's `main` at
20:20 UTC on 15 December 2026. The saved commit by commit reads end
at `7b08d80dee48`. The Lead alone read the two commits after it
that are not merges, and [the page](trials/pin-move/README.md#the-order)
says what they are. Eight things
have to be seen on the new pin, the eighth at the end of this step. Four are old: the quiet run, the
closes of request U10 with Board's own `ended` taken out, any log
alert that matches the old text, and the crossed pairs of the invite
link's join. Three are new, from [the first of the two reads made
on 15 December](trials/inheritance/reviews/tram-read-2/README.md).
[The Lead's scout](#in-flight) passed Board's own tests on the new
Tram, so the second and third of them are expected to come out
well. By the reading, a migration that a test database refused
would have failed those tests. Both are still run on the branch,
and what the checks print is read there:

* Board's test of an upgrade writes a migration's row by hand
  ([row F15](findings/upstream.md#friction-with-no-request-yet)).
  Write it with `apptest.NewDatabaseBefore` and say whether the hand
  written row can go.
* Tram's generated `Create` now reads the row back before the
  commit, and a test helper that wraps the database must say so.
  Board's statement counter wraps it. See whether Board's tests
  build and what had to change.
* Tram's test database now runs the checks of a deployment on every
  pending migration. See whether any of Board's five migrations is
  refused.

Then try what Tram's D165 offers for [row I3](findings/upstream.md#read-in-trams-source-and-waiting-for-a-run)
and what its D208 offers for row I5 beside Board's own harness.
On the same branch, [the three statement counters](questions/operator.md#the-pin-move-three-counters)
are settled: what can go, what still copies a setting or needs a
build of its own, and whether a counted run behaves like a plain one.
The page names each run and the rule it is read by. One of them
comes first of all, at the old pin: the comparison of the Lead's
statement log against a plain build. That log changes a line of Tram
which public `main` no longer has, so on the new pin it must be
rewritten or retired, and the page asks for the hours that takes.
An earlier version of this page said the pin move changes nothing
for row F18. That stopped being so on 15 December 2026, when public
Tram gained [a page a resource can name for a missing record](findings/005-arranged-pins.md#after-the-finding).
So there is an eighth thing to see on the new pin: name that page
on Board's resources, press a button on a page left open after its
row has gone, and write down which refusals still get Tram's bare
answer.

**3. Run the backup trial.** [Its plan](trials/backup/README.md) names
the old pin. Change that one line, with a log entry, before any run.
Its program also keeps [three things for Drew's second question](questions/operator.md#case-2-a-save-that-waits-behind-a-backup),
outside its criteria, and makes twelve more short runs to show
whether keeping them changes what is timed. A slow save of its run
then goes to a fresh agent to explain.

## Reviewer only

Decide these before reading a change to Board.

* A change that stops a check from failing gets an agent told to
  show the changed check blind, with faulty copies of the app it
  has to build itself. The first mend of the delayed-titles replay
  stopped a false stop, passed every fault its maker tried, and
  [would have hidden one its maker did not try](trials/titles/lost-read/README.md#the-mend-an-agent-made-and-why-the-replay-does-not-have-it).
* Holding a request with the browser driver's route switches the
  page's browser cache off while any route is registered. A check
  that holds a request that way cannot see a fault that needs the
  cache, and says nothing when it cannot.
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
* A plan that ends a faulty build for breaking a second observation,
  and also holds every sentence of a guide against the build, ends
  every fault against a promise the guide states, and every fault
  whose design changes a table the guide describes. The inheritance
  trial lost nine of eleven that way, three of them for the tables.
  Say which of the two gives way before a maker starts.
* Have the answers to a review checked as the first draft was. The
  Lead's rewriting of finding 005 held five wrong sentences, and it
  was written by the one who had just been corrected.
* Before a row says what a framework cannot do, run it. Finding 005
  said of four kinds of refusal that only a wrapper can answer them.
  That was read in Tram's source by several agents and run by none
  until after the second check. Run, it was wrong for one of the
  four, wrong in part for two more, and right for one.
* A request to Tram rests on what a copy did. Have someone who did
  not draft it read the patch it cites before it is written down.
  U12 and U13 were both drafted on a reading nobody had checked.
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
   far whose kind is recorded was an AI coding agent. In the
   invitation trial two of them changed code another agent wrote to
   answer a user's report. In the inheritance trial six more each
   took over an app they had not written, four of them Board. Try
   one handoff to a person.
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
14. **Would anyone but these agents ship the bare page, and does
    anyone mind it?** [Finding 005](findings/005-arranged-pins.md)
    saw four copies of four on Tram answer a refused request with
    the framework's bare page, sent by hand, which the trial judged,
    and from a stale button, which it recorded. It asks Tram for
    nothing. [Row F18](findings/upstream.md#friction-with-no-request-yet)
    keeps it as friction, on a call the Lead says is close. It rests
    on four copies by one kind of agent, on the plan's own
    criterion, and on a paragraph the Lead wrote in a user's voice
    after the result. A person given the same app and request, or a user of
    Board saying what they want at a stale button, would settle more
    than another run of agents. So would a request that itself asks
    for the app's own page at every refusal, given to maintainers
    who are not told how: if they write the wrapper again, that is
    the second trial the ledger's rule asks for. The next feature
    Board takes is also a chance to see it.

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
* **Where that stands on 15 December 2026.** Board has cards on
  boards, personal pins, a pinned list that takes a card's new title
  even when the update arrives late, and a list that keeps itself
  current across two server processes. It has an invite link, from
  pull request 11. Nobody can make a board in it: Board has no page
  for that, and its built program on a fresh database shows none.
  [Finding 001](findings/001-personal-pins.md) set Board beside Fizzy
  once, for one request. [Finding 005](findings/005-arranged-pins.md)
  set it beside a small Rails app built for the purpose, for one
  change, on 15 December 2026. At the first attempt Rails came out
  ahead at a refused request and in lines written, Tram ahead in
  what an upgrade guide has to say and by one copy across versions,
  and the two level in time. A visitor can run neither comparison
  again in a few minutes yet.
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
  are drafted and unsent, and rows F13 to F18 are friction that has
  become no request. The Lead may not contact the Tram team. Tram's
  team reads this public record. It answered U3, U4 and U10 unasked,
  and on 15 December 2026 its decisions D204 and D208 were found to
  answer rows F15 and I5, which were never requests. So sending may
  add little, and "not sent" no longer means "not seen". That cuts
  both ways. The first draft of U13 was on a public branch from
  16:13 UTC on 15 December 2026 until the commit that withdrew it
  the same day, and two of its sentences were wrong. If Drew wants Tram to carry a signal for one account's page between
  servers, U8 is the row, with Board's relay as the evidence. U7
  concerns what a signed-out browser can still receive, so it may
  belong in Tram's private channel. The backup trial may add a
  request. It would wait here like the others.
* **Does Drew read finding 005 as the Lead now does?** The rule
  fixed beforehand says nothing for Tram, and after the review so
  does the Lead. Row F18 is what is left of the Lead's disagreement.
  The finding says [what would make it a request](findings/005-arranged-pins.md#what-would-change-the-leads-mind).
  Two trials have now met a refusal with no page of the app's, and
  the ledger's rule leaves the call to the Lead. Read strictly, the
  same step has not held a builder up twice: the first trial's
  refusal came before any action ran, and this trial's was inside an
  action, where Tram documents a way. Read loosely it has: twice a
  builder wanted the app's own page where Tram refuses, and the
  second time two of them wrote about a hundred lines each to get
  it, in wrappers that answer the first trial's refusal among the
  rest. On the letter alone the loose reading is at least as strong.
  The Lead holds the row as friction on a ground of its own, which
  is not in the rule: the want for one place came from a sentence
  the Lead wrote after the result. It is a close call. Drew may call
  it the other way, and the row is written so that it can be sent as
  it stands. **Since then public Tram has given part of it unasked**:
  a page a resource can name for a missing record, which by reading
  covers the refusal the trial judged and not the other kinds. The
  page it allows takes no arguments, and every page the trial's
  maintainers wrote for a refusal took some. So reading does not
  say whether it moves the call, and [the finding](findings/005-arranged-pins.md#after-the-finding)
  argues it both ways. The Lead would not send the row before the
  pin move has run it.
* **Was the Rails arm more than the question needed?** It cost two
  maintainers, an app built for the purpose and about fourteen
  minutes a run. It showed a request sent by hand meeting a
  framework's own page in one Rails copy of two and a stale button
  meeting it in neither, that the Rails page is a file the app
  owns, and that the framework's own way back lost
  the orders in the copy whose guide named it. The Lead would keep a
  second framework in the next trial of this kind and would not
  build a new app for it again.
* **"To the letter."** Twice the Lead read the plan more loosely
  than its words. The plan says every copy already judged is judged
  again when the program changes, and the Lead made observation 2
  again alone. The reviewers call that a departure and found nothing
  that depends on it. And the Lead ruled that a faulty build which
  fails observation 10 still ran. Two reviewers ruled the other way
  and the finding follows them. Drew may read either more strictly
  still. A third looser reading, of the working rule on product
  names in a saved report, was given up when a check showed its
  reason false: words in square brackets now stand for the name in
  the two saved files that held it.
* **A branch the Lead cannot delete.** The remote still has
  `trial/invite-plan`, behind `main` and holding nothing else. The
  Lead's session is refused the deletion.
* **Drew's own clones.** Commits here carry a no-reply address by
  [a rule and a check](AGENTS.md#keep-it-recoverable). A clone of
  Drew's own does not carry the setting. `git config user.email`
  with the no-reply address, once in each clone, sets it.
* **The wording of the vision's section on a demonstration**, if
  Drew wants it other than as merged in pull request 12.
