# The review of pull request 15

Pull request 15 records [the merge of pull request 14](../../trials/inheritance/reviews/pr14/README.md#the-merge),
brings [the handoff](../../NEXT.md) up to it, and saves [what two
agents found](../../trials/titles/lost-read/README.md#what-two-agents-found-on-this-machine)
about a hosted check that stops now and then. It builds nothing.
One agent reviewed it and a second tried to refute the first. This
page answers every point.

## Who read it

Two AI coding agents of the second kind, started on 15 December
2026 by [a saved script](workflow.txt), one after the other. Each
made its own clone from the remote and saw the branch at `8313725`
against `main` at `8427ab5`. Neither saw the Lead's conversation.
The second was given the first's report. Together they made 26 tool
calls in 197 seconds, by the script's own notice.

| Return | Who | What it was given | What it came back with |
| --- | --- | --- | --- |
| [review.txt](review.txt) | A reviewer | The branch, and six things to do: check the merge against its saved output, read the handoff as a Lead with no memory, hold the summary of two saved returns against the returns, read the log entry, run the handoff check, search the added lines for names and addresses | 8 defects: 4 to fix, 4 minor. The merge, the check and the search found right. |
| [refute.txt](refute.txt) | A second agent | The same, and the first report, with the job of showing each defect wrong | 7 confirmed and 1 overstated. One error in the reviewer's own report. No defect the reviewer missed. |

The returns are saved as they came, with a last line break added.
The script is saved with the word that names the kind of agent
replaced by `<second kind>`.

## What they found, and what was done

Every defect is in the Lead's summary of the two returns on the
replay's lost read. None is in the record of the merge. The Lead
held each against the saved returns before changing a page, and
each holds.

| Point | What it said | Answer |
| --- | --- | --- |
| 1, to fix | The log and the handoff said both agents lost the same read. Only the runner ran the replay. The reader of the source lost a request of its own small program. | **Fixed.** [The page](../../trials/titles/lost-read/README.md#what-two-agents-found-on-this-machine) has a paragraph on who ran what. The log entry and the handoff say which agent saw which thing. |
| 2, to fix | "Every stop that was recorded is the same" covers 21 stops. Only the 13 that were watched have the three records. The 8 of the unchanged replay have the error line alone. The server's record comes from a copy of Board with a log line added. | **Fixed.** The page says 13, says what the 8 lack, and names the changed copy of Board. |
| 3, to fix | "Jules and the two cases are not the cause" states what neither return shows, and leaves out the runner's odds. | **Fixed.** The heading now says nothing here points at them and nothing rules them out. The counts by reader and by case are there, with the runner's odds, 1 in 27 and about 1 in 18. The page adds one thing the Lead read in [the replay](../../trials/titles/replay.py): only three of its ten cases reach the line that stops. |
| 4, to fix by the reviewer, minor by the second agent | The handoff said the lost read runs "on a branch of its own", and elsewhere that there may be none. The two agents still out may not push or branch, and the handoff did not say where their work is. | **Fixed.** No branch exists and the handoff says so in both places. It names the two folders on the machine of the Lead who started those agents, and says what to do with neither a branch nor the folders. The second agent is right that the rule against branches binds the agents and not the Lead. The sentence was wrong all the same. |
| 5, minor | The page still said, in a paragraph from before, that a test "lost no request in 700 rounds". The section below it says that does not hold up. | **Fixed.** The paragraph says the Lead wrote that, that the count was never saved, and that the same program lost 10 in 700. |
| 6, minor | The section left out that slower settings lost fewer, in both returns. The hosted machine is the slower one. | **Fixed.** A point of its own with both pairs of counts. The paragraph on what neither showed now names it, with point 3, as what stands against reading the hosted stops as this loss. |
| 7, minor | The section said either change would keep the driver's holding on and left out what that costs the thing being watched. | **Fixed.** A paragraph gives the reader's account: every request stopped and let go, no browser cache, and for the second change a wait on every later check. The log entry sets it beside [Drew's second question](../../questions/operator-brief.md), which asks to be told when a measuring tool changes what it measures. |
| 8, minor | "In every lost round … in no kept round" left out that "before" was judged by a cut-off of 20 protocol messages. | **Fixed.** The cut-off is named, with the counts of both logs, and the page says being sent before is not enough: 30 rounds of one log and 19 of the other were sent before, paused and kept. |

## The reviewer's own error

The reviewer wrote that the remote has only `main` and
`handoff/after-inherit`. The second agent found `trial/invite-plan`
there as well, as [the handoff](../../NEXT.md#in-flight) says. No
answer above rests on it.

## What was not checked

By the reviewer's own list: whether every return was posted on pull
request 14, whether the Lead's folders were moved, the two agents
still at work, whether the saved returns are byte for byte what came
back, and the handoff outside the parts this change touches. The
second agent checked the defects and not the merge, the handoff
check or the search for names.

The commit that answers these points was read by the Lead alone.

## The merge

Both returns are posted on [the pull request](https://github.com/tramhq/test-track/pull/15),
each labelled with who wrote it, and so are the Lead's answers. The
hosted checks on the final commit `3934745` were read first, and
five of five had succeeded. The block in [the working rules](../../AGENTS.md#how-a-change-reaches-main)
was run once on 15 December 2026 and made `c90be4c`. [Its output](merge.txt)
is saved as written, but for the two lines the tool adds to the
commit message, each of which a note in square brackets replaces.
This section and that file were added on the branch
`titles/keep-a-route`, since the merge could not record itself.
That branch is named for a change it does not carry, as [its own
review](../pr16/README.md) says.
