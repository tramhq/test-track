# Three blind reviews of the quiet trial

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

A third blind reviewer read pull request 3, which moved Board's pin
and answered the nine code points. [Its seven points and the answers](#the-blind-review-of-pull-request-3)
are at the end of this page.

**What the reviews changed.** The measuring program had passed an app
it should have failed and had counted saves as crossed that ran two
seconds apart. Both are fixed and each fix has a control. Tram had
already changed both faults the finding reported, which the handoff did
not know. Board's code lost no signal and leaked nothing in any of
the three reviews. Its nine small defects were [answered in pull request 3](#what-was-done-about-the-app-code).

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
browser. A third blind reviewer then read the whole branch.
[Its report](pr3/report.txt) is saved as it arrived, and
[its points are answered below](#the-blind-review-of-pull-request-3).

| # | Done | Shown by |
| --- | --- | --- |
| F1 | The guide states the cost of each write as a test counts it. | `statements_per_write_test.go` asserts the numbers: 3 for a pin, unpin, rename, move and removal, 4 for a sign-out, 7 for a sign-in that replaces a session, 6 for a first sign-in and a password reset. The same test on the app before the signals counted 2, 2, 5, 5 and 5. |
| F2 | The reviewer's converge test is in Board's tests, with a new one where a second stream opens between a save through the other process and its relay. | Three relays made wrong on purpose. Resetting on every new stream: the converge test lost 6 of 30 rounds and the new test failed. Never resetting: the new test failed on a signal that should not have come. A delayed first read: the new test failed. The real code: 0 lost of 30. |
| F3 | A stream that closes, and a plain check whose tab closed mid-request, return no error. A session lookup that fails while the tab is still there is still returned and logged. | Before, a test that closes streams early logged 149 `controller error` lines and a test that cuts plain checks short logged 50, 156 and 194 in three runs. After, none. No such line in a full quiet run. |
| F4 | When saving a signal fails after a rename or a move, the accounts are read without the save and this process's tabs are told. | The reviewer's test, with every insert into `pin_signals` made to fail. Before: both tabs heard nothing in 2 s. After: both got the signal. |
| F5 | After 30 reads in a row that find nothing, about once a minute, the reading stream checks whether the newest signal number is below the highest one it has seen. If it is, it logs a line and starts over. Once the newest number has reached that one again it notices nothing, and a signal numbered at or below it is never relayed. The guide says to keep the rows and to restart every process after deleting rows or restoring a backup. | The reviewer's test, which deletes the rows under a connected tab. Before: nothing in 5 s. After: the signal arrives and the line is logged. It costs one more statement a minute on a process with a tab. The blind reviewer of pull request 3 showed two cases the look back misses, with [two tests](pr3/zz_pr3_test.go) that fail. With only the newest row deleted, the next rename did not reach the tab on the other process in 15 s and nothing was logged ([output](pr3/out/zz-newest.txt)). With every row deleted and the old number passed again before the look back, a rename saved in between did not reach it in 45 s ([output](pr3/out/zz-own.txt)). At the real two-second pace the tested case holds: the signal arrived after 60.0 s and the line was logged once ([output](pr3/out/zz-slow.txt)). |
| F6 | Returning to the tab and coming back online open the socket and arm the three-second timer in place of an immediate check. The socket's first signal starts the check. Since the blind review of pull request 3, if that socket closes without opening, the close starts the check at once. Submitting a form from the page stops its checks for three seconds. If the page is still there then, as after a cancelled submission, it starts over. | The reviewer's own browser script, [browser4.py](pr3/lead-runs/browser4.py), run by the Lead on the build before and after, six times each. Its printed counts were not saved. Return to the tab: 2 version reads before, 1 after. The page's own Unpin: 2 before, 1 after. The blind reviewer of pull request 3 wrote [pagecount.py](pr3/pagecount.py), which counted the same in six rounds each, and its output is saved: [before](pr3/out/f6-before.txt), [after](pr3/out/f6-head.txt). It also found what the fix cost a tab whose socket cannot open. With every socket refused, a title saved while the tab was hidden showed 0.04 to 0.08 s after the return before the fix ([output](pr3/out/blocked-before.txt)) and 3.01 to 3.06 s after it ([output](pr3/out/blocked-head.txt)), five rounds each. With the check made at once when the socket closes without opening, it showed after 0.03 to 0.09 s ([output](pr3/after/blocked-after.txt)). A return with a socket that opens still read the version once, and so did the page's own Unpin ([output](pr3/after/f6-after.txt)). |
| F7 | The guide says the older build serves a migrated database and that its `migrate` command exits 1 there. | The older build's `migrate` was run on a migrated database: the message and exit status 1. |
| F8 | The guide says a fixed message with no data. | Read. |
| F9 | The reconnect wait got a random part. It was first drawn from half the old wait up to the old wait, with the same eight-second ceiling. The blind reviewer of pull request 3 showed that a failing socket was then retried sooner. The wait is now the old one plus a random part of up to as much again: a quarter to half a second at first, doubling, 8 to 16 s at the ceiling. | Counted on Board's own page with that reviewer's [pagecount.py](pr3/pagecount.py), one run each. The dropping-socket check counts Tram's element on `/cards` and not this page, so it could not show the change. Each socket dropped after 0.3 s, in 20 s: 7 sockets and 17 version reads with no random part ([output](pr3/out/f9-drop-before.txt)), 8 and 19 with the first random wait ([output](pr3/out/f9-drop-head.txt)), 6 and 15 with the wait drawn upward ([output](pr3/after/f9-drop-after.txt)). Each socket refused, in 20 s: 7 sockets, then 8, then 6, with 6 version reads each time ([first](pr3/out/f9-refuse-before.txt), [second](pr3/out/f9-refuse-head.txt), [third](pr3/after/f9-refuse-after.txt)). Refused for 40 s: 11 sockets with the first random wait ([output](pr3/out/f9-refuse-head-40.txt)) and 8 with the wait drawn upward, the two longest waits 13.82 and 10.98 s ([output](pr3/after/f9-refuse-after-40.txt)). Twelve tabs with the line cut for 1.5 s: their first reconnects after it came back were spread over 0.126 s, then 1.785 s, then 1.045 s ([first](pr3/out/storm15-before.txt), [second](pr3/out/storm15-head.txt), [third](pr3/after/storm15-after.txt)). With the line back at once: 0.128 s, 0.127 s and 0.218 s ([first](pr3/out/storm0-before.txt), [second](pr3/out/storm0-head.txt), [third](pr3/after/storm0-after.txt)). On every build all 12 tabs began a version read within 100 ms of each other when the line was cut. |

After the fixes the whole quiet run ended inside every budget on the
agent's machine and on the hosted check, which the Lead read on the
pull request and whose log is not kept: 9 of 9 edits through the
other process with the slowest 1.95 s, and 18 of 18 saves aimed after
a relay read with the slowest 2.06 s. The control with a deaf reader
ended outside observations 4, 7 and 8, as it must. The blind reviewer
of pull request 3 ran the look back at its real two-second pace in the app's
test harness, and the signal arrived after 60.0 s. Not checked: the
look back on a deployed server, the reconnect waits with more than 12
tabs or in more than one run, and any of this on PostgreSQL.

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

## The blind review of pull request 3

On 14 December 2026 the Lead gave a third AI coding agent a clean
clone of `pin/tram-head` at `340ce83` and [a written brief](pr3/brief.txt).
It saw none of the Lead's conversation, the fixer's report or the
tables above. It was asked for defects with proof and for what it
could not check. [Its report](pr3/report.txt) is saved as it arrived
and is on the pull request. [Its programs and what they printed](pr3/out/)
are saved too. What the Lead decided, before any change was made, is
[beside them](pr3/decisions.txt).

**What it found.** No lost signal on an ordinary path. No private
title or signal reaching a signed-out or removed reader. No error
page. No run outside a budget. It rebuilt the pin-move commit byte
for byte from the two saved patches. It made the fixes of F2 to F5
wrong on purpose and watched their tests fail, all but one clause of
F3, and ran F1's test on the app from before the fix. It counted F6
in a browser and ran F7 by hand. It
repeated the whole quiet run, the deaf control, the old-app control
and both replays, and showed request U10 with Tram alone on both pins.
Then it listed seven low points. The Lead took every one as true.
Five were acted on in full and a sixth, the record, in ten parts. Of
the three notes in point 7 one was fixed and two were left as they
are, with reasons.

| # | The reviewer's point | What the Lead did | Shown by |
| --- | --- | --- | --- |
| 1 | The look back misses a numbering that went back and has reached or passed the old number. The guide said it notices. | Wording, not code. Never handing a number out twice is a larger change than the fault earns: it needs someone to delete rows by hand or restore a database under a running process, and a tab still catches up at its own one-minute check. [The guide](../../../board/PINS.md#run-more-than-one-server) now says what a running process cannot notice and to restart every process after deleting rows. So do [the finding](../../../findings/003-quiet-list.md#after-the-finding), row F5 above and the handoff's known limits. | The reviewer's [two tests that fail](pr3/zz_pr3_test.go), kept as evidence and not added to Board's tests: [newest row deleted](pr3/out/zz-newest.txt), [numbers passed again](pr3/out/zz-own.txt). |
| 2 | Returning to a tab whose socket cannot open showed a change after 3 s where it had shown at once. | Fixed in the page script. A return to the tab or the network notes that a check is owed. The new socket's first signal makes it, and so does a close without an open. | Sockets refused, tab hidden, a title saved, tab shown, five rounds each: [0.04 to 0.08 s](pr3/out/blocked-before.txt) before the code review's fix, [3.01 to 3.06 s](pr3/out/blocked-head.txt) with it, [0.03 to 0.09 s](pr3/after/blocked-after.txt) now. With only this change undone in a copy: [3.02 to 3.07 s](pr3/verify/c1-blocked-undone.txt). A tab that had a live socket before the refusals began: [3.05 to 3.08 s](pr3/after/refused-after-live-before.txt) before, [0.03 to 0.06 s](pr3/after/refused-after-live-after.txt) now. The ordinary return still reads the version [once](pr3/after/f6-after.txt). |
| 3 | The random reconnect wait: its evidence measured Tram's element and not Board's page, it retried sooner and more often, and it did not spread tabs when the server came back at once. | Fixed in the page script and in the record. The wait is now the old wait plus a random part of up to as much again, so no attempt comes sooner than before there was a random part. The two evidence cells that cited the dropping-socket check now cite counts on Board's own page. The guide says what the random part does not spread: the version read each tab makes when its socket closes, and the three-second checks. | Row F9 above has every count. Refused for 40 s: [11 sockets](pr3/out/f9-refuse-head-40.txt) before, [8](pr3/after/f9-refuse-after-40.txt) now, every wait between the old schedule and twice it. With only this change undone: [11 again, nine of the ten waits shorter than the schedule](pr3/verify/c2-refuse40-undone.txt). |
| 4 | A closed tab still leaves a server error line on the page's list read. The finding's sentence was wider than the decision. | The decision stands: Board swallows a cancelled request's error on `/pin-version` only, because doing it in every controller is Board writing the framework's error handling. The finding now says `/pin-version` and gives the reviewer's counts for `GET /pins` and `GET /cards`. Request U10 gains the reviewer's test, which shows the line with Tram alone. | [102 and 119 lines in 400 requests cut short](pr3/out/zz-own.txt). [Tram alone at the pin](pr3/out/u10.txt) and [at the old pin](pr3/out/u10-oldpin.txt). |
| 5 | One clause of the F3 fix was proved by no test. | The clause is removed. It could never decide anything, because the context it tested is the parent of the one tested beside it. The verifier then showed that the guard that stays had no test either: both stream tests passed with the whole guard gone. Board has one now, a tab that leaves while its stream is reading the signals. | With the clause gone the two older tests pass 20 runs each. With the whole guard gone the new test fails [20 of 20](pr3/after/repair-c3x-new-test.txt), and again on one CPU and beside four busy loops. With the guard it passes 20 of 20 each way. |
| 6a | The handoff said Tram "now says MySQL is first class". | Already corrected at `d98e386`, before the report arrived. The writer read Tram's words at the pin again and changed nothing. | Read. |
| 6b | The handoff's opening and one State line read as if finished work were still ahead. | Reworded. | Read. |
| 6c | This page said the nine defects waited for the next pull request, and that a blind reviewer had read the whole branch when none had. | The first sentence now says where they were answered. The second is true now and links the report. | Read. |
| 6d | Row F6 cited a browser script that was not in the repository. | [The script](pr3/lead-runs/browser4.py) is saved. Its printed counts were not kept. The third reviewer's [own program](pr3/pagecount.py) counted the same and its output is saved. | Row F6 above. |
| 6e | "Three sightings" of the abandoned request were two, and the same log line from another cause. | Corrected in the ledger and the observations. The log keeps its entry and has a dated correction under it. | Read. |
| 6f | "Nobody has recorded the line on the old pin." Both maintainers' reports had. | Corrected the same two ways. | [Report A](../reports/a-second.txt) line 99, [report B](../reports/b-second.txt) line 122. |
| 6g | Refused sockets at the new pin were recorded as 6. The reviewer counted 7. | The observations and the baselines say 6 or 7. The message of `2c4ef8b` says 6 and cannot change. | [The reviewer's count](pr3/out/flap-head.txt). |
| 6h | Runs the record leaned on were saved nowhere. | Saved under [lead-runs](pr3/lead-runs/): the patch that made the logging copy of Board, its ten runs, the twenty repeats, the 700-round program and the hosted Board job's two logs. The scratch folder's path is written `$S` in them. Not saved, and said so where cited: the printed count of the 700 rounds, and every other hosted log. [Baselines](../../../BASELINES.md#results-we-rely-on) now says what "the hosted check" means there. | [The observations](../observations.md#board-on-the-new-pin) link the file that holds each claim. The other whole runs are in the same folder. |
| 6i | The pin move also added a line to `board/.gitattributes`, listed nowhere, and the patch called "one setting" has two hunks. | The observations, the baselines and the handoff list the line. | Read. |
| 6j | "The look back is the one number that moved." Others had. | The sentence now names every number that moved, with the two this review found. | [The sentence](../observations.md#after-the-code-reviews-fixes) and [the counts it adds](../observations.md#after-the-blind-review-of-pull-request-3). |
| 7a | A second submission within three seconds let the first one's timer restart listening early. | Fixed. A submission clears the earlier timer. | Two cancelled submissions 2 s apart, three rounds: the next socket came [1.0 s](pr3/after/resubmit-before.txt) after the second before, [3.0 s](pr3/after/resubmit-after.txt) now, and 1.0 s again [with the change undone](pr3/verify/c4-resubmit-undone.txt). |
| 7b | After the handshake every error but a failed session lookup is dropped, a failed write to a tab that is still there among them. | No change. A failed write cannot be told from a tab that left. The socket closes either way and the page's close handler checks and reconnects. A log line here would be the noise F3 removed. The gap underneath is request U10. | Read only, by the reviewer and by the Lead. |
| 7c | A handshake in flight when the server is told to stop now gets an empty 200 where it got a 500. | No change. The handshake fails either way and the page tries again. Recorded here as a known difference. | Read only. |

### How the answers were made and checked

The Lead wrote the decisions first. Then six agents worked from
[written briefs](pr3/answers-briefs.txt), and none saw the Lead's
conversation. [What each returned](pr3/answers-returns.txt) is saved
as it arrived.

* **A fixer** made the code changes and counted Board's page with the
  reviewer's program, then ran the whole quiet run, the deaf control,
  both replays and Board's checks. [What it ran and printed](pr3/after/).
* **An auditor** of a second kind of agent read the record and nothing
  else. It confirmed the reviewer's read claims, one of them in part, and
  listed 46 places that made a corrected claim, more than the report
  named.
* **A verifier** of that second kind was given the fixer's claims and
  told to show where they were false. It undid each change alone in a
  copy and ran the count that should move. For three the count went
  back. The fourth, the removed clause, has no count that can move. For point 5 it
  showed the Lead's own brief was wrong: the brief said a test proved
  the guard that stays, and none did. [Its programs and output](pr3/verify/).
* **A second fixer**, given the first one's return and the verifier's,
  wrote the missing test. **A second verification** saw it fail
  without the guard, repeated the hunt for new defects and found none.
* **A writer** applied the decisions to the pages, taking each number
  from a saved file. The Lead then wrote this section, the handoff and
  the log entry.
* **Two critics** of the second kind then read the answers against
  the report, the saved output, the code and the handoff, from a clean
  clone. They named 27 places, some twice. All but two were changed.
  The two came from how the Lead made their clone, which [the log](../../../LOG.md)
  explains. [Their briefs](pr3/critics-briefs.txt) and [what they returned](pr3/critics-returns.txt).

After the changes the whole quiet run ended [inside every budget](pr3/after/measure-full.txt):
1 list read, 1 session lookup, 30 relay reads and one look back in a
quiet tab-minute, 9 of 9 edits through the other process with the
slowest 1.98 s, and 18 of 18 saves aimed after a relay read with the
slowest 2.07 s. The control with a deaf reader ended outside
observations 4, 7 and 8.

**Where the result differed from the decision.** The decision said the
new wait copies Tram's own element. It copies the random part. Tram's
element stops doubling at four seconds, so its longest wait is 4 to
8 s and Board's is 8 to 16 s. The Lead kept Board's: a tab without a
socket still checks every three seconds, so the price is a socket that
returns later and not a stale list. The decision also said the random
part does nothing when the server is back at once. With the first wait
now 250 to 500 ms, twelve tabs came back spread over 0.218 s where
they had been within 0.128 s, in one run.

**Not checked.** A real tab switch and a real loss of network: both
were imitated by setting the page's hidden flag and sending the
browser's events by hand. A socket that neither opens nor closes.
Another browser, HTTPS, a real proxy, a third process, PostgreSQL. The
many-tab counts are one run of 12 tabs each. The look back was run at
its real pace in the test harness and not on a deployed server.

**One thing the Lead did that the reviewer could have tripped on.**
While the reviewer worked, the Lead ran a fetch in the shared clone of
Tram that moved that clone's `origin/main` to `ef08e5aa4c76`. The
reviewer read Tram by pinned revision, so nothing in its report
depends on it. The brief for the next reviewer names a revision and
the Lead leaves a shared clone alone while one is being read.
