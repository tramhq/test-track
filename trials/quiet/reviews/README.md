# Two blind reviews of the quiet trial

[Trial](../README.md) · [Observations](../observations.md) · [Finding](../../../findings/003-quiet-list.md) · [Handoff](../../../NEXT.md)

On 14 December 2026 the Lead started two AI coding agents as blind
reviewers of [pull request 2](https://github.com/tramhq/test-track/pull/2).
Each got a clean clone at `863b5b6` and a written brief. Neither saw
the Lead's conversation, the maintainers' reports or the conclusion the
Lead hoped for. Each was asked for defects with proof.

| Reviewer | Brief | Report as it arrived |
| --- | --- | --- |
| Everything outside `board/` | [brief-evidence.txt](brief-evidence.txt) | [evidence.txt](evidence.txt) |
| `board/` only | [brief-code.txt](brief-code.txt) | [code.txt](code.txt), with [four tests](code-tests/) that prove its points |

Both reports are also on the pull request. A report is advice. The Lead
decides, and this page says what was decided for each point.

**What the reviews changed.** The measuring program had passed an app
it should have failed and had counted saves as crossed that ran two
seconds apart. Both are fixed and each fix has a control. Tram had
already changed both faults the finding reported, which the handoff did
not know. Board's code lost no signal and leaked nothing in either
review. Its nine small defects wait for the next pull request.

## Everything outside the app

| # | The reviewer's point | What the Lead did |
| --- | --- | --- |
| F1 | Public Tram had fixed both reported faults before this branch's last commits. The handoff still asked Drew whether to send them and built the next trial on one. | Accepted. The [ledger](../../../findings/upstream.md#requests) marks U3 and U4 answered and never sent. The Tram commits are registered. The finding has a dated note. The handoff now moves the pin first and asks a new question after it. A second agent's [run on the newer Tram](../observations.md#public-tram-a-few-hours-later) is saved. |
| F2 | The handoff described the state before the pull request existed. | Accepted. **In flight** and **Waiting on Drew** are rewritten to be true on `main` after the merge. The finding no longer says no hosted check ran. |
| F3 | The `crossed` case never checked that its two saves ran together. Six of the reviewer's 32 pairs ran two seconds apart and still counted. The reviewer found the cause: a click on a page that is not the front tab of its browser context returns one or two seconds late. | Accepted, and it closes an open question. The second editor now has its own context. The program prints the gap between the two saves and judges only pairs that crossed. In three runs afterwards 8 of 8 pairs crossed each time, at most 54 ms apart, and the slowest reader took 1.94 s. With the old arrangement put back, 6 and 7 of 8 crossed and the rest ran two seconds apart. The earlier 48 pairs cannot be sorted into crossed and not, and the record now says so. |
| F4 | Observation 1 knew the list read by how its SQL is spelled. An old app with one quoted table name polled 19 times a minute and passed. | Accepted. This was the most serious. The program now stops when the page loads produce no statement it recognises as a list read. The hosted job also runs the old app and requires it to fail observation 1. The reviewer's own counterexample now stops with "cannot recognise this app's list read". The unchanged old app still prints 19 and fails. |
| F5 | Observation 8 passed when a private list stayed on screen after sign-out. | Accepted. A list that stays now fails the observation. The control with a reader that never checks again now fails observation 8, and Board passes it. This is a change to the plan and [the plan says so](../README.md#changed-after-the-plan-was-committed). |
| F6 | The hosted job would stop before measuring on a cold module cache. A moved pin makes the cache cold. | Accepted. The program downloads the module first and checks the file it patches is there. With an empty module cache the old program stopped with the reviewer's error and the new one measured. |
| F7 | `crossed_test.go` failed on one CPU with the message meant to announce a change in Tram. | Accepted. Each side now waits for the other to have read before it writes, so every pair crosses. One save fails in 20 of 20 pairs, in nine runs on one CPU, with one Go thread and on four CPUs. Three runs on four CPUs had passed before by luck of scheduling. |
| F8 | "Under 2 s" was not true at the worst case. The reviewer timed 18 edits to land just after a relay read. All took more than 2.00 s and the slowest 2.06 s. | Accepted. The finding and handoff say about two seconds, 2.07 s at worst. The reviewer's timing is now a case in the program. Four runs gave 18 of 18 shown each time, slowest 2.06 to 2.07 s. |
| F9 | Two links in the plan led to the handoff, which now describes a later trial. | Accepted. Both point at the handoff as it stood at `48535b6`. |
| F10 | The trial folder held no brief and no maintainer's report. | Accepted. All were recovered from the Lead's session and [saved](../observations.md#what-each-agent-was-given-and-what-it-reported), with the brief that the model's safeguards stopped. |
| F11 | Eight small disagreements between passages. | Accepted, each one. The plan no longer claims four later changes. "Almost half its pairs" was wrong, because each crossed pair fails one of two saves. Board streams now, so the reconnect check needs no patched copy. A heading said four reconnects a second where the table shows about two. The socket code was about 80 lines at first and is 96 in Board. Requests are counted by path, not by server. The run commands name the Python that has Playwright. The handoff no longer names a reviewer of the trial that did not exist. |
| F12 | A prepared statement would be counted as nothing. A failure while starting the servers would leave them running. | Accepted. The program stops when a process has prepared a statement, proved on a copy that prepares its list read. Board and Tram prepare none. Starting the servers now cleans up after a failure, proved by breaking sign-in on purpose. |

The reviewer also listed what it checked that held. Every number in the
finding that it repeated came out the same, on Board and on the old
app, with both controls.

## The app code

The reviewer found no lost signal, no private content on the socket, no
delivery after a session ends and no harm to an existing database. It
called all nine points low severity. The Lead agrees with each and
fixed none of them in pull request 2. Every number in the finding was
measured on Board `c32db1f`. Changing the page script or the relay
there would have left those numbers describing code that no longer
runs. The fixes went to the next branch, `pin/tram-head`, after its
pin move, where the whole run was repeated. [What was done](#what-was-done-about-the-app-code)
is below the table.

| # | The reviewer's point | What happens on `pin/tram-head` |
| --- | --- | --- |
| F1 | The guide understates what a write costs. A pin, rename, move or removal costs one more statement. A sign-out and a replaced sign-in cost two more. | Correct the guide. The [finding's price](../../../findings/003-quiet-list.md#the-price-of-this-choice) carries the reviewer's count already. |
| F2 | The app's tests still pass with a relay that loses signals. | Adopt the reviewer's test, which failed the broken relay in 3 of 30 rounds. Add the case where a second stream opens between a save and its relay. |
| F3 | Ordinary stream closes write error lines to the log. | Return quietly when the request has ended, in both places. |
| F4 | When saving a signal fails, a rename or move tells nobody, even on the same process. | Read the accounts without the save and tell this process's tabs. |
| F5 | If the signal numbering goes backwards, as after a restore, a process stops relaying and says nothing. | Start again when the highest number is below the one seen, and say in the guide that servers restart after a restore. |
| F6 | The page reads twice on returning to the tab and after its own Unpin. | Open the socket and arm the quick timer instead of checking at once. |
| F7 | After the migration the old build serves, but its `migrate` command refuses to run. | Say so in the guide. A deploy step that always migrates will fail on rollback. |
| F8 | "A signal is an empty message" is not literal. It is 88 bytes. | Say a fixed message with no data. |
| F9 | Every tab reconnects at the same moment after a restart. | Add a random part to the wait. |

### What was done about the app code

Done on `pin/tram-head` in a commit of its own, after the pin move, so
that a changed number belongs to one or the other. An AI coding agent
wrote the change to a brief from the Lead. The Lead read the diff, ran
Board's checks on the result and counted the page's requests in a
browser. A second blind reviewer then read the whole branch.

| # | Done | Shown by |
| --- | --- | --- |
| F1 | The guide states the cost of each write as a test counts it. | `statements_per_write_test.go` asserts the numbers: 3 for a pin, unpin, rename, move and removal, 4 for a sign-out, 7 for a sign-in that replaces a session, 6 for a first sign-in and a password reset. The same test on the app before the signals counted 2, 2, 5, 5 and 5. |
| F2 | The reviewer's converge test is in Board's tests, with a new one where a second stream opens between a save through the other process and its relay. | Three relays made wrong on purpose. Resetting on every new stream: the converge test lost 6 of 30 rounds and the new test failed. Never resetting: the new test failed on a signal that should not have come. A delayed first read: the new test failed. The real code: 0 lost of 30. |
| F3 | A stream that closes, and a plain check whose tab closed mid-request, return no error. A session lookup that fails while the tab is still there is still returned and logged. | Before, a test that closes streams early logged 149 `controller error` lines and a test that cuts plain checks short logged 50, 156 and 194 in three runs. After, none. No such line in a full quiet run. |
| F4 | When saving a signal fails after a rename or a move, the accounts are read without the save and this process's tabs are told. | The reviewer's test, with every insert into `pin_signals` made to fail. Before: both tabs heard nothing in 2 s. After: both got the signal. |
| F5 | After 30 reads in a row that find nothing, about once a minute, the reading stream checks that the newest signal number is not below the one it has seen. If it is, it logs a line and starts over. The guide says to keep the rows and restart after a restore. | The reviewer's test, which deletes the rows under a connected tab. Before: nothing in 5 s. After: the signal arrives and the line is logged. It costs one more statement a minute on a process with a tab. |
| F6 | Returning to the tab and coming back online open the socket and arm the three-second timer in place of an immediate check. Submitting a form from the page stops its checks until the page leaves. | The reviewer's own browser script, run by the Lead on the build before and after, six times each. Return to the tab: 2 version reads before, 1 after. The page's own Unpin: 2 before, 1 after. |
| F7 | The guide says the older build serves a migrated database and that its `migrate` command exits 1 there. | The older build's `migrate` was run on a migrated database: the message and exit status 1. |
| F8 | The guide says a fixed message with no data. | Read. |
| F9 | The reconnect wait is half fixed and half random, with the same eight-second ceiling. | Read. The dropping-socket check still counts 7 in 20 s. The spread across many tabs was not measured. |

After the fixes the whole quiet run ended inside every budget on the
agent's machine and on the hosted check: 9 of 9 edits through the
other process with the slowest 1.95 s, and 18 of 18 saves aimed after
a relay read with the slowest 2.06 s. The control with a deaf reader
ended outside observations 4, 7 and 8, as it must. Not checked: the
look back at its real one-minute pace on a running server, and any of
this on PostgreSQL.

The reviewer checked far more than it faulted. Two real processes took
3,995 pins and 1,041 renames in 12 seconds with no error page and no
signal number skipped. The fixture tests passed on PostgreSQL 16 with
one process.

## Also found on the way

The agent that [ran Board on a newer Tram](../observations.md#public-tram-a-few-hours-later)
noticed two things outside its task.

* The Back check passes on Board `c32db1f` but no longer prints eight
  restores. It prints five restores and three fresh loads of `/pins`.
  The Lead had run it, seen it pass and recorded "again on Board
  `c32db1f`" without reading the lines. [Baselines](../../../BASELINES.md#results-we-rely-on)
  now says what it prints. Why Back loads My pins afresh is not
  established.
* A test of the handoff check failed about one run in thirty. The Lead
  had found and fixed that at `b8e07ad`, after the agent's clone was
  made.

## What the Lead would do differently

Three agents measured timings on one four-core machine at once. One
reviewer ran CPU loops while another timed saves, and said so. The
fixes to the measuring program were proved afterwards by one agent, and
the hosted check repeats the whole run on a machine of its own. Next
time each brief says what else is running, and timing runs take turns.
