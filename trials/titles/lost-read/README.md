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
replay only if they can show it. Their return will be added here
when it is back.

**The Lead's miss.** The record of the first sighting says a second
would reopen it. The second came the same day and was not written
down.
