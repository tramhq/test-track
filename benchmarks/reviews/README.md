# The blind review of the comparisons page

[The page](../README.md) · [The vision](../../VISION.md#how-far-can-one-binary-and-a-database-take-us) · [Lead's log](../../LOG.md)

Pull request 4 brought Drew's change to the vision into this
repository. A blind reviewer read it on 14 December 2026, an AI coding
agent with [this brief](brief-pr4.txt) and nothing else. Its
[report](pr4.txt) is saved as returned. Reports are plain text because
[the handoff check](../../AGENTS.md#keep-it-recoverable) reads every
hexadecimal word in a Markdown page as a commit.

The first commit of the pull request is Drew's patch and nothing else.
[The patch as given](as-given.patch) is saved here, and
`git diff --full-index 99a2919 f10cecc` prints it byte for byte.

## What the Lead did with each point

The vision's own text is Drew's and was not touched. The comparisons
page is method, which is the Lead's to keep sound, so five points
changed it. Each change adds a guard. None removes anything Drew
wrote.

| # | The reviewer's point | Answer |
| --- | --- | --- |
| 1 | A copy that tells only its own readers loses no write and leaks nothing, does less work and would look faster. The method ruled out a capacity claim only for lost writes or broken isolation. | Accepted. An open list that misses another copy's change past the quiet trial's budget now rules a claim out too, and all three are checked at every replica count. This is the first round's own failure, so the method has to be able to see it. |
| 2 | The page asked for less than the vision does before measuring, and read as if a capacity claim stands unless writes are lost. | Accepted. A plan now names the machine and the baseline, each step is repeated with its misses kept, and the page quotes the vision: a small synthetic trial cannot establish production capacity. |
| 3 | The proposed trial needs PostgreSQL browser runs, a balancer and HTTPS, which the repository lacks, and separate machines or paid services need Drew's yes. A new Lead could read it as authorised and runnable. | Accepted. The proposal now opens by saying it has not run, what must be built first and what needs Drew. |
| 4 | One rename at a time will not find the fault Board's guide warns of on PostgreSQL, a signal that commits late. | Accepted. The proposal now asks for saves at the same moment through both copies and saves timed just after the relay has read. |
| 5 | The handoff's In flight section was false. It still said pull request 2 was open and `pin/tram-head` was not on the remote, and it did not name this branch. | Accepted. In flight now names both branches and says how the second to merge is settled. The stale text came from `main`, where the other branch is to correct it. The Lead should have corrected it here before opening the pull request. One detail of the report is an artifact: `fix/code-points` was never on the remote. The reviewer's clone was made from the Lead's local checkout and carried a local branch along. `git ls-remote --heads origin` lists `main`, `pin/tram-head` and `vision/benchmarks`. Reviewer clones are made from the remote from now on. |
| 6 | The log calls the slow-read probes saved while the handoff says that run is not in the repository. | Accepted. The handoff now links the saved probes, with the wording the other branch already has. |
| 7 | Three statements in the Lead's log entry say more than the repository holds. | Accepted. The entry gains a correction: not every number in the quiet trial is a user action, the nine review points are about Board's code and not only its relay, and the command check was the Lead's own. [Its output](lead-run.txt) is saved here. It ran on `main` at `99a2919`. The reviewer repeated it and got the same. |
| 8 | The command under "Start with My pins" runs four cases and leaves out the quiet minute's database work and the worst-case timing. The rule that a proposal has not run sat far from the proposal. | Accepted. The page says what the command leaves out, and the rule now opens the proposal. |

The reviewer found the links, the first-round numbers and the command
sound, and no contradiction between the new section and the rest of
the vision.
