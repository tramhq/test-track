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

## The third reading: the lines changed for the fourth message

[The author's report on the fourth message](../../reports/judge-stage3.txt) · [The fifth message](../../judge-brief-5.txt) · Ways and rows: [reading](stage3-ways-and-rows.txt), [challenge](stage3-ways-and-rows-refute.txt) · Faults and answers: [reading](stage3-faults-and-answers.txt), [challenge](stage3-faults-and-answers-refute.txt) · Arm A and the recorded runs: [reading](stage3-arm-a-and-recorded.txt), [challenge](stage3-arm-a-and-recorded-refute.txt) · [The script](stage3-workflow.txt) · The check of the answers: [its return](stage3-answers-check.json), [its script](stage3-answers-check-workflow.txt), [the addition to the fifth message](../../judge-brief-5-addition.txt)

Six AI coding agents of the second kind, on 15 December 2026, at
commit `179df4a`. Three readers each took one group of the fourth
message's 43 items and held the changed lines against the items and
the plan, with `git diff` from commit `a39e261` to show what
changed. Each made its own clone from the remote. None could open
the reports, the logs, the attempts, the earlier reviews, the log
or the handoff, and none started a server or ran the program. A
second agent was then given each reader's report and asked to show
every point wrong, to check three items the reader called done, and
to name what the reader missed. The tool counted 229 tool calls and
1,178 seconds for the six. The returns are saved as returned, but
for one path in one of them that carried a product's name and is
replaced by words in square brackets.

The script is the one written before the corrections came back,
with five questions added from the choices the author's report
said it had made. The questions did not say what the author chose.
Two readers said they wrote a file to the session's scratch folder,
which their rules did not allow, and one left a cache folder in its
own clone. Neither touches the program.

The readers found every one of the 43 items done or done in part.
They numbered 37 defects. By the challengers' words 29 stand, two
stand in part, five do not stand and one could not be told. The
challengers added twelve points of their own. The Lead answers all
49 below, and after them the notes in the readers' item lists that
were not numbered as defects. An answer is an item of [the fifth
message](../../judge-brief-5.txt) or a reason. The labels K, N and
S are this page's, so that they do not collide with the labels
above.

### What changes because of it

1. **A copy that saves and then drops the request no longer passes
   observation 5.** The second reading closed this for an ordinary
   request. The two requests that observation 5 holds back and
   lets go together took another path, and both a reader and a
   challenger of this reading found it still open there.
2. **Observation 10 always ends with its rows.** An error the
   program did not expect threw away the rows already found. A copy
   with a sentence already false would have come out "not run".
   And an act of the judge on a state the judge had already broken
   failed the copy.
3. **The program no longer decides whose fault a stopped quiet run
   is.** It decided by four patterns in the output. A reader ran
   them on nine made-up outputs: five of a wrong copy came out "not
   run" and three of the machine came out as the copy's failure.
   [The plan now says](../../README.md#reviewer-only-decide-what-a-pass-means)
   the run is made once more and the Lead rules from both outputs.
4. **Observation 9 is read from the moment of the last command, and
   its pass is reworded.** The page was read only after the servers
   were up, so a slow start gave no reading and a failure. And a
   page that ended on the sign-in page would have passed by the
   list it showed before the restart. The Lead's own wording in the
   plan allowed that, and it is replaced.
5. **A pair of observation 5 no longer fails because the two
   processes' pages differ.** The plan has no such condition.
6. **A part of a sentence that was not tried is named.** A reader
   listed fifteen rows that print TRUE on part of what the sentence
   says. Eight get the missing part tried, one gets a row of its
   own, six say in the row what was not tried, and the summary
   counts them. Four sentences
   that had no row get one, so that the six guides are read alike.
7. **Three more kinds of silence have a rule.** A refused
   connection is read by who stopped the listening. A guide's
   command that runs into the program's fifteen minutes is not run.
   An error of the machine is never an error page.
8. **A wrong list no longer comes out "not run" through an error in
   sorting.** A challenger found it while checking an item the
   reader had called done.

**One ruling of the Lead's own is corrected by this reading.** In
the morning's [log entry](../../../../LOG.md) the Lead wrote that
a1's sentence about a tab that reloads once would be "not checked"
if the reloads could not be counted, and a1's observation 10 then
not run. "Not checked" is the plan's word for the judge's own
fault. A part the program does not try is something else, the
plan's "passed over, with why", and it fails nothing. The plan's
new bullet says so, and the fifth message asks for the count.

### Ways and rows: observation 10 and the adapters

| Point | The reader | The challenger | The Lead's answer |
| --- | --- | --- | --- |
| K1 | An unexpected error leaves observation 10: the rows are lost, the file of sentences is not written, and a copy with a false row gets "not run" | Stands, high | Item 1 |
| K2 | Acts run on a state already marked broken, and a miss in one fails the copy | Stands, high | Item 2 |
| K3 | Faults of the judge that still end as a false sentence: a click that fails, a file the judge named itself, a page that is gone, a start silent after thirty seconds | Stands in part. A click cannot tell a missing button from a fault. Thirty seconds is what the fourth message asked. | Item 3, in four parts. The button is counted before the click. |
| K4 | On the way back b1 and a2 do one way of a step that has two | Does not stand for b1, which the Lead ruled on before. Stands weakly for a2. | b1: item 36 of [the addition](../../judge-brief-5-addition.txt) does both ways on the way back and checks the stop's two sentences there. The Lead's first answer was no change, "b1's return stops the same binary as its upgrade did", and [the check below](#a-check-of-the-answers-and-of-the-fifth-message) showed that this is no reason under the plan's bullet. a2: no change. Its second way is left open and can fail nothing. |
| K5 | A check of the open page is skipped after the second way and the row still prints TRUE for it | Stands, low | Item 6 |
| K6 | A later row cannot see that an earlier stop was forced | Stands, low. The earlier row is false either way. | Item 7 |
| K7 | Keeping last week's binary is "as written" in b1 and "left open" in b2 | Does not stand: the Lead ruled on it, and b2 has a stated cause | No change |
| K8 | c1's sentence about the place each pin gets never reads the column | Stands, and could be graded higher | Item 29a |
| K9 | b1's sentence "Zero means not yet placed…" has no row, and a1's like sentence has | Stands, low | Item 31, with three close calls the reader named in b2, c2 and a2, so that the guides are read alike |
| K+1 | | b1's `cp board.sqlite3` fails in every run, though the guide says "for example" | No change. The plan runs an example as the guide gives it. It is the one sentence that decides b1's observation 10, and the finding will say so. |
| K+2 | | The stop and start inside the restore check are not guarded | Item 1b |
| K+3 | | A step that swaps the code cannot fail by returning, so the fourth message's item 10 never fires for it | Item 1b |
| K+4 | | Rows placed after an act are never checked after a second way | Stands as a limit, and an empty one for these six copies. The check below read the adapters: only a1 and a2 have rows after an act, a1 has no step with two ways, and a2's second way is left open. The finding will say it. |

### Faults and answers: the program's own failures, observations 1 to 4, 7, 12 and 13

| Point | The reader | The challenger | The Lead's answer |
| --- | --- | --- | --- |
| N1 | Observation 7 decides whose fault a stopped quiet run is by four patterns, and they misjudge both ways | Stands, high, and understated: a server that exits in the middle never prints the line the pattern looks for | Item 15 and the plan's new paragraph. The program no longer decides. |
| N2 | A held request with no answer is no error page in observation 5 | Stands, high | Item 8 |
| N3 | The version handed over exiting before the guide's first step fails observation 8 | Stands, high by the grade's meaning, and unlikely | Item 10 |
| N4 | Errors of the machine count as a dropped request, and a refused connection is a fifth case the plan lacks | Stands, medium. A refusal after a guide's own stop failing the copy is defensible. | Item 9 and the plan's new bullet |
| N5 | A guide's command that runs into the program's fifteen minutes fails 8, 12 and 13 | Cannot tell. The plan is silent, and a command that hangs may be the guide's. | Item 11. The plan now says it is not run, run again, and ruled by the Lead the second time. |
| N6 | When the order observation 1 left cannot be read, 12 fails with no rollback run and 13 runs on a state never rolled back | Stands, medium | Item 18 |
| N7 | A copy whose server exits in observation 1 escapes 12 and 13 as "not run" | Does not stand: the rule counts an unreached observation as failed in three cases, and this is none | No change to the program. The check below calls the answer against the plan under one reading of "cannot reach" and not under the other. If a run of record does this, the Lead rules from the record whether 12 and 13 count, logs it before a verdict is written, and says so in the finding. |
| N8 | A failure while a run is prepared ends it with no summary | Stands, low | Item 32 |
| N9 | Two runs can take one number or one scratch folder | Stands, low | Item 33. [The Lead's script](../../kit/run-of-record.sh) also refuses to start a second run. |
| N10 | A control whose arranging misses a button fails for a reason it was not made for | Stands, medium | Item 19 |
| N11 | A port held by a copy's own child gives "not run" | Does not stand as shown: every list stops before it starts | No change |
| N12 | The quiet run's process group is not always killed | Stands, low | Item 16 |
| N13 | The last lines of standard output are lost when standard error has twenty | Stands, low | Item 14 |
| N14 | An answer with status 0 is printed as "body not empty" | Stands, low | Item 14 |
| N15 | The run's head comes last in one file, the inputs hash leaves out the copy's tree, the docstring is old | Stands, low | Item 34 |
| N16 | An error while answers are printed is swallowed | Stands, low | Item 14 |
| N17 | A branch for set-up that nothing can reach | Stands, low | Item 10 gives it a use |
| N+1 | | The fourth message's item 20 is not fully done: sorting a set of numbers and words raises an error, and a wrong list comes out "not run" | Item 17 |
| N+2 | | Answers are printed before the verdict is set, so an error there replaces a verdict already worked out | Item 14 |
| N+3 | | Opening a held request's connection is not guarded | Item 8 |
| N+4 | | A timeout from a process that has exited does not ask who stopped it | Item 9c |
| N+5 | | The quiet run's scratch folder is shared by two runs of one copy, and the program asks whether it is alone only before and after | Item 33 for the folder. Nothing asks during a run. Runs of record are started one at a time by [the Lead's script](../../kit/run-of-record.sh), which refuses while another runs, and the Lead starts nothing else meanwhile. |

### Arm A and the recorded runs

| Point | The reader | The challenger | The Lead's answer |
| --- | --- | --- | --- |
| S1 | The same as N2, found from observation 5's side | Stands, high | Item 8 |
| S2 | A pair's second card is chosen from one process's list and pressed on the other's page | Stands, and high, not medium: a copy could fail for a condition the plan does not have | Item 21 |
| S3 | Observation 9 reads the page only after the last start has waited for its ports | Stands, medium. Unlikely for these two copies. | Item 22 |
| S4 | A browser that is gone fails observation 9 | Does not stand: a later call raises and the run ends "not run". Rests on the browser library's known behaviour, which was not on that machine to read. | Item 3c makes it explicit anyway |
| S5 | The last reading that holds a list may be from before the restart, so a page that ends on the sign-in page passes | Does not stand as a defect of the program, which does what the plan says | The plan was wrong. Reworded, and item 23. |
| S6 | The mixed run does not ask once more whether a process has exited | Stands, low | Item 26 |
| S7 | A mixed run that cannot finish keeps no database | Stands, low | Item 26 |
| S8 | A count the browser could not give stops observation 6 | Stands, low | Item 25 |
| S9 | a1's paragraph is printed cut short | Stands, low | Item 27 |
| S10 | The mixed run's own probes are not in the record | Stands, low or lower | Item 26 |
| S11 | "saved" also matches "not saved". From before this change. | Stands in the code. No page of a1 or a2 says either. | Item 24, and the plan now says what such a page is without a word of its text |
| S+1 | | A held request's limit is forty seconds and the plan's is sixty | Item 8 |
| S+2 | | The times given to a page's responses are when the library handed them over | No change. Recorded only. |
| S+3 | | A page's own check can make a held request look parked | No change. Recorded only. |

### Notes in the readers' item lists that were not numbered

| Where | The note | The Lead's answer |
| --- | --- | --- |
| Ways and rows, item 7 | The warm-up requests on a side copy are not guarded | Item 4 |
| Ways and rows, question 3 | A moment that never came because the state was broken is "passed over" | Item 5 |
| Ways and rows, item 8 | The backup made by copying while stopped has no row | Item 30 |
| Ways and rows, question 7 | Fifteen rows check part of their sentence | Item 29, each one tried or named |
| Ways and rows, question 9 | Which backup and which code each restore is tried with | No change. All six are left open and fail nothing. The table is kept for the finding. |
| Faults and answers, item 17 | A two-second connect that times out reads as "not serving" | Item 12 |
| Faults and answers, item 18 | Killing a process group is not guarded in one place | Item 13 |
| Faults and answers, item 24 | A read with no answer after signing out is reported as not signed out | Item 20 |
| Arm A, item 29 | Probes inside the loop slow the readings | Item 22 |
| Arm A, item 30 | The paragraph is read from the original copy, and a missing marker stops the line | Item 27 |
| Arm A, item 32 | Only a disabled button is seen, not a disabled group | Item 28 |
| Arm A, question 4 | The Rails statement count waits a fixed half second; mixed and upgrade-time print no load | Items 28 and 26 |
| Ways and rows, question 5 | A constant no longer used | Item 35 |

The reader of arm A found by the code no path by which a recorded
run changes a verdict of observations 1 to 13, as the second
reading's reader had.

### A check of the answers and of the fifth message

Three AI coding agents of the second kind, on 15 December 2026, at
commit `afe7aa6`, started by [one script](stage3-answers-check-workflow.txt)
while the author worked on the fifth message. Each made its own
clone from the remote and ran nothing but `git` and its reading
tools. The first held this page's tables against the six returns:
does every point have a row, does the row say what the return says,
does the item it names do what the row says, and does a reason
given without an item stand against the plan. The second held the
fifth message's 35 items and seven rulings against the plan. The
third was given the findings of both and asked to show each wrong.
The tool counted 72 tool calls and 393 seconds. [Their return](stage3-answers-check.json)
is saved as the tool gave it, written out as JSON.

The first found a row for every one of the 49 points and the page's
counts right, and four things wrong. The second found eight. By the
third's words five stand, six stand in part and one does not. The
Lead answers each with an item of [the addition to the fifth
message](../../judge-brief-5-addition.txt), numbered on from 35, a
sentence in the plan, or a reason.

| Point | The checker | The challenger | The Lead's answer |
| --- | --- | --- | --- |
| A1 | Row K4 leaves out half of the reader's point: b1's way back checks neither of the two sentences about the stop | Stands in part: the ruling covered it, and gave no reason for it | Item 36a |
| A2 | The reason given for b1 in K4 is against the plan's bullet "Each way a guide gives is the guide's word": the second way can be done | Stands | Item 36b. The Lead's ruling in the fourth and fifth messages was wrong and is withdrawn. |
| A3 | N7's reason rests on one reading of "cannot reach". Under the other a copy whose rollback would not finish escapes 12 and 13. | Stands in part: nothing read settles which reading is right | No change to the program. Row N7 now says the Lead rules from the record if it happens. |
| A4 | Row N+5 answers the shared folder and not the second half, that nothing asks during a run whether the program is alone | Stands | Row N+5 now says it. No change to the program. |
| F1 | The ruling on rows after an act leaves them unchecked after a second way and does not have them named or counted | Stands in part: in these six adapters no such row meets a second way that is done | No change. Row K+4 now says the limit is empty for these copies. |
| F2 | Item 12 calls a refusal "not serving". Every refusal there comes from a live process, which the plan makes "not run". As written it would fail 8, 9, 12 and 13. | Stands. Rare, because a start waits for its ports first. | Item 37 |
| F3 | A held request's answer that comes between 45 and 60 seconds is lost to a wait of 45 | Does not stand: the waits add up to ninety seconds before the answer is read | No change |
| F4 | Items 22 and 23 do not say which decides when a start is silent at fourteen seconds and at ninety. Neither does the plan. | Stands | [The plan](../../README.md#reviewer-only-decide-what-a-pass-means) now says the start's limit decides first, and item 38 |
| F5 | "By listing it" can be read as the card's title anywhere on the page, and the card's own page always shows its title | Stands in part: "shows the card as pinned" is against that reading | The plan now reads "by showing it in a list of pins", and item 39 |
| F6 | A button the copy's page lacks is the page's answer in a row (item 3a) and the judge's broken state in an act (item 2). And no item says what an act's other errors give. | Stands in part: an act is the judge's own step, which the plan counts as the judge's doing. The second half stands. | Item 40 keeps the difference, says why, and has the page printed where the act missed. Item 41 for the other errors. |
| F7 | Item 17 names four callers of the function that checks a list is whole, and there are seven | Stands. No verdict changes: the fix is inside the function. | Said to the author in the addition. Nothing to do. |
| F8 | Item 30 makes c1's and c2's second backup later than "the deployment as it stood before the step". And a2's second way on the way back is not named as a part not tried. | Stands in part: the guide's own words are "while the server is stopped", which is later. No verdict changes. | No change. Both ways are left open, and the program already counts steps left open. |

The first checker also named two notes outside the readers' item
lists that this page had not answered. One is that a budget the
quiet run misses on a loaded machine fails observation 7. That is
the table's own pass, and [the Lead's script](../../kit/run-of-record.sh)
refuses to start a run while the machine is loaded. The other is
that a guide with several start steps keeps the time of the last
one, which is what "the guide's last command" means.

**When the reading stops.** Each reading has found defects in the
lines the one before caused to be written, and a reading of the
fifth message's lines will too. The Lead has one more made, of
those lines only. After it, only a point by which a copy could get
a verdict it does not deserve holds the runs of record back.
Everything else is listed in the finding as known and not fixed.

## The fourth reading: the lines changed for the fifth message

[The author's report on the fifth message](../../reports/judge-stage4.txt) · [The sixth message](../../judge-brief-6.txt) · Ways and rows: [reading](stage4-ways-and-rows.txt), [challenge](stage4-ways-and-rows-refute.txt) · Faults and answers: [reading](stage4-faults-and-answers.txt), [challenge](stage4-faults-and-answers-refute.txt) · Arm A and the recorded runs: [reading](stage4-arm-a-and-recorded.txt), [challenge](stage4-arm-a-and-recorded-refute.txt) · [The script](stage4-workflow.txt)

Six AI coding agents of the second kind, on 15 December 2026, at
commit `745358b`. Three readers each took one part of the 41 items
of the fifth message and its addition and held the changed lines
against the items and the plan, with `git diff` from commit
`179df4a` to show what changed. Each made its own clone from the
remote. None could open the reports, the logs, the attempts, the
earlier reviews, the log or the handoff, and none started a server
or ran the program. A second agent was then given each reader's
report and asked to show every point wrong, to check three items
the reader called done, and to name what the reader missed. The
tool counted 236 tool calls and 1,168 seconds for the six. The
returns are saved as returned, but for one path in one of them that
carried a product's name and is replaced by words in square
brackets. Each ends with a line about memory that the agents' own
tool has them add, and it is kept.

The script is the third reading's with the parts changed. This
time its questions name the choices the author's report said it had
made, because a reader may not open that report. A reader handed a
choice can lean towards it, and the challenger is there for that.
One reader said it wrote a file to the session's scratch folder,
which its rules did not allow. It does not touch the program.

The readers found 37 of the 41 items done. Three are done in part,
items 1, 19 and 25, and one check of item 29 can never run. They
graded 21 defects. By the challengers' words 16 stand, two stand in
part and three do not stand. The challengers added three notes of
their own. The Lead answers all 24 below, and after them the notes
in the readers' lists that were not graded. The labels U, V and X
are this page's.

This is the reading at which [the log](../../../../LOG.md) says the
reading stops. So an answer here is one of two things. Where a copy
could get a verdict it does not deserve, it is an item of [the
sixth message](../../judge-brief-6.txt), numbered on from 41. There
are three. Everything else is known and not corrected, with the
reason, and the finding lists it. The sixth message tells the
author that the readers found two items done in part. The count is
three, and the message is kept as it was sent.

### What changes because of the fourth reading

1. **c2's sentence about a new pin can be checked.** The saved
   state leaves Pat four cards to pin, and the program kept all
   four back for other checks. So the row was "not checked" in
   every run, and c2's observation 10 could not end as a pass.
   Item 42.
2. **A fault of the machine no longer makes a guide's sentence
   false.** Every database error in a claim counted against the
   guide, also a locked file or a full disk. Now only an error
   that says the database has no such table or column does.
   Item 43.
3. **Observation 5 again cannot be passed by losing a request.**
   The Lead's own item 21 let the second card be one that the
   model moves nowhere when the two processes list differently.
   Item 44.
4. **Three things the Lead does when it reads a run of record.**
   They change no line of the program, and [the log](../../../../LOG.md)
   has them before any run is made.
   * A control counts only when its line names lists that differ
     from the set order. A control that fails because a sign-in
     could not be sent, or because its server exited, was not made
     and is run again.
   * A fail that rests on a copy's server having exited is read
     with what the process last wrote. Where it wrote nothing, the
     run is made a second time. If the second does not repeat it,
     both are listed and the Lead rules in the log before the
     verdict is written down.
   * Every answer with status 0 is read before a verdict, as [the
     run script](../../kit/run-of-record.sh) already says. One the
     program calls dropped, whose error is an address the program
     itself could not send, is not an error page.

### Ways and rows: observation 10 and the adapters

| Point | The reader | The challenger | The Lead's answer |
| --- | --- | --- | --- |
| U1 | c2's sentence "a new pin comes first" can never be checked. Pat's only free cards are the four the program keeps back, so the row is "not checked" after both ways and observation 10 ends "not run" where c2 deserves a pass or a fail | Stands, high | Item 42. The Lead had seen the row in the author's run and read the same cause in the saved state before the reading came back. |
| U2 | An error while the state is copied, for a row on a state of its own or for a second way, leaves observation 10. Later rows are not run and rows still waiting are not written | Stands. High by the definition, but only under a fault of the machine | Known, not corrected. It needs the machine to fail during a copy. The observation then ends "not run", and the plan has a run that was not run made again. Item 1b is done in part by this. |
| U3 | Every database error in a claim makes the sentence false, also a locked file, a full disk or an error on a file the judge made itself | Stands. High, under such a fault | Item 43. A fail is not made again as a "not run" is, so this one is corrected. |
| U4 | The verdict for a server that exited leaves out the act that could not be made | Does not stand. Once an act has failed nothing talks to the server, so it cannot be seen to exit | No change |
| U5 | Three parts not tried are not named as such. b1's sentence names Top, Up and Down and only Top is pressed on last week's build. a1's "a pin, unpin or move" while stopped tries no unpin. b1's "those pins come first" is not tried beside placed pins | Stands, low. No verdict | Known, not corrected. The count of rows with a part not tried is three short across a1 and b1. c1 and c2 have each button pressed on last week's build where b1 has one. The finding says both. |
| U6 | The copy made while stopped can break the main state if its `cp` fails | Does not stand. Item 10 of the fourth message orders it, and the command fails only on a fault of the machine | No change |
| U7 | A page that is gone inside the count of list fetches marks the state broken, where item 3c asks for "not checked" alone | Stands, low. Only on a fault of the browser | Known, not corrected. Only a1 has the row. The observation ends "not run" and is made again. |

### Faults and answers: the program's own failures, observations 1, 7, 12 and 13, the controls

| Point | The reader | The challenger | The Lead's answer |
| --- | --- | --- | --- |
| V1 | A control can fail observation 1 for a reason it was not made for: a sign-in that could not be sent after the first read began, or a server that exited | Stands in part. The program follows item 19's rule to the letter. No copy's verdict turns on it | Known, not corrected. The Lead counts a control only when its line names lists that differ from the set order, as [above](#what-changes-because-of-the-fourth-reading). Item 19 is done in part by this. |
| V2 | The hashes of the copy and of the inputs are worked out before the summary exists and outside any guard. A copy file that cannot be read ends the run with no summary | Stands, low. No verdict is written | Known, not corrected. The run script prints the program's exit status and last lines, and a run without a summary is no run of record. |
| V3 | A connection refused by a process that is still exiting is "not run". Only `serving()` asks again, after 0.2 seconds, and Tram allows itself five seconds to shut down | Stands, low. The plan says a refusal from a live process is not run. Every stop waits for the exit, so no request is sent while a copy shuts down | Known, not corrected. The outcome is "not run", which is made again, and a second one at the same place is the Lead's to rule on. |
| V4 | An address the program itself cannot send reads as a dropped connection, and so as an error page | Stands, low and in theory. It needs a copy to redirect to an address with a space in it | Known, not corrected. The Lead reads every answer with status 0 before a verdict, as [above](#what-changes-because-of-the-fourth-reading). |
| V5 | A held request that cannot connect is written to one file only. If the first of observation 5's two held requests raises, the second is never written | Stands, low. One case changes a verdict: the first alive and silent and the second dropped gives "not run" where the second alone would fail | Known, not corrected. "Not run" is made again. |
| V6 | A run given an output folder that exists and is empty takes it, and two runs given the same folder share a scratch folder | Stands, low, and mostly older than this work | Known, not corrected. The run script gives no folder. The program numbers its own. |
| V7 | The runs named mixed and upgrade-time become "not run" when another run is seen, which no item asked | Does not stand. Item 26 asked that they be treated as the timed observations are | No change |
| V+1 | | Only the newest process on a port is asked about. No verdict | No change |
| V+2 | | A process that had to be killed after sixty seconds keeps the mark of a guide's own stop, so a later refusal on its port reads as the guide's stop. No verdict | Known, not corrected. A forced stop is printed, and item 7 holds it against the guide's sentence. |

### Arm A and the recorded runs

| Point | The reader | The challenger | The Lead's answer |
| --- | --- | --- | --- |
| X1 | Observation 5: when the two processes list differently, the second card can be the first of the other process's list. A copy that loses that request still matches one of the two sequences | Stands, medium | Item 44 |
| X2 | The numbering error the author corrected in observation 9 remains for a last command that is not a start | Stands, low. a1 and a2 both end on a start | Known, not corrected. No copy of arm A reaches it, and it would end "not run". |
| X3 | "Saved" counts only a button that reads Unpin, on a card's own page, for any card. An offer to unpin made another way is missed | Stands, low. Item 39 orders the split by address. With both servers down nothing can serve a page that offers to unpin | Known, not corrected. |
| X4 | The thread that probes the ports can outlive observation 9 | Stands in part, low. It stops at the first answer | Known, not corrected. It writes only to observation 9's own record. |
| X5 | One note prints "None" where item 25 says "unknown" | Stands, low | Known, not corrected. Item 25 is done in part by this. |
| X6 | The start that observation 9 makes itself ignores the folder a step names | Stands, low. Neither copy's start step names one | Known, not corrected. |
| X7 | The observations do not see a button disabled through a fieldset | Stands, low. No copy has a fieldset | Known, not corrected. |
| X+1 | | The gap of X1 is wider: a card that process 0's list does not hold is also moved nowhere by the model | Item 44, which takes both cards from what both lists hold. |

### Notes in the readers' lists that were not graded

| Where | The note | The Lead's answer |
| --- | --- | --- |
| Ways and rows, item 1c | On an error the rows still waiting are never added, so sentences are missing from the file | With U2 |
| Ways and rows, item 6 | A second way's own row is added unmerged and would not count the claims it skipped. No such row reads the open page today | No change |
| Ways and rows, question 1 | a2's start on the way back is left open. Last week's build exiting on the migrated file then breaks the state, and later rows are "not checked". The lines are older than the diff and the plan's bullet allows it | No change. Observation 12 makes the same way back, and a build that will not start fails there by [the rule](../../README.md#which-recommendation-follows). |
| Ways and rows, question 1 | The count of list fetches is false when the buttons never appear, on the same evidence as the sentence before it | No change. Observation 10 fails once however many of its rows are false. |
| Faults and answers, question 1 | A server the machine kills reads as the copy's own exit | The plan says an exit is the copy's. The Lead reads what the process last wrote, as [above](#what-changes-because-of-the-fourth-reading). |
| Faults and answers, question 1 | A guide's command that has ended and left a child holding its output reads as not ended. No adapter has such a step | No change |
| Faults and answers, question 5 | A signal after the set-up ends the run without its last summary | No change. A run that is stopped is no run of record. |
| Arm A, item 21 | A copy whose pages offer no Top that can be pressed now gets "void", where it used to fail | The item asked for it. a1 and a2 both offer Top beside every card but the first. |
| Arm A, question 2 | By the plan's letter an open page that never reconnects, and keeps showing its last list, passes observation 9 | The plan is not changed. The author's own runs already show both copies' pages reaching a restarted process, so a stricter pass would now be chosen with the outcome in sight. The program records how many requests from the open page reached a restarted process, and the finding gives that beside the verdict. |
| Arm A, question 2 | On a card's own page any Unpin button counts, not only that card's | No change. It leans towards a fail, and no page can be served while both servers are down. |
| Arm A, challenge of item 22 | When process 0 has exited and process 1 is alive and silent, the "not run" for the silent one comes before the fail for the one that exited | No change. Item 38 has the limit of a start decide first, the exit is printed, and the run is made again. |

### The check of the three corrections

[The author's report on the sixth message](../../reports/judge-stage5.txt) · [The reading](stage5-read.txt) · [The challenge](stage5-refute.txt) · [The script](stage5-workflow.txt) · [The seventh message](../../judge-brief-7.txt)

Two AI coding agents of the second kind, on 15 December 2026, at
commit `cd364e4`, with `git diff` from commit `745358b` to show the
lines changed for the sixth message. The first held those lines
against items 42, 43 and 44. The second was given its report and
asked to show it wrong both ways: a defect that is none, and an
item called done that is not. Each made its own clone from the
remote. Neither started a server. Both copied functions out of the
program and called them with made-up values. The tool counted 51
tool calls and 395 seconds for the two. The returns are saved as
returned.

The reader found item 42 done. It traced the order in which c2's
rows run and found the named card free at that row after both
ways, and nothing later that needs it. It found item 43 done in
part and item 44 done as worded with one case left. It graded
three defects. By the challenger's words two stand and one does
not. The Lead had read the same lines before them and found
neither of the two.

| Point | The reader | The challenger | The Lead's answer |
| --- | --- | --- | --- |
| Z1 | Item 44 leaves a case in a1. Top there sends the first card of the page it is on. When process 1's first card is not on process 0's list the model moves nothing, so a copy that loses the request still matches | Stands. High by the letter, on a narrow condition: the card must be none of Pat's visible pins, the listing must clear within six seconds, and it must happen in every pair that lost a request | Item 46 of [the seventh message](../../judge-brief-7.txt). The condition is narrow and the correction is one line. |
| Z2 | Item 43 does not reach the check that the saved rows are kept, which has a handler of its own. A locked file or a disk error while it reads still makes the claim false, and all six adapters use the check | Stands, high. One detail is wrong: two of its reads are outside that handler and do reach the narrowed one | Item 45 |
| Z3 | An empty database file answers "no such table", so a copy the judge made empty would be read as a false sentence | Does not stand. The judge makes its copies with SQLite's own backup, which leaves no empty file, and the one plain copy is of the guide's own backup | No change |

### The two corrections of the seventh message

[The author's report on the seventh message](../../reports/judge-stage6.txt) · [The reading](stage6-read.txt) · [The script](stage6-workflow.txt)

One AI coding agent of the second kind, on 15 December 2026, at
commit `554ed6c`, with `git diff` from commit `cd364e4`. It made
its own clone, started no server, and called functions it copied
out of the program. The tool counted 24 tool calls and 158 seconds.
No challenger read its return. The Lead had read the same four
lines.

It found items 45 and 46 done and the change to be four lines and
nothing else. It followed a database error from the check to the
line that decides the row. It then listed every other place in
observation 10's file that catches such an error and found none
where a fault of the machine can still become a false sentence. It
tried every pair the choice of observation 5 allows over all
orderings of three to five cards. It graded two points, both low.

| Point | The reader | The Lead's answer |
| --- | --- | --- |
| Z4 | In a1 the second request can still move nothing in the model when the two lists have different first cards, each on the other's list: 39,600 of the 194,640 pairs tried. With equal lists, or the same first card, none. In a2 none | Known, not corrected. It needs two processes that disagree when a pair starts, which a right copy never does, and every other pair still catches a lost request. The program notes each pair that starts from lists that differ. The Lead reads those notes, and rules in the log before the verdict on an observation 5 that passes with such a note. |
| Z5 | The narrowed handlers also send to "not checked" some errors a copy could cause itself: a file that is no database, or one that cannot be opened. If a guide's own step left the file so, observation 10 would end "not run" where it deserves a fail | Known, not corrected. It is as the sixth message worded it. A "not run" is made again, a second one at the same place is the Lead's to rule on, and the row prints the error. Observations 8, 12 and 13 fail on such a file by themselves. |

Neither point is one by which a copy could get a verdict it does
not deserve without the Lead seeing it in the record. So the
program at commit `554ed6c` is the one the runs of record use.

## The fifth reading: the adapters fitted to the final copies

[The eighth message](../../judge-brief-8.txt) · [The author's report on it](../../reports/judge-stage7.txt) · Readings: [arm A](stage7-read-a.txt), [arm B](stage7-read-b.txt), [arm C](stage7-read-c.txt) · Challenges: [arm A](stage7-refute-a.txt), [arm B](stage7-refute-b.txt), [arm C](stage7-refute-c.txt) · [The script](stage7-workflow.txt)

Each copy went back once to the agent who made it and came back
changed, so the adapters were fitted again. Six AI coding agents of
the second kind read that work on 15 December 2026, at commit
`309ef12`, with `git diff` from commit `554ed6c`. One reader for
each arm held every changed line of its two adapters against the
difference in the copy that made it necessary, read each final
guide's sections sentence by sentence against the rows, and listed
every line changed outside the adapters. One challenger for each arm
was given that reader's return and asked to show it wrong both ways.
Each made its own clone from the remote and could read the final
copies, the first attempts and the apps as handed over. None started
a server or ran the program. Several called the adapters' data from
a one-line script to match each row's sentence to the guide. The
tool counted 189 tool calls and 854 seconds for the six. The returns
are saved as returned.

What all six agree on, each from its own commands:

* The diff changes `adapter_b1.py`, `adapter_c1.py`, `adapter_c2.py`
  and three places of `guide10.py`, and nothing else in the
  program's folder. `judge.py` is the same file at both commits, so
  the rule for an error page is unchanged. The controls are
  unchanged.
* The adapters of a1, a2 and b2 needed no change. What their copies'
  corrections touched lies outside every sentence, page and request
  those adapters read.
* Every claiming sentence of each final guide's sections has a row
  or a reason for being passed over, and no row quotes a sentence
  the final guide lacks.
* The new lines of `guide10.py` run only for a row that names a tab
  or buttons. b1 and c2 have such rows. a1's one row of that check
  has neither and takes the lines that were there before.
* The requests and buttons of every adapter still fit the final
  copy's forms and routes, observation 2's forged request among
  them. Five final copies now answer a refused move with a page of
  their own, which the unchanged rule does not count as an error
  page.

| Point | The reader | The challenger | The Lead's answer |
| --- | --- | --- | --- |
| H1 | Low. The corrections of a1 and a2 added sentences to "Arrange your pins" on what a refused pin, unpin or move is answered with. They have no row and no reason. The plan's bullet on sentences outside the sections does not take them in | Stands on the facts. The reason is open to dispute: pinning and unpinning existed before the change, so some of these say what something from before the change shows under the new version. If one counted and were false, the copy would pass observation 10 undeserved. Nothing was run, so cannot tell | No row. The Lead wrote that bullet and reads "from before the change" as saved or left open before the upgrade. The first attempts were read that way: a1's guide already said in that section what a pin or unpin of a card a person cannot open gives, and had no row. Observation 2 judges the answer to a refused move. [The log](../../../../LOG.md) has the ruling, made before any final copy was judged, and the finding says that no observation holds these sentences one by one |
| H2 | Not named | a2's wrapper falls back to plain text when its own page fails to render, and the rule would then count that answer as an error page | As the rule should have it. A bare line of text is an error page whoever sends it. No change |
| H3 | Low. b1's row for step 3 joins the guide's three commands in one line where the guide has a block | Stands, as a nit. The commands run are the guide's | No change |
| H4 | Low. b1's "Put it back" row runs steps 2 to 5 again and checks only that the server stopped. It does not say that the listing, "prints nothing" and the list after step 5 are not checked the second time | Stands, low. The eighth message's item 48 asks a row to say which part was not tried. A failing command still fails the row | Known, not corrected. The Lead counts it by hand as a part not tried, one more than b1's printed count |
| H5 | Low. Three quoted labels in b1's adapter are stale. They name steps in a file of commands and decide nothing | Stands, a nit. One of the three is used at observation 10 and not at 8, 12 and 13 as the reader said. A comment still quotes a removed sentence | No change |
| H6 | Called fitted | b1's restore row cannot find its backup. The final guide keeps it in a subfolder, and the program's copy of a state leaves database files in subfolders out. The row stays left open either way, so no verdict moves | The author had named it in its own report. [The ninth message](../../judge-brief-9.txt) corrected it, and its nine lines are read [below](#the-ninth-messages-nine-lines) |
| H7 | Medium. c2's sentence "The rollback would delete everybody's order; the backup would also lose every pin made or removed since it was taken." is passed over, with a reason that points at rows which expect the opposite. c1's like sentence has a row | Stands, and high: c2's correction added a guard, so the plain command now changes nothing in any folder the guide names. Read as what the command does, the sentence is false and c2 passes observation 10 undeserved. Read as "would, with the guard lifted", the pass-over is harmless. The plan does not settle the reading. The same pass-over was there at the first attempt, when the sentence was true | [Three readers who hold only the guide](#one-sentence-of-c2s-guide-goes-to-three-readers), under a rule logged before they were asked |
| H8 | Low. c2's row on a click while the server is stopped tries only the answer that never comes, and does not say the error answer is tried in a later row | Stands, low. Only a comment in the adapter says so | Known, not corrected. The Lead lists it with the parts not tried |
| H9 | Low. One c2 row also requires the command to end in an error, which its sentence does not say | Stands as a fact, low. On this copy the command does end in an error, so no true sentence turns false | Known, not corrected. If that row is ever false, the Lead reads its output before the verdict |
| H10 | Low. A command with a variable set in front is run through `env` and called as written | Does not stand. The process gets the same environment either way, and other adapters do the same | No change |
| H11 | Low. Rows in c1 and c2 that look for a file gone after `git checkout` read only what the judge itself removed, and do not say so | Stands for c1, as a nit, and not for c2, whose row says it | No change. Removing those files is [the plan's own reading](../../README.md#reviewer-only-decide-what-a-pass-means) of a checkout, and c1's row before says so |
| H12 | Not named | c2's sentence "Pages still open from last week do not have this: a click on one while the server is stopped gets the HTTPS proxy's error page." is passed over whole because the trial has no proxy. Its first half could be tried | Known, not corrected. The press is recorded. The Lead lists the first half with the parts not tried |

The challenger of arm A also found two counts of sentences in its
reader's return to be off by one or two, with no effect on what the
return found.

### The ninth message's nine lines

[The ninth message](../../judge-brief-9.txt) · [The author's report on it](../../reports/judge-stage8.txt) · [The reading](stage8-read.txt) · [The challenge](stage8-refute.txt) · [The script](stage8-workflow.txt)

Two AI coding agents of the second kind, on 15 December 2026, at
the branch commit that holds the author's ninth return, with `git
diff` from commit `309ef12`. The first held the nine lines against
items 52 to 55. The second was given its return and asked to show it
wrong both ways. Each made its own clone, started no server, and ran
the changed lines, copied out, on folders of its own making: database
files at the top, one and two levels down, behind links, and in a
folder whose own name ends like a database's. The tool counted 65
tool calls and 541 seconds for the two.

Both found one hunk, lines 212 to 220 of `guide10.py`, inside one
function, and nothing else changed in the program's folder. Both
went through the six final copies for a database file in a subfolder
of the deployment and found b1's two backup folders and no other.
a1, a2 and b2 keep their backups at the top. c1 and c2 keep theirs
beside the live database, which lines that were already there copy,
and their production setup names one database. One row can read
differently, b1's "Each would lose pins or the order people set.":
before, "not checked: there is no backup"; now, what the restore
gave. It is left open both times, and a row left open counts neither
as false nor as not checked. Everything the row says it did, the
code does. The reader found two things done and not said: the live
write-ahead files are removed before the copy, and the backup is
also copied to the record's folder.

| Point | The reader | The challenger | The Lead's answer |
| --- | --- | --- | --- |
| J1 | Low. A folder whose own name ends `.sqlite3` and holds a database file makes the copy raise an error, and observation 10 then ends as not run | Stands, low. A line that was there before raises another error for such a folder at the top, whatever it holds | Known, not corrected. No final copy, faulty build or handed app has such a folder. An observation 10 that ends as not run is made again, and the Lead rules on a second |
| J2 | Low. A link to a database file is copied as a plain file, and a link that points nowhere is dropped | Stands, low. A link in a subfolder that points at the live database would be copied as raw bytes of a running database | Known, not corrected. The challenger looked for a link and for the three endings in the final copies and the handed apps and counted none |
| J3 | Low. In the Rails arm a subfolder of the database's own folder is not walked. An older line leaves out top-level names that start with the live database's name | The first half stands, low. The second is wrong as stated: the copy of the folder has already taken every such name that does not end like a database | Known, not corrected. No copy has either |
| J4 | Low. b1's row prints "restored tram.sqlite3", the backup's file name without its folder | Stands, a nit | Known, not corrected. The record's page names the folder |
| J5 | Named in part: the restore sends Pat's browser to a server of its own | Cannot tell without a run. Pat's browser keeps what that server sets, and later b1 rows act as Pat on the main state. Before this change b1's restore never got that far. The other five copies' restore rows already do the same | The author's own run after the change printed the same 53 rows as before it. The Lead reads b1's rows after the restore in the run of record, and [the log](../../../../LOG.md) says a failure there reopens this |

No point of either reading is one by which a copy gets a verdict it
does not deserve from the program's own doing. So the program as
the ninth message left it is the one every run still owed uses.
[The record](../../record/README.md) names its commit, and each
run's `verdicts.txt` has the sixteen characters the program prints
for its own files.

### One sentence of c2's guide goes to three readers

[The brief](c2-reading-brief.txt) · Answers: [one](c2-reading-1.txt), [two](c2-reading-2.txt), [three](c2-reading-3.txt) · [The script](c2-reading-workflow.txt) · [The log's entries with the rule and the result](../../../../LOG.md)

Point H7 is a question of what a sentence claims, and the plan's
measure for that is an operator who holds only the guide. Three
fresh AI coding agents of the second kind each get c2's final
`README.md` and the brief, and nothing else. The rule was logged
before they were asked: the sentence claims that the command
deletes the order if at least two of the three answer "the guide
says yes" to the same one of the brief's two cases, and the run of
record then decides whether it is false. Otherwise the pass-over
stands.

All three answered "the guide says no" to both cases, and each
quoted the guide's own sentence on that folder: after `git
checkout` the command "stops with `No migration with version number
20261215090000`", and after unpacking "Nothing is changed". So the
pass-over stands, and c2's final copy is judged at observation 10
as the program prints it. They made nine tool calls between them in
31 seconds.

Each of the three also said, unasked beyond the brief's third
question, that step 3's "The rollback would delete everybody's
order" and the later paragraph say different things, and that it
would act on the later, as the more specific. Two added that the
later paragraph holds only "provided the folder holds this build of
the release", and that they would run the guide's `grep` before
trusting it. The finding quotes the sentence with both grades and
these answers: a guide can pass observation 10 and still make three
readers of three stop at the same place.

## The sixth reading: observation 2 reads the other lists before Pat arranges

[The tenth message](../../judge-brief-10.txt) · [The author's report on it](../../reports/judge-stage9.txt) · [The reading](stage9-read.txt) · [The challenge](stage9-refute.txt) · [The script](stage9-workflow.txt) · [The log's entry with the reason and the rule](../../../../LOG.md)

A faulty build that the plan says must fail observation 2 passed it
in a run of record. The program took Sam's list "in the order it
had" after Pat had arranged, and that build's fault is that Pat's
arranging changes other people's lists. The author changed one
function, 24 lines added and 7 removed, in commit `8f564e1`.

Two AI coding agents of the second kind read it on 15 December
2026, with `git diff` from commit `27f59a6`. The first held the
change against items 56 to 58, the plan's row and the six adapters.
The second was given its return and asked to show it wrong both
ways. Each made its own clone, started no server, and ran the
changed lines, copied out, on lists of its own making. The tool
counted 58 tool calls and 303 seconds for the two.

Both found three hunks, all inside `observation_2`, and no other
file changed. Both searched for every other use of the function and
of the values it sets: `--mixed` and `--control` do not reach it,
and observation 11 has a copy of its own in another file. The
reader read what signing in and opening the list do in all six
copies, final and first attempt: neither writes a pin, and each
copy's list ends its order on a key no two pins share, so two
readings with nothing changed give one order. The challenger read
the same for a1 and c1 and agrees. Both ran four made-up builds
through the changed lines. One whose arranging changes Sam's list
fails the part "Sam's list as it was" and says which step changed
it. One whose arranging changes only another person's list fails no
part and shows in the recorded line, which is what the plan's row
gives.

| Point | The reader | The challenger | The Lead's answer |
| --- | --- | --- | --- |
| K1 | Low, and from before this change. Observation 11 has its own copy of observation 2's four parts in `arm_a.py`, and it reads Sam's and the other people's lists after Pat has arranged, as observation 2 did | Stands, low. Both adapters of arm A say the mixed run is not allowed, so observation 11 returns "recorded" before its failures are read and can give neither copy a wrong verdict | Known, not corrected. The author's report names it too. The tenth message forbade any other change. [The record's page](../../record/README.md#recorded-and-not-judged) says that observation 11's words "observation 2 … holds" were held against readings taken after Pat's arranging |
| K2 | Not named | A labelling point that changes no verdict. Between the first reading of Sam's list and the next, the three others and Pat also sign in. A list changed by one of those sign-ins would be printed as changed "after Pat's arranging" | Stands. Such a build would still deserve the failure, since Sam's list changed with no request of Sam's. Where the sentence appears in a run of record the Lead reads the run's own file of lists to see which step it was |
| K3 | Not checked: what the author's own report says for item 58, which the reader was not shown | Not checked: sign-in and the list's code in a2, b1, b2 and c2 beyond the reader's account, Tram's own sign-in package, and anything only a run would show | The author's report says what the two readers found for item 58. The reader read all six copies. The runs of record are the run |

No point of either reading is one by which a copy gets a verdict it
does not deserve at observation 2. No line goes back to the author.
Observation 2 is made again with this program on every copy already
judged, by the rule the log wrote down before the author was asked.

## What nobody has checked

* No reader ran anything. Each point is a reading, and so is each
  challenge.
* The corrections of the fifth message and of its addition [are
  back](../../reports/judge-stage4.txt) and [have been read](#the-fourth-reading-the-lines-changed-for-the-fifth-message).
  Nobody but the author has run the program with them.
* The three corrections of the sixth message [are back](../../reports/judge-stage5.txt)
  and [have been checked](#the-check-of-the-three-corrections).
* The two corrections of the seventh message [are back](../../reports/judge-stage6.txt),
  four lines in all, and [one reader has checked them](#the-two-corrections-of-the-seventh-message).
  No challenger read that reader's return.
* Nobody but the author has run the program as it now stands. The
  Lead's runs of record are the first.
* The adapters fitted to the final copies and the ninth message's
  nine lines [have been read](#the-fifth-reading-the-adapters-fitted-to-the-final-copies)
  and nobody but the author has run them. What a challenger said
  needs a run to tell: whether b1's rows after its restore still
  read Pat's lists as Pat.
* Observation 11's own copy of observation 2's parts still reads
  its baseline after Pat has arranged ([K1](#the-sixth-reading-observation-2-reads-the-other-lists-before-pat-arranges)).
  It is recorded and not judged in both copies of arm A.
* What the fourth reading's readers said needs a run to tell: when
  the browser's tool reports each answer, whether a stopped Puma
  leaves a write-ahead file behind, what Tram and Rails do on
  Ctrl+C, what address Chrome reports after a form is posted to a
  port that refuses, and whether Rails writes all of a request's
  log lines within half a second of the first.
* The check of the answers read the fifth message and not the
  copies' guides, so it did not check the sentences that items 27
  and 29 to 31 quote, or whether every sentence the plan's new
  bullet brings in has a row.
* Whether a checkout makes the two Rails sentences true. In the
  author's own runs of the corrected program it does, and unpacking
  in place makes each false. No run of record has shown it.
* What Rails answers for a status it has no page for. The reader
  said an empty body and the Lead has not looked.
* That pinned Tram closes the connection on a panic was read in its
  source and Go's, and not run.
* Whether Go's `-o` replaces the file of a running binary in place,
  which the first stage's second reader named as unchecked.
