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
holding of requests off just as the page asks for its list. A test
of that moment alone lost no request in 700 rounds. On 15 December
2026 four agents were asked for the cause and told to change the
replay only if they can show it. Two are back, and the next section
has what they found. The hosted stops themselves have not been
observed with anything but the replay's own line.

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

* **The unchanged replay stops here too.** Run in three of its
  cases, 300 rounds each on two cores, it stopped 8 times in 900
  with "no new list", for Lee as well as for Jules, and in all three
  cases. A copy that also listens on a second protocol session of
  its own stopped 10 times in 900.
* **Every stop that was recorded is the same.** The page asked for
  `/pins`. The server answered 200. A separate protocol session saw
  the request, the answer and the end of loading. The driver has no
  request and no response for it. So the list on the page changed,
  and the replay's own trace is what missed it.
* **The order of messages is the suspected one.** The replay holds
  one request with a route that is used once. When it lets the
  answer go, the driver turns its holding of requests off. In every
  lost round of a protocol log the page's next request was sent
  before that message, and the browser never reported it as paused.
  In no kept round of the reader's own log was that so.
* **Two changes each lost none in 2,000 rounds** of the reader's own
  small program, which lost 18 in 2,000 without them: keeping one
  other route registered for the life of the page, and registering
  the held route for good and passing later matches on.
* **Jules and the two cases are not the cause.** Here Lee lost the
  request 10 times and Jules 11, over all three cases. The replay
  checks Lee first, so a loss on Lee's page reads "Lee". Three
  hosted stops that all name Jules are too few to say more.
* **The Lead's earlier "none in 700" does not hold up.** The same
  program, copied unchanged, lost 10 in 700 on the reader's run. The
  Lead's own count was never saved.

What neither showed: a stop on the hosted machine. That the three
hosted stops are this loss is inferred from the same message at the
same line. The runner names what would settle it: the second
protocol session added to the hosted job's replay and printed when
it stops.

**What this means for the replay, not yet done.** The check that
stops asks the driver whether a list was fetched. The driver can
miss a fetch that happened. Either change above would keep the
driver's holding on. Neither is in the replay yet, and a change to a
check goes through its own branch and a blind review.

**The Lead's miss.** The record of the first sighting says a second
would reopen it. The second came the same day and was not written
down.
