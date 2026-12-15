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

## The second reading: all of the program

[The author's report on stage 2](../../reports/judge-stage2.txt) · [The fourth message](../../judge-brief-4.txt) · Two processes: [reading](stage2-two-processes.txt), [challenge](stage2-two-processes-refute.txt) · Guides: [reading](stage2-guides.txt), [challenge](stage2-guides-refute.txt) · The third message: [reading](stage2-third-message.txt), [challenge](stage2-third-message-refute.txt) · Recorded runs and controls: [reading](stage2-recorded-and-controls.txt), [challenge](stage2-recorded-and-controls-refute.txt) · [The script](stage2-workflow.txt) · [The Lead's check by hand of two Rails guides' commit](by-hand-git.txt)

Eight AI coding agents of the second kind, on 15 December 2026, at
commit `a5cd1e3`. Four readers each took one part of the finished
program and held it against the plan, the three messages to its
author and the six guides. Each made its own clone from the remote.
None could open the reports, the logs, the attempts, the earlier
reviews, the log or the handoff, and none started a server or ran
the program. A second agent was then given each reader's report and
asked to show every point wrong, and to name what the reader
missed. The tool counted 319 tool calls and 1,429 seconds for the
eight. The returns are saved as returned.

The readers numbered 55 defects. By the Lead's count of the
challengers' words, 34 stand, twelve stand in part, at a lower
grade or for one copy only, eight do not stand and one could not be
told. The challengers added 16 points of their own. The Lead
answers all 71 below. An answer is an item of [the fourth message](../../judge-brief-4.txt)
to the program's author, or a reason. The Lead read the lines
behind the points that change a rule: how observation 10 decides a
row, the two ways of getting old code, a2's paragraph on running
two builds, and where pinned Tram catches a panic.

### What changes because of it

1. **A copy that drops a request no longer passes "no error
   page".** The program read a request with no answer as no page at
   all. [The plan now says](../../README.md#reviewer-only-decide-what-a-pass-means)
   that a connection closed without an answer is the browser's own
   error page, that a server which has exited is the copy's
   failure, and that silence from a live process is not run and is
   run again.
2. **Four more paths from the judge's own fault to a failed copy
   are closed.** A check at observation 10 that could not be made
   counted as a false sentence. So did a step the guide leaves open
   when the judge's own way of doing it failed. The version handed
   over failing to start, and a start slower than ninety seconds,
   each failed the copy.
3. **Three paths from a wrong copy to "not run" are closed.** A
   wrong entry in a list, or a card missing from one, raised an
   error inside the program at observation 3, and the copy escaped
   a failure.
4. **A control must now fail for its reason.** Observation 1 never
   read the list between arranging and signing out, and never
   checked that signing out had signed the person out. A control
   whose arranging did nothing would have failed with the same
   words as one that forgot the order.
5. **Each way a guide gives is run.** The Lead had found this in
   the author's output before the reading and [logged it](../../../../LOG.md)
   without telling the readers. Two readers and one challenger
   reported it. Both Rails guides say what happens after last
   week's code is fetched, and the program fetched it one way.
6. **A run always ends with a summary, and no run removes
   another's output.** One path ended a whole run with no verdict
   written.

### Two processes: observations 5, 6, 9 and 11

| Point | The reader | The challenger | The Lead's answer |
| --- | --- | --- | --- |
| T1 | The proof of observation 6 passes whether or not the hold works while the page's socket is open | Does not stand as medium: with the socket closed the proof would show a broken hold | Reason, and item 28. With the socket open the page's routine check is a minute away and cannot help a copy inside six seconds. The count of checks held is printed. |
| T2 | Observation 11's "observation 2 holds" reads Sam through the old version only | Stands, low | Item 30 |
| T3 | Whether a2's guide permits one process on each version is decided in the adapter | Does not stand: "Don't run the two builds side by side" forbids it | Reason. The Lead read the paragraph and agrees. Item 30 prints it whole. |
| T4 | Runs are neither numbered nor kept | Stands, low | Item 34 |
| T5 | A page's own check can be taken for the request when a pair's times are read | Stands, low. It can shrink a gap as well as widen one. | Item 27b |
| T6 | Observation 9's twelve seconds start before the servers answer | Stands in part: the plan's words start them there | Item 29a, and the plan's new paragraph on its own words |
| T7 | Nothing measures the machine's load, and a second run is looked for only at the start | Stands, low | Items 34 and 35 |
| T8 | "Told" means the page lacks the word "saved" | Stands as code. No app page can answer while both servers are down. | Item 29d |
| T9 | A frame naming card 1 matches card 12 | Stands, low | Item 29b |
| T10 | Observation 5 fails a pair when the processes list differently beforehand | Stands as an extra condition | Item 27a |
| T+1 | | The six seconds of observation 5 start after a redirect is followed | Item 27c |
| T+2 | | A page that never reaches a restarted server can meet observation 9 | Item 29c. The plan asks for a whole list on the page. Whether the page reached a new process is printed and not judged. |
| T+3 | | A change at observation 6 can be measured against a page that had not caught up with the one before | Reason. That earlier change has then already failed, and the pass needs the whole new list. |

### Guides: observations 10 and 7

| Point | The reader | The challenger | The Lead's answer |
| --- | --- | --- | --- |
| W1 | A check that could not be made counts as a false sentence | Stands, high | Items 9 and 11 |
| W2 | A failed step left open makes its sentence false | Stands, high | Items 10 and 11 |
| W3 | b2's Ctrl+C way runs after the server is renamed, so nothing is stopped | Stands, medium | Items 5 and 7 |
| W4 | a2's second way of step 4 is left open and later sentences are checked after the first way only | Stands in part, low: the guide gives no value | Item 4 |
| W5 | The checkout is passed over though the plan says how it is done | Stands for c1; could not tell for c2 from files alone | Items 1 to 3. The Lead checked c2's commit [by hand](by-hand-git.txt). |
| W6 | a1 and a2 give the start of the old build two kinds | Does not stand: a1's guide names the file and a2's does not | Reason, as the challenger |
| W7 | What a restore loses is checked in two copies and passed over in four | Stands in part | Item 41: all six alike, and it fails nothing because no guide gives the command |
| W8 | c2's "cut off only between steps 5 and 7" is passed over for a proxy it does not name | Stands, low | Item 40 |
| W9 | A quiet run that times out fails the copy | Stands, high. The other challenger says a copy that hangs would then escape. | Item 14: failed only when the copy did not build or serve. A second "not run" at the same place is the Lead's to rule on. |
| W10 | A copy can disable tests without the list saying so | Stands, low. Neither copy does. | Item 43 |
| W11 | Sentences outside the named sections have no row | Stands in part | Items 8 and 39 |
| W12 | b2's "wait for it to exit" is not checked and b1's is | Stands, low | Item 42 |
| W13 | The tab-switching sentence is checked in a1 and passed over in a2 | Does not stand: the same check runs in both | Reason, as the challenger |
| W14 | b1's row for the return is labelled passed over though steps run | Does not stand: that row is step 1, which is not run again | Reason, as the challenger |
| W15 | "Nothing to do" is checked after the server starts | Stands, low | Item 13 |
| W16 | A fixed wait of three seconds can make a sentence false | Stands, low | Item 12 |
| W17 | "A few seconds" is read as ten under the kind "as written" | Stands, low | Item 38. The Lead accepts the readings and they are printed. |
| W+a | | The judge's reading of a sentence never reaches the output | Item 38 |
| W+b | | A side copy that fails to start is not caught | Item 7 |
| W+c | | Two Rails sentences are judged after one way of fetching code | Item 3 |
| W+d | | "Upgrade to the invite link" is an earlier upgrade too | Item 39b |

### The third message and the observations written before it

| Point | The reader | The challenger | The Lead's answer |
| --- | --- | --- | --- |
| M1 | No answer becomes a failure | Stands narrowly. Making it "not run" would let a copy that crashes escape. | Item 16 and the plan's new paragraph, which tells three cases apart |
| M2 | The version handed over failing to start fails the copy | Stands, high, narrower | Item 15 |
| M3 | A start slower than ninety seconds reads as an upgrade that did not finish | Stands, medium | Item 17 |
| M4 | The same as W1 | Stands, high | Items 9 and 11 |
| M5 | A read through a closed record ends the whole run | Stands, and likely on a copy with no Top button | Item 18a and b |
| M6 | A miss in the middle of an arrangement leaves a stale order for observation 13 | Stands, medium | Item 19 |
| M7 | A wrong entry raises an error at observation 3 | Stands, high: a copy that should fail is not run | Item 20 |
| M8 | Observation 4 fails on the arrangement, which is not in its pass | Stands, high | Item 21 |
| M9 | A press with no answer counts as one that succeeded | Stands, low | Item 16 |
| M10 | Observations 12 and 13 do not print their answers | Stands, low | Item 26 |
| M11 | The same as W5 | Stands in part | Items 1 to 3 |
| M12 | The same as W9 | Does not stand as medium | Item 14 |
| M13 | Observation 13 runs after 12 was stopped by the judge's own error | Stands, medium | Item 22 |
| M14 | A port in use while the state is checked ends the run | Stands, low | Item 18d |
| M15 | A forced stop is given to the wrong step | Stands, low | Item 37 |
| M16 | The quiet run's servers and browser outlive it | Stands, low | Item 14 |
| M17 | A step used in two lists is counted once | Stands, low | Item 36 |
| M18 | A panic in Tram is never classed or printed | Stands as a gap in printing | Items 16 and 26 |
| M19 | b1's keeping of the old binary is marked as written | Does not stand: the guide gives the name | Reason, as the challenger |
| M+1 | | A list without the moved card raises an error at observation 3 | Item 20 |
| M+2 | | The closed record is also reached when the old version is slow | Items 15 and 18a |
| M+3 | | A panic on the forged request passes "no error page" | Item 16 |
| M+4 | | A rollback that does not finish is charged at 12 and at 13 | Reason. [The rule](../../README.md#which-recommendation-follows) says so in words. |
| M+5 | | An answer that cannot be parsed is "not run" | Item 16a |

The reader also went through the thirty items of the third message
one by one: 23 done, one done but for the git ways of W5, five done
in part and one done by rewording the sentence it was about. The
parts not done are M5, M6, M9, M10, M15 and M16, and one small one
the Lead leaves: a stop on a signal waits twenty seconds and not
sixty. It found the saved state as the plan describes it, with two
things the Lead keeps: the card that was moved away and the board
Pat was removed from are one board, and the seed for fifty thousand
pins is made by the program and is not a kept file. It reported that observation 2's third part also fails
when another person's order changes, which the plan's sentence does
not say. Item 25 makes that a printed line and no part of the
verdict. It named two answers the error-page rule does not count:
a status of 405 or 406 from Rails, which has no page of its own and
an empty body, and Go's own bare "400 Bad Request". No copy gave
either in the author's runs. The rule stays, every answer of 400 or
more is printed with whether its body is empty, and the Lead reads
them before a verdict.

### Recorded runs, the summary and the controls

| Point | The reader | The challenger | The Lead's answer |
| --- | --- | --- | --- |
| R1 | Observation 1 never reads the list before signing out, so a control does not show why it failed | Stands, medium | Item 23 |
| R2 | The mixed run keeps its database only when it finishes | Stands, low | Item 31a |
| R3 | A process that answers and then exits inside ten seconds is not "not run" | Stands, low | Item 31b |
| R4 | A hang in a recorded run leaves no summary | Stands, low | Item 18c and d |
| R5 | The same as M10 | Stands, low | Item 26 |
| R6 | Observation 2's four rows are missing when it stops early | Stands, low | Item 25 |
| R7 | The buttons run leaves out Unpin | Stands as a fact; a reading the message allows | Item 33 says so in the line |
| R8 | Arm C's count could print "0 statements" for a log not yet written | Could not tell; probably does not stand | Item 33 |
| R9 | The upgrade's time on fifty thousand pins is mostly build time | Does not stand: the plan asks for the upgrade's time | Reason, as the challenger. The migrate step is printed apart. |
| R+1 | | Observation 1 never checks that signing out worked, so a copy that forgets the order could pass | Item 24 |
| R+2 | | The mixed run's two windows of ten seconds are checked one after the other | Item 31b |
| R+3 | | The stale run skips disabled buttons | Item 32 names them. A person cannot press one. |
| R+4 | | The stale run does not check that the unpin took | Item 32 |

The reader tried the three control patches on copies of its own.
Each applies cleanly and changes only the sign-out, and the two Go
controls pass `go vet` and build. By the code it found nothing by
which a recorded run can change a verdict of observations 1 to 13.

## What nobody has checked

* No reader ran anything. Each point is a reading, and so is each
  challenge.
* The corrections of the fourth message are the author's to make,
  and nobody has read them yet.
* Whether a checkout makes the two Rails sentences true. The
  program is asked to do it and has not.
* What Rails answers for a status it has no page for. The reader
  said an empty body and the Lead has not looked.
* That pinned Tram closes the connection on a panic was read in its
  source and Go's, and not run.
* Whether Go's `-o` replaces the file of a running binary in place,
  which the first stage's second reader named as unchecked.
