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
an agent ran it. On 15 December 2026 four agents were asked for the
cause and told to change the replay only if they can show it. Two
are back, and the next section has what they found. The hosted stops
themselves have not been observed with anything but the replay's own
line.

## What two agents found on this machine

Both are AI coding agents of the second kind. Each made its own
clone of `main` at `f6e0837` under `/home/user/titles-fix` and was
told what the Lead suspected. Their returns are saved as they came,
with a last line break added: [the reader of the source](find-source.txt)
and [the runner of the replay](find-stress.txt). [The Lead's script](workflow.txt)
has every brief, with the word that names the kind of agent replaced
by `<second kind>`. It also holds the briefs of two agents that were
not back when this was written: one to mend the replay if the cause
is shown, and one to try to refute both.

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
  changed, and the replay's own trace is what missed it. The 8 stops
  of the unchanged replay have the error line and nothing else, so
  nothing shows what happened in them. The server's record comes
  from a copy of Board with a log line added, which is one more
  change beside the listening.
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

**What this means for the replay, not yet done.** The check that
stops asks the driver whether a list was fetched. The driver can
miss a fetch that happened. Either change above would keep the
driver's holding on. Neither is in the replay yet, and a change to a
check goes through its own branch and a blind review.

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

**The mend, as far as it has got.** A third agent made the first of
the two changes in the replay, in three lines, and ran both side by
side. [Its return](mend.txt) is saved as it came, with a last line
break added. The change is not in the replay yet: the agent told to
refute the cause and the change was not back when this was written.

**The Lead's miss.** The record of the first sighting says a second
would reopen it. The second came the same day and was not written
down.
