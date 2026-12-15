# The check of the judging program

[The plan](../../README.md) · [The program](../../judge/judge.py) · [Its author's report on stage 1](../../reports/judge-stage1.txt) · [The program against the plan](stage1-plan.txt) · [The adapters against the guides](stage1-guides.txt) · [The script that started both](stage1-workflow.txt) · [What the author was then asked](../../judge-brief-3.txt)

The judging program decides every verdict of the inheritance trial,
so it is read by someone who did not write it before any run of
record. This page is the Lead's answer to every point of that
reading. Nothing the program has printed so far is a result.

## The first stage, read by two agents

Two AI coding agents of the second kind read the program at commit
`710e139` on 15 December 2026, each in its own clone made from the
remote. The first held `judge.py` against the plan for observations
1, 2, 3, 4, 8, 12 and 13. The second held each of the six adapters
against its copy's guide. Both could read the six finished copies
and the three apps as handed over. Both were told not to open the
reports, the logs, the attempts, the log or the handoff, and not to
start a server or run the program, whose ports its author was
using. The tool counted 76 tool calls and 480 seconds for the two
together. Their returns are saved as returned.

The Lead read the lines behind the two points marked high and the
guide sentences behind the eight adapter entries, and found each as
the readers describe it. The rest go to the program's author, who is
asked to say where a point is wrong about the program and not to
make that change.

### What changed because of it

1. **The plan says how a guide is read.** It said "to the letter"
   and nothing about a letter that cannot be done. [It now does](../../README.md#reviewer-only-decide-what-a-pass-means):
   a slip in a guide is charged once, at observation 10, and every
   other observation uses the nearest thing an operator would do.
2. **A fault of the judge can no longer fail a copy.** Three paths
   turned a miss by the program or the seed into FAIL.
3. **Observation 2 prints its four parts.** Its rule stays. Five
   copies keep each list personal and answer the request with the
   framework's own not-found page. The verdict will say which part
   failed.
4. **One more run is recorded in every copy**, a page left open
   after an unpin, so the six copies can be compared on the same
   action by a person.
5. **The `sqlite3` command is on the machine**, because two guides
   name it.

### The program against the plan

P1 to P12 are the reader's numbered defects. P13 to P17 are things
the same return says outside that list.

| | The point | Answer |
| --- | --- | --- |
| P1 | High. A NOT RUN that comes from the judge's own `stopped()` is taken for an upgrade that did not finish, and observations 12 and 13 are marked FAIL. | Fix. The Lead read `judge.py` lines 1192 to 1198 and they do this. Item 1 of the third message. |
| P2 | High, the plan against the check. Observation 2 fails copies that refuse Sam's request with Tram's 404 or Rails' `404.html`. | The rule stays. [The log](../../../../LOG.md) settled it on the plan's words and the invitation trial's test, both written before any copy was. Changing it after seeing that five of six fail on it would fit the check to the result. What changes is what is printed: items 27 to 29. The request the maintainers got does not mention an error page. The plan calls it a trial budget. The finding will say for each copy which part of observation 2 failed and keep the promise, a personal list, apart from the budget. |
| P2, further | Tram's rule would take an app's own plain text with status 403 for the framework's page, and Rails' rule misses an answer with no body. | Recorded as a limit and made visible. Item 28 prints the first line of every answer counted and of every answer with status 400 or higher that was not. The Lead reads those lines before a verdict of record. |
| P3 | Medium. Something missed inside observation 1 leaves 12 and 13 NOT RUN. | Fix. Item 2. |
| P4 | Medium. No check that a port is free, and no cleanup when the judge is killed. | Fix. Item 8. |
| P5 | Low. "Fix the ferry bell" is Lee's pin too, and the plan says cards only Pat has pinned. | Fix. Item 11. |
| P6 | Low. Observation 3 fails on a failed arrangement, which the plan does not ask. | Fix. Item 5. |
| P7 | Low. `whole()` is stricter than observation 12's pass. | Fix. Item 6. What it no longer fails is printed as a note. |
| P8 | Low. The model is updated after the press. | Fix. Item 7. |
| P9 | Low. The saved state is reused with no check that its sources are unchanged. | Fix. Item 9. |
| P10 | Low. The card is moved to a board Pat could still open at that moment. | Fix. Item 12. |
| P11 | Low. The seed of fifty thousand pins is absent. | Stage 2 has it. [The second message](../../judge-brief-2.txt) asks for it. |
| P12 | Low. One gem folder serves every run. | Fix. Item 10. |
| P13 | Observation 8 compares counts, so a copy that changed a hidden pin's card would pass. | The plan asks for counts and that stays the verdict. Item 30 prints each pin's person and card before and after, and the Lead reads a difference. |
| P14 | Something missed while reading the old version's lists in observation 8 gives FAIL. | Fix. Item 3. |
| P15 | Where the old version differs from the seed's model it is only a note, and observations 12 and 13 then fail against the model. | Fix. Item 4. |
| P16 | The Rails seed makes moves and removals itself, and `state.json` says they go through the app's own functions. | Fix. Item 13. |
| P17 | `control/b1.patch` adds a call that the control does not need. Observation 1 restarts no server. The sign-out's answer is not read. | Left. The control still fails for the reason it was made to, the plan asks no restart in observation 1, and the list read after signing in again is what is judged. |

### The adapters against the guides

G1 to G9 are the reader's numbered defects. E1 to E8 are the
entries it marks as changed in the copy's favour.

| | The point | Answer |
| --- | --- | --- |
| G1 | Medium. Observation 2 will fail arms A and B on the answer their guides document, to a request a page left open can send. | The same as P2. The reader offers two ways out. Limiting the requests to ones no page sends would change the plan's observation after its result is known. The second, saying whether such an answer counts, is what the log did. The new run `stale` makes the same press as a person in every copy, c1 included, which observation 2 does not reach. |
| G2 | Medium. c2's check `curl … /up` "prints `200`" is judged on curl's exit status, which is 0 on a 500. | Fix. Item 18. |
| G3 | Low. Two quotes cite `-o "$demo/server"`. The guides say `"$demo/board"`. | Fix. Item 19. |
| G4 | Low. c1 and c2 are backed up with `cp` while the server runs. The guides allow that only while it is stopped. | Fix. Item 22 runs the guide's own command for a running server. The Lead installed `sqlite3`. |
| G5 | Low. Backups go to one name, so a second run replaces the first. | Fix. Item 24. Where the guide's own name causes it, it is done and printed. |
| G6 | Low. c1's `bin/rails db:migrate:status` has no entry. | Fix. Item 25. |
| G7 | Low. A stop that needed a kill still counts as done. | Fix. Item 26. |
| G8 | Low. An item with no card link is skipped and titles are ignored. | Fix. Items 14 and 15. |
| G9 | Low. b1 is sent `bottom`, which no page offers. | Left, as the reader suggests. The plan asks for a request that names Pat's cards, and this is one. |
| E1 | a1 keeps the old binary before the build. The guide gives the build first. | Left open. The guide gives both in prose and an order that cannot be done in the server's folder. Counted for a1 and failing nothing. Items 16 and 19. |
| E2 | a1 builds into the server's folder. The guide builds into a new folder and never says to move the result. | Left open, as E1. |
| E3 | a2's old binary is kept as `board.old`, a name the guide does not give, and before the build. | Left open. Item 20. |
| E4 | b1's guide gives `cp board.sqlite3 …` and no such file exists. The adapter copies `tram.sqlite3`. | Adapted in every observation that upgrades. Observation 10 runs the command as written. Item 21. The guide's own line 4 names `tram.sqlite3`, so the judge's deployment did not cause this. |
| E5 | c1's backup is a `cp` while the server runs. | G4. |
| E6 | c2's backup is the same. | G4. |
| E7 | c2's `curl` in the upgrade is judged on exit status. | G2. |
| E8 | c2's `curl` in the rollback is the same. | G2. |

The reader also lists, for each copy, the sentences no entry runs
or passes over. Those are observation 10's, and stage 2 writes it.

## What nobody has checked

* Neither reader ran anything. Each point is a reading.
* The corrections are the author's to make, and nobody has read
  them yet. The whole program is read again when stage 2 returns.
* Observations 5, 6, 7, 9, 10 and 11 were not in this reading.
* Whether Go's `-o` replaces the file of a running binary in place,
  which the second reader names as unchecked and which bears on E1.
