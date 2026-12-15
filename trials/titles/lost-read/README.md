# The hosted replay that stops with "Jules: no new list"

[The replay](../replay.py) · [The first sighting](../../quiet/observations.md#board-on-the-new-pin) · [Log](../../../LOG.md) · [Handoff](../../../NEXT.md#in-flight)

The hosted job "Board, personal pins and delayed titles" has stopped
three times in about 110 runs, each time in the delayed-titles replay
with `RuntimeError: Jules: no new list`. This folder keeps the logs
of the second and third, because hosted logs expire. The first is
[saved with the pin move](../../quiet/reviews/pr3/lead-runs/board-job-failed.log).

| When, UTC | Commit | The case that stopped | Log |
| --- | --- | --- | --- |
| 14 December 2026 | `2c4ef8b` | `frozen` | [with the pin move](../../quiet/reviews/pr3/lead-runs/board-job-failed.log) |
| 14 December 2026, 18:33 | `9b17197` | `frozen` | [board-job-9b17197.log](board-job-9b17197.log) |
| 15 December 2026, 16:18 | `048b3bd` | `revoked` | [board-job-048b3bd.log](board-job-048b3bd.log) |

The logs are as the hosted service gave them to the Lead through its
API. The count of runs is the Lead's, made on 15 December 2026 from
the same API, and is not saved here.

**What is known.** The reader is Jules each time. The case is one of
the two that take Jules's access away while a title update is held
back. The line that stops the run says the browser driver recorded
no answer to Jules's page asking for its list. On the first sighting
the list on the page had changed as it should. Neither commit after
the first touches the replay or Board's code for it.

**What is not.** The cause. The Lead's suspect since the first
sighting is the instrument and not Board: the driver turns its
holding of requests off just as the page asks for its list. On 14
December the Lead wrote that a test of that moment alone lost no
request in 700 rounds. That count was never saved, and [the same
program lost 10 in 700](#what-two-agents-found-on-this-machine) when
an agent ran it. On 15 December 2026 four agents were started: two
to find the cause, a third to change the replay only if the cause is
shown, and a fourth to try to refute the other three. All four are
back. The next section has what the first two found. The
one after has the change the third made and why [the replay does
not have it](#the-mend-an-agent-made-and-why-the-replay-does-not-have-it).
The hosted stops themselves have not been observed with anything but
the replay's own line.

## What two agents found on this machine

Both are AI coding agents of the second kind. Each made its own
clone of `main` at `f6e0837` under `/home/user/titles-fix` and was
told what the Lead suspected. Their returns are saved as they came,
with a last line break added: [the reader of the source](find-source.txt)
and [the runner of the replay](find-stress.txt). [The Lead's script](workflow.txt)
has every brief, with the word that names the kind of agent replaced
by `<second kind>`. It also holds the briefs of the two agents of
[the next section](#the-mend-an-agent-made-and-why-the-replay-does-not-have-it):
one to mend the replay if the cause is shown, and one to try to
refute both.

The two did different things, and only one of them ran the replay.
The runner ran the replay's own code and Board. The reader of the
source ran neither. It read the browser driver and wrote a small
program of its own that holds one request the way the replay does
and then has the page ask for another. What it lost is that
program's second request and not Board's list.

* **The unchanged replay stops here too.** Run in three of its
  cases, 300 rounds each on two cores, it stopped 8 times in 900
  with "no new list", for Lee as well as for Jules, and in all three
  cases. A copy that also listens on a second protocol session of
  its own stopped 10 times in 900.
* **Every stop that was watched is the same.** That is 13 stops: the
  10 above and 3 from other runs of the same copy. The page asked
  for `/pins`. The server answered 200. A separate protocol session
  saw the request, the answer and the end of loading. The driver has
  no request and no response for it. So the list on the page
  changed, and the replay's own trace is what missed it. The
  runner's 8 stops of the replay as it is, with nothing listening,
  have the error line and nothing else, so nothing shows what
  happened in them. The server's record comes from a copy of Board
  with a file added that logs each request and one line of its main
  program changed, which is one more change beside the listening.
  This count is the first two agents' alone. [The next section](#the-mend-an-agent-made-and-why-the-replay-does-not-have-it)
  has 14 more stops of the unchanged replay, watched by a second
  session in the same way by the other two.
* **The order of messages is the suspected one.** The replay holds
  one request with a route that is used once. When it lets the
  answer go, the driver turns its holding of requests off. In every
  lost round of a protocol log the page's next request was sent
  before that message, and the browser never reported it as paused.
  That is 5 rounds of 500 in the reader's log and 1 of 250 in the
  runner's. In no kept round of either log were both so. "Before"
  in the reader's count means within 20 protocol messages, a
  cut-off the reader calls a rule of thumb. Being sent before is
  not enough: 30 such rounds of the reader's and 19 of the runner's
  were paused and kept.
* **Two changes each lost none in 2,000 rounds** of the reader's own
  small program, which lost 18 in 2,000 without them: keeping one
  other route registered for the life of the page, and registering
  the held route for good and passing later matches on.
* **Nothing here points at Jules or at the two cases, and nothing
  rules them out.** Over the 21 stops Lee lost the request 10 times
  and Jules 11. By case it was 8, 7 and 6: the case where both
  readers keep their access stopped as often as the two that take
  Jules's away. Those three are the only ones of the replay's ten
  cases that reach the line that stops. The replay checks Lee
  first, so a loss on Lee's page reads "Lee". The three hosted
  stops all name Jules, all in a case that takes Jules's access
  away. The runner gives the odds of that by chance: 1 in 27 if
  either reader and any of the three cases is as likely as another,
  and about 1 in 18 at the rates it saw here. Three stops are too
  few to tell, and neither agent showed why the hosted ones fell as
  they did.
* **The Lead's earlier "none in 700" does not hold up.** The same
  program, copied unchanged, lost 10 in 700 on the reader's run. The
  Lead's own count was never saved.
* **Slowing the machine lost fewer, not more.** The runner held each
  replay to one core with a busy loop beside it and got 1 stop in
  900, against 18 in 1,800 on two cores. The reader's program lost
  4 in 2,000 held to one busy core, against 13 in 2,000 on the
  machine as it was, with the same listening on. Neither showed
  why. The hosted machine has two cores and is slower than this
  one, so nothing here says how often it should lose a request
  there.

What neither showed: a stop on the hosted machine. That the three
hosted stops are this loss is inferred from the same message at the
same line. Two things above stand against the inference. The hosted
stops all fell on Jules in a case that takes Jules's access away,
which this loss alone would do by chance about once in 18 to 27
times. And a slower machine lost fewer here. The runner names what
would settle it: the second protocol session added to the hosted
job's replay and printed when it stops.

**What this means for the replay.** The check that stops asks the
driver whether a list was fetched. The driver can miss a fetch that
happened. Either change above would keep the driver's holding on.
Neither is in the replay, and [the next section](#the-mend-an-agent-made-and-why-the-replay-does-not-have-it)
says why the Lead has ruled both out.

**Either change also changes what the replay watches**, by the
reader's account of the driver. With holding left on, every request
the page makes is stopped and let go by the driver, one more trip
each, and the page never uses the browser's cache. Board's own
answers ask not to be stored, but the page's other files could then
not come from the cache either. The second change adds a wait to
every later check the page makes for a new version, while the
driver calls into the replay. How the held request itself is
answered does not change. So the mend that stops the tool missing a
read is a tool that slows what it measures, and whoever makes it
has to say how much.

## The mend an agent made, and why the replay does not have it

A third agent of the second kind was given both returns and told to
make the smallest change the evidence allows, and to prefer taking
the cause away over loosening what the replay requires. A fourth
was given all three returns and told to show the cause wrong or not
shown, and to show that the changed check passes something it
should stop. Their returns
are saved as they came, with a last line break added: [the mend](mend.txt)
and [the attempt to refute it](refute.txt). The four agents made 246
tool calls between them in 9,807 seconds, by the notice the Lead's
tool gave when the script ended. That notice is not saved here.

**The change is three lines.** In the part of the replay that holds
a notice back, each reader's page gets one more route, for an
address nothing asks for. The held route can then run out without
leaving the page with none, so the driver does not turn its holding
off as the page asks for its list.

**It stops the loss, at the one setting tried.**

| Who ran it | Runs of each, side by side on two cores | Unchanged replay stopped | Changed replay stopped |
| --- | --- | --- | --- |
| The agent that made the change | 900 | 12 | 0 |
| The agent told to refute it | 360 | 2 | 0 |

In each of those 14 stops the reader's second protocol session
counted an answer of 200 to `/pins`, and the driver counted none.
In no other run of either copy did the two counts differ. Every one
of these runs, changed or not, had that second session listening. The whole replay printed the same twelve lines
changed and unchanged, once for the first agent and five times each
for the second. The refuter also ran the reader's small program
again: 10 lost in 2,000, each seen by a second session, and none in
2,000 with a route kept.

The limits are the two agents' own. Every run in the table was on
two cores of this machine while other agents' programs ran, under a
load the first agent sampled at a median of 7. No run with the
change was held to one busy core or had a protocol log, the two
other settings of the section above. The second agent's 2 in 360
against none would come about by chance one time in two, by its own
sum. So the count that carries this is the first agent's 12 in 900
against none, which it puts at about 5 chances in 10,000.

**What it costs in time is small.** The median exercise that passed
took 2.350 seconds unchanged and 2.352 changed for the first agent,
and 2.361 and 2.388 for the second. Nothing else about its timing
was measured.

**It also stops the check seeing a fault it saw before, and that is
why the Lead has not put it in.** By the driver's source, which two
of the agents read, the driver keeps a page's browser cache switched
off while any route is registered on it. So the unchanged replay
switches it back on when it lets the held notice go, and the changed
one never does. Nobody watched the state of the cache itself. What
was run is this. The refuter built a copy of
Board whose server lets the list be stored and whose page reads it
with the cache preferred, so an open page can show a stale list.
In 18 runs the unchanged replay stopped on it 6 times: 5 times
where the open list is compared, with the stale list shown, and
once with "no new list", which nothing ties to the fault and which
may be the lost read itself. In 18 runs the changed replay never
stopped on it.

The agent that made the change had seen the cache. It wrote that the
reader page's cache stays disabled, and beside it: "The page's own
fetches are `no-store` anyway." That is the option Board's page sets
on its own requests. Under what it had not shown it also wrote that
the unchanged replay has one route on the page until the release, so
for the first half of the part that holds a notice the cache was
already as the change leaves it. It tried no Board that lets a list
be stored. It also wrote that the change "changes no request", which
holds for what a request carries and not for where its answer comes
from.

**The unchanged replay is not right about that fault either.** It
stopped 6 times in 18, and 5 of those on the stale list. Its own
holding of the notice has the cache off until the release, as the
agent that made the change wrote. Why it missed the other 12 was not
shown. The Lead's guess is that the cache comes back on at the
release just as the page reads its list, so some reads go by with
it still off. So the tool already changes what it measures, for a
part of every run, and the proposed mend would have made that the
whole run. Board's own answers ask not to be stored, and [a test of
Board's own](../../../board/app/controllers/personal_pins_test.go)
fails if the list's answer stops asking. So none of this changes a
verdict on Board as it is. It changes which faulty Board the replay
can stop.

**What both checks stop, and what neither does.** Each row but the
last is three runs with each check, one per case, from the
refuter's return. The first agent ran two faults of its own: the
one in the first row, and a page that takes the list from another
window and never reads its own. Both checks stopped on both, in
every case.

| A faulty Board | Unchanged replay | Changed replay |
| --- | --- | --- |
| The page never reads a new list after a notice | stops 3 of 3, where the open list is compared | stops 3 of 3, the same place |
| The page shows the list from another window and reads its own 3 seconds late | stops 3 of 3, with "no new list" | stops 3 of 3, the same line |
| The same, 150 milliseconds late | passes 3 of 3 | passes 3 of 3 |
| The server answers a list read with the list of the reader's last full page | stops 3 of 3 | stops 3 of 3 |
| The server answers each list read with the one before it | passes 3 of 3 | passes 3 of 3 |
| The list comes from the browser's cache | stops 6 of 18 | passes 18 of 18 |

So "no new list" does stop a page that never asks, which is what
the line is for. Two faults pass both checks. Those are gaps in the
replay that no change made here opened, and they are not closed.

**Whether the hosted stops are this loss is still not shown.** The
refuter's word is that it cannot tell. For it: the same message at
the same line, the same browser and driver versions, a stop two to
three seconds after the line before and not after a twelve second
wait, and a pass when run again. The refuter also sets the hosted
rate, about 3 stops in 330, beside the rates here: 8, 10 and 12 in
900 and 2 in 360. The Lead does not count that for it, because [the
section above](#what-two-agents-found-on-this-machine) found nothing
that says how often the hosted machine should lose a request.
Against it, or not tried:

* All three hosted stops name Jules in a case that takes Jules's
  access away. Of the 35 stops on this machine of a replay without
  the change, by the Lead's sum of the three returns, 21 name Jules
  and 16 are in the case where both readers keep their access. The
  refuter puts three stops in three naming Jules at about one chance
  in 8, with the case left out. The runner's 1 in 18 to 27, above,
  counts the case as well.
* A slower machine lost fewer here: 1 stop in 900 held to one busy
  core, against 18 in 1,800 on two. The hosted machine is slower
  than this one.
* The hosted Python is 3.14 by its logs. Every run here used 3.13.
* The first hosted stop was at `2c4ef8b`, where the page and three
  of the server's files differ from what was run here. Nobody ran
  that commit.
* The driver has other ways to drop a request's events, which the
  reader of the source listed. None was ruled out for the hosted
  runs.

**No other hosted check can stop this way**, by the refuter's
reading of each place that holds a request, with file and line.
None waits on the driver's record of a request that starts after
the last route has run out. Read, not run.

**What the Lead decided.** The change is not in the replay, and
the replay on `main` is as it was. A check that is changed so that
it stops failing has to see everything it saw before, and this one
would not.

**The case for putting it in** was made by the reviewer of this
page, and the Lead's first account had left it out. Board's list
asks not to be stored and a test of Board's own holds it to that,
so the fault the change would hide is one that another check
already stops. The unchanged replay stops that fault in about one
run in three, so nobody could rely on it for that. And leaving the
replay as it is costs something: about three hosted runs in 110
have stopped falsely, each has to be run again, and a check known
to stop for no reason is read less carefully when it stops.

**Why the Lead still leaves it out.** Three reasons, the last the
weightiest. The change is shown to end the loss on this machine at
one setting, and the hosted stops are not shown to be this loss, so
it may buy nothing where the false stops are. It would make a tool
that already changes what it measures for part of each run do so
for the whole of it. And a mend is in sight that would take away
both faults of the tool at once.

**What would change this.** A hosted run that shows the three stops
are this loss, together with a second try that cannot hold the
notice without the driver's routes in about a day's work. Then the
three lines go in, and this page says that the replay no longer sees
the browser's cache and that Board's own test is what holds the list
to not being stored.

**What comes next.** The next try has to hold the notice without the driver's
routes, so that nothing switches the page's cache off or on: a
second protocol session of the replay's own that pauses the one
request, or a small relay between the browser and Board that holds
the one answer. Either is a rewrite of the part of the replay that
holds a request, and it gets a branch of its own with a blind
review. With it goes the run that would settle the hosted
question: the unchanged replay on the hosted machine for a few
hundred rounds, with a second session listening and printing when
it stops. Until then the rule is the old one: run the job again
and write the sighting down here.

**What is kept of the agents' own files.** Their folders are on the
Lead's machine and nowhere else. These nine files are copied from
them unchanged, so that the next try can be held against the same
faulty copies of Board. They name paths on that machine and will
not run elsewhere as they stand.

| File | What it is |
| --- | --- |
| [files/mend/change.patch](files/mend/change.patch) | The three lines, as a patch against `main` at `f6e0837`. Not applied |
| [files/mend/runner.py](files/mend/runner.py), [p2.sh](files/mend/p2.sh) | Runs the replay's three cases over and over from a clone, with a second protocol session counting beside the driver, and the side by side run on two cores each |
| [files/refute/make.py](files/refute/make.py), [fault.go.in](files/refute/fault.go.in) | Make the six faulty copies of Board |
| [files/refute/run.sh](files/refute/run.sh), [faults-summary.txt](files/refute/faults-summary.txt) | Run each faulty copy against both checks, and one line for each of the 36 runs |
| [files/refute/cache-repeat.sh](files/refute/cache-repeat.sh), [cache-repeat-summary.txt](files/refute/cache-repeat-summary.txt) | The cache fault five more times a case, and one line for each of the 30 runs |

**The Lead's miss.** The record of the first sighting says a second
would reopen it. The second came the same day and was not written
down.
