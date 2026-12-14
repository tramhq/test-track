# Baselines

What we compare against. Each row gives a result, the conditions, the
command and the last time someone saw it hold. Write the row and its
budget before measuring. Record a repeat by adding to **Last verified**.
Keep misses. The detail stays with each trial's observations.

## Pins

| Pin | Revision | Declared in |
| --- | --- | --- |
| Tram pin | `7ecde694adb9`, resolved as `v0.0.0-20261214014847-7ecde694adb9` | [bin/try-tram](bin/try-tram) and [board/go.mod](board/go.mod) |
| Fizzy reference | `64df0b6fdd34` | [trials/pins/replay-fizzy](trials/pins/replay-fizzy) |
| Board | `c32db1f` is the app the third finding measured. Before the quiet trial it was `3d5b09c`, and the trial's saved patches apply to that. The branch `pin/tram-head` then moves the pin at `2c4ef8b`, which regenerates five models and the router and changes two names in one hand-written file, answers a code review's nine points at `477507a`, and answers the four code points of the blind review of pull request 3 at `672d8da`. `git log -1 --format=%h -- board` names the latest, `5ffaaf2`. That commit reworded three lines of the guide `board/PINS.md` and changed no code. | [board/](board/) |

Moving the Tram pin is a decision for [the log](LOG.md). Try a newer
Tram in a disposable copy first. [The handoff check](AGENTS.md#keep-it-recoverable)
fails when the three places that name the pin disagree.

## Results we rely on

The first runs used Linux amd64, Go 1.26.12 and 1.27.5, Python 3.12.14,
Playwright 1.62.0 and full Chromium 156.0.8078.79. The inheriting Lead
repeated them on 13 December 2026 from a clean checkout at `cb6ad51`
with Go 1.26.12, Python 3.13.18, Playwright 1.62.0 and Chrome for
Testing 158.0.8127.88. **Repeated** below means that second run. **The hosted
check** means the Lead read the result on the pull request's checks
page. Those logs expire and are not saved here, except [two of the Board job](trials/quiet/reviews/pr3/lead-runs/).

| Result | Baseline | Repeat it | Last verified |
| --- | --- | --- | --- |
| Evaluator controls | Five checker tests pass offline. | `python3 -m unittest discover -s trials/pins -v` | Repeated. |
| Fresh app from the pin | Starter generates, verifies its pin and passes its tests. | `./bin/try-tram` | Repeated in 38 s. An agent ran it at the new pin on 14 December 2026 and the hosted check runs it on every pull request. |
| Board on SQLite | Module verification, generation check, app tests, vet and race detector pass. | [Board checks](trials/titles/README.md#run-board) | Repeated on Go 1.26.12. Go 1.27.5 and PostgreSQL 17.12 were first-run only. Again on Board `c32db1f` with Go 1.26.12. Again at the new pin on 14 December 2026. The race detector ran there in an agent's disposable copy, not on the branch. Again with the review's fixes, by the Lead on the branch without the race detector and by an agent with it. Again after the answers to the review of the whole branch, with the race detector, by three agents in turn ([the last](trials/quiet/reviews/pr3/verify/v2-board-checks.txt)). |
| Nine fresh pin lists | All match live and across restarts. Two faulty copies are rejected. | `trials/pins/replay.py` | Repeated. Again on Board `c32db1f`, 14 December 2026. Again at the new pin with the review's fixes, in an agent's run and in the hosted check. |
| Back after access changes | Eight real restores refresh with scripts. The same eight are stale without scripts. | `trials/pins/history.py`, then `--no-javascript` | Repeated on Chrome 158. Firefox and WebKit were first-run only. With scripts, again on Board `c32db1f`, where the check passes but prints five restores and three fresh loads of `/pins`. Back now loads My pins again where it used to restore it. A verifier noticed on 14 December 2026. The Lead's run had passed without reading the lines. Why is not established. |
| Delayed titles | Ten cases pass. A sender that froze its recipients is rejected. A late confirmation can show the earlier title briefly. | `python -m trials.titles.replay` | Repeated on Chrome 158, brief display seen. Other engines first-run only. Again on Board `c32db1f`. Again at the new pin with the review's fixes, in an agent's run and in the hosted check. The hosted run [failed once](trials/quiet/observations.md#board-on-the-new-pin) on the pin move's commit and passed when repeated. |
| A waiting job reads at execution | One reader left when the job runs. | `go -C board test -count=1 ../trials/titles/queue_test.go` | Repeated. |
| Heap per 32-pin list read with 64 KiB bodies | `62b229a` median 2,111,973 B. `43655a2` 11,296 B against a 65,536 B budget. | [Allocation recipe](trials/titles/observations.md#cost-of-an-unchanged-list) | Repeated. 2,111,990, 2,111,951 and 2,111,916 B, then 11,296 B three times. |
| A quiet visible tab, old app | Board `3d5b09c`: 19 requests to `/pin-version` in 60 s, no list download, three runs. An edit through a second process arrives. By source each check is one session lookup and one list query. No profiler ran. | `BOARD_APP=<copy of 3d5b09c>/board python -m trials.titles.idle` | Repeated. 19, 19 and 19. One unchanged check preceded the changed one each time. On Board `c32db1f` the same run gave 1, 1 and 1 on 14 December 2026. |
| A quiet tab, counted at the database, old app | Board `3d5b09c`: 19 list reads and 19 session lookups in 60 s for one tab, 159 for eight, none with no tabs. The reader's process ran them all. Edits through either process showed within 3 s. A reader that never checks again is rejected. | `.local/browser/bin/python -m trials.quiet.measure --app <copy of 3d5b09c>/board --only quiet --only tabs --only empty`. It ends outside budget 1, as it should. | First run on 13 December 2026, Go 1.26.12 and Chrome 158. Confirms by measurement what the row above read in source. A blind reviewer repeated it on 14 December. The hosted check now runs the first part and requires it to fail. |
| A quiet list on two processes | Board `c32db1f`: 1 list read, 1 session lookup and 30 relay reads in a quiet tab-minute, all on the reader's process. 8, 8 and 30 for eight tabs. None with no tabs. Saved through the other process: 9 of 9 within the 6 s budget, slowest 1.97 s. Signed out through the other process: list gone in 1.92 s. A direct SQL write shows at the one-minute check. Saves timed to land just after a relay read, the slowest moment: 18 of 18 shown, slowest 2.07 s. | `.local/browser/bin/python -m trials.quiet.measure`, then `--only direct --direct-wait 75` | First run on 13 and 14 December 2026. Ends inside every budget. A reader that never checks again is rejected on this Board too. A blind reviewer repeated the whole run on 14 December and got the same counts. The hosted check runs it on every pull request. **At the new pin**, 14 December: the same counts, 9 of 9 with the slowest 1.97 s, signed out in 1.87 s, phase 18 of 18 with the slowest 2.07 s. **With the review's fixes**, the same day: 1 list read, 1 session lookup, 30 relay reads and one look back at the signal numbers in a quiet tab-minute. 9 of 9 with the slowest 1.95 s, phase 18 of 18 with the slowest 2.06 s, in an agent's run. **After the changes that answer the blind review of pull request 3**, the same day: the same counts, 9 of 9 with the slowest 1.98 s, signed out in 1.88 s, phase 18 of 18 with the slowest 2.07 s, in an agent's run ([output](trials/quiet/reviews/pr3/after/measure-full.txt)). |
| Two saves at the same moment, in the browser | Two cards on one reader's list renamed through both processes, the two updates at most 54 ms apart. Neither reader is stale past 6 s. | `.local/browser/bin/python -m trials.quiet.measure --only crossed` | 24 pairs in three runs on `c32db1f` on 14 December 2026. The program showed all 24 crossed. Slowest reader 1.94 s. An earlier count of 48 pairs and 3.61 s came from a program that [did not check the saves crossed](trials/quiet/observations.md#two-saves-at-the-same-moment). Some of those ran two seconds apart. At the new pin, one run: 8 of 8 crossed, at most 38 ms apart, slowest reader 1.96 s. |
| Two saves at the same moment, on Tram's SQLite connection | **At the new pin** no save fails in 20 arranged pairs, whether the transaction reads first or not. Through connections opened the way the earlier Tram opened them, one save fails in each of 20 pairs with `database is locked`. That third case is the control. If it stops failing, the test has stopped crossing. | `go -C board test -count=1 -v ../trials/quiet/crossed_test.go` | 14 December 2026, twice at the new pin: 0, 0 and 20 of 20. **At the old pin** the read-then-write case failed in 20 of 20 pairs, in nine runs on one CPU and on four. The test's first form left the crossing to chance: 155, 192 and 199 of 400 saves failed on four CPUs and almost none on one. |
| Tram's stream element on a dropping socket | **At the new pin** 6 or 7 sockets and as many snapshots in 20 s when each socket drops 0.3 s after it opens. 6 or 7 attempts when each is refused. At the old pin 37 and 37, and 7 when refused. The check loads `/cards` and counts Tram's own element. It says nothing about Board's My pins page, which has its own script and the row below. | `python -m trials.quiet.flap --app board --after 0.3`, then `--after 0` | Old pin: one run each on 13 December 2026, and a reviewer's on the 14th. New pin: 7, 7 and 6 on 14 December 2026, by the Lead on the branch. Two agents had counted 6 and 7 in disposable copies. The blind reviewer of pull request 3 counted 7 and 7 dropped and 7 refused at the new pin, and 37 dropped and 7 refused at the old one ([output](trials/quiet/reviews/pr3/out/)). An agent later counted 6 dropped at the new pin ([output](trials/quiet/reviews/pr3/after/flap.txt)). The message of `2c4ef8b` says 6 when refused and cannot change. |
| Board's My pins page when its socket fails | **After the changes that answer the blind review of pull request 3**: 6 sockets and 15 version reads in 20 s when each socket drops 0.3 s after it opens, 6 and 6 when each is refused, and 8 sockets in 40 s of refusals. A return to a hidden tab whose sockets are refused shows a title saved meanwhile in 0.03 to 0.09 s. A return with a socket that opens reads the version once. **Board `477507a`**: 8 and 19 dropped, 8 and 6 refused, 11 sockets in 40 s, 3.01 to 3.06 s on that return, one version read. **Board `2c4ef8b`**: 7 and 17 dropped, 7 and 6 refused, 0.04 to 0.08 s on that return, two version reads. The 40 s count was not run there. | `PYTHONPATH=<this checkout> .local/browser/bin/python trials/quiet/reviews/pr3/pagecount.py f9 --app <this checkout>/board --after 0.3`, then `--after 0`, `--after 0 --watch 40`, and the cases `blocked --rounds 5` and `f6 --rounds 6` | One run each on 14 December 2026: the two commits by a blind reviewer, the changed code by an agent, four of the counts again by a second agent, and those four once more by a third. [The table and the saved output](trials/quiet/observations.md#after-the-blind-review-of-pull-request-3). |
| Binary rollback with an open tab | New tab follows the rename, old server's unpin is seen, both writes survive restart. | [Rollback recipe](trials/titles/README.md#repeat-the-rollback) | Repeated. Again from Board `c32db1f` back to the older build, across the new migration. |
| Tram source upgrades in a disposable copy | `4c2061f34de3` and `fc37cfcda2e2` changed module files only. `46ec0ae78252` needed the two-column menu read from `2206469` and rewrote the schema dump. `35023b1de938` passed after that. | [Upgrade recipe](trials/titles/observations.md#rollback-has-two-parts) | Extended to `8851fe55dd89`. Migration, generation, app tests, job test and vet passed with no edit. Browser cases were not run on that build. Board itself then moved to `7ecde694adb9`. That took regeneration and two renamed names in `app/models/pin_signals.go`, from the same rename as `46ec0ae78252`. It also took one setting in Board's statement counter and one line in `board/.gitattributes` for the new generated file. |
| Fizzy under four cleanup schedules | Nine lists match. Moving the card back leaves both pins, one or neither. | `trials/pins/replay-fizzy /path/to/fizzy` | First-run only. Needs Ruby 4.0.10. The inheriting Lead's machine had 3.3.6. |
| Fizzy title messages | One edit sends two replacements per reader, one after a prior watch, three after two waiting edits. | Same command | First-run only. |
| Saved data from the first app | Three pins, four cards, three boards and five memberships survive the second migration and an older reader. | [Saved-state recipe](trials/pins/observations.md#repeat-the-saved-state-check) | First-run only. Manual. |

## External revisions

Every revision of another project that our pages cite. The handoff
check rejects a hash that is neither a commit here nor on this list.

| Project | Revision | Why we cite it |
| --- | --- | --- |
| [Tram](https://github.com/tramhq/tram) | `48de5321250d36b72c17d9c306bd8b9286251962` | The pin until 14 December 2026. The first three findings ran on it. |
| Tram | `4c2061f34de3d37be3bb857ad0738302d5f9730c` | Upgrade tried from `5a639c1` |
| Tram | `fc37cfcda2e2d58eebe235513a260b1ab79bdbde` | Upgrade tried from `8ed3f3c` |
| Tram | `46ec0ae782523ee2c692a02406829f187d874391` | Upgrade that renamed a generated reader |
| Tram | `35023b1de938c6636b8f5ca13e0ccdaf684c0bdc` | Upgrade repeated later the same day |
| Tram | `8851fe55dd8914d69ce0b699757a9b8822379d12` | Public `main` when the Lead changed. Upgrade repeated. |
| Tram | `fe6b9636b8101c3163cde1f85443d9ed197a5955` | Merge that slows `<tram-stream>` after a short-lived connection. Answers request U3. |
| Tram | `4cae230c7b337a73cc1dd919d7f597dab11dce97` | Merge that takes the SQLite write lock as a transaction begins. Answers request U4. |
| Tram | `7ecde694adb97a70bc272eeed1f4463cb93c98f6` | The pin from 14 December 2026. Public `main` early that day. |
| Tram | `7d244c209abfe1b5c565b95a1cedcae8e5028d42` | Public `main` when a reviewer looked later that day. Not run. |
| Tram | `d7e3cb16f4c7dd67658d1c26b67326bc3ce1fca2` | Merge that counts SQL calls in a controller test. Answers part of request U9. Read, not run. |
| Tram | `165bc64763396e5511d2d24eb1414a45273ff4eb` | Merge that sets Tram's direction for running several copies of one binary. Read, not run. |
| Tram | `ef08e5aa4c7665ddb220614ed0a48a9d65f8cc16` | Public `main` when the Lead looked again on 14 December 2026, 29 commits after the pin. Read, not run. |
| Tram | `f43e7fb85be7c7468ff2cb1671971ed141af0f2b` | Public `main` when the Lead looked a third time on 14 December 2026, 54 commits after the pin. Its decision D157 links finding 003. Read, not run. |
| Tram | `51b2e6a145e726df4af32e7afb06df2e536b4eae` | Merge that tells a cancelled request from a controller failure in the server log. Answers request U10. Read, not run. |
| Tram | `eadf53f8e1ceac38a086d5c379bd75b877752ee0` | Merge that queues a job for one record. Bears on I3. Read, not run. |
| Tram | `eac4f7b90da018ef1120c525a67a92f1485694d1` | Public `main` when the Lead looked a fourth time on 14 December 2026, 75 commits after the pin. Its decision D164 links U10's test. Read, not run. |
| [Fizzy](https://github.com/basecamp/fizzy) | `64df0b6fdd348923989161c127be383ab020779c` | Rails reference |
| Rails | `439aad5ac9b0` | Locked by Fizzy at that revision |
