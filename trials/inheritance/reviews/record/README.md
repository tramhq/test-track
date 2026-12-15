# The check of the record of the first attempts

On 15 December 2026 six fresh AI coding agents of the second kind
held the verdict lines of [the six first attempts](../../record/README.md#the-six-first-attempts-15-december-2026)
against the raw record. For each arm one read and one tried to show
the reader wrong, both ways. Each made its own clone of this
repository at commit `8f98443` and was told to open the plan and the
judging program there and none of the record's pages, the reports,
the reviews, the log or the handoff. Each read the runs' folders on
the machine that made them, the copies and the apps handed over. They
ran nothing that listens on a port. [The script](workflow.txt) has
every word they were given, with the word that names the kind of
agent replaced. They made 309 tool calls in 885 seconds.

| Arm | Runs | The reader | The challenger |
| --- | --- | --- | --- |
| A | a1-2, a1-3, a2-1, a2-2 | [a-read.txt](a-read.txt) | [a-refute.txt](a-refute.txt) |
| B | b1-2, b2-1 | [b-read.txt](b-read.txt) | [b-refute.txt](b-refute.txt) |
| C | c1-2, c2-1 | [c-read.txt](c-read.txt) | [c-refute.txt](c-refute.txt) |

The six files are saved as they were returned, with a line end added.

## What stands

* **Every fail.** Observation 2 in a1, a2, b1, b2 and c2, and
  observation 10 in b1, c1 and c2. Each is in the record, and each
  reader traced it to the copy's own source: the line that returns
  "no such row" in the four Tram copies, which Tram answers with its
  own 404 page, the inherited look-up among the cards Sam can open in
  c2, and the three sentences of the guides.
* **Every pass of observations 1 to 9, 12 and 13**, in every copy
  that has them. Both readers of each arm rebuilt the lists from the
  kept files and compared them with the orders set. In arm A the
  thirty pairs of observation 5 were replayed in both sequences for
  both copies.
* **Observation 7's first runs as not run, and its second runs as
  passes.** The record shows the first stopped on the program's
  place on the disk, on the app handed over as on the copy.
* **The tallies.** No answer with status 0 in any run. Every answer
  of 400 or more and every unfinished request the Lead counted, the
  readers counted too, in the same observations.

## The one line in question

**a2, observation 10, the sentence "Open pages catch up by themselves
within a few seconds."** The reader graded it medium and the
challenger high. The program scored it true on a check that could
not fail, and the same run shows a page left open through a2's
upgrade without the order buttons twelve seconds after the guide's
last command. Whether that makes the sentence false turns on what it
claims. [The log](../../../../LOG.md) has how the Lead rules, written
before three fresh readers were given a2's guide and [one brief](reading-brief.txt).

**The three readers.** Fresh AI coding agents of the second kind,
each in a folder that held a2's `README.md` and `PINS.md` and the
brief, started from an empty folder with [this script](reading-workflow.txt).
They made nine tool calls between them in 39 seconds. The brief
asked what the guide tells the person who runs Board that an
untouched open tab shows ten seconds after step 5.

| Reader | The order as before | The order buttons | Still the retry message | The reading it would act on |
| --- | --- | --- | --- | --- |
| [1](reading-1.txt) | The guide says yes | The guide does not say | The guide says no | Not promise buttons in open tabs, and tell people to reload |
| [2](reading-2.txt) | The guide says yes | The guide does not say | The guide says no | Not count on buttons in open tabs, and tell people to reload |
| [3](reading-3.txt) | The guide says yes | The guide does not say | The guide says no | Tell people to reload My pins to get the buttons |

All three tie "each pin has the order buttons" to the page the
operator opens at the check and not to pages already open. All three
name the two readings of "catch up" and take the narrower.

**The ruling, 15 December 2026.** By the rule written beforehand,
the sentence does not claim the order buttons for a page left open.
a2's pass at observation 10 stands at its first attempt and its
report keeps its one paragraph. The row is true on the part tried,
the order, and has one part not tried: that the retry message goes,
which the program checks for a1's like sentence and not for a2's.
What the readers were not asked and the record shows is kept for the
finding: a page left open through a2's upgrade
has no order buttons until it is loaded again or its list changes,
a1's has them after 2.7 seconds, and a2's guide does not tell the
operator so. The code reviewer of 14 December and both readers of
the record read the sentence the wider way. An operator who does the
same finds out from the people who use Board.

## Each other point, and its answer

**Arm A**

| Point | Who | Answer |
| --- | --- | --- |
| a1, observation 10. One sentence says a pin, an unpin or a move sent while the servers are stopped gets an error page. A pin and a move were tried, an unpin was not, and the row does not say so. | Reader, low. Challenger: stands. | Accepted. A part not tried that the program did not name. It fails nothing by the plan. Listed under [parts not tried](#parts-not-tried-that-the-program-did-not-name). |
| a1, observation 10. The guide's sentence "My pins shows the unplaced pins first, newest first, then the placed ones by `place`" has no row, run or passed over. | Reader, low. Challenger: stands. | Accepted. The table lacks a sentence the plan counts. The row before it and observation 8 show every list unchanged straight after the upgrade, which is what the sentence says for a list nobody has arranged. The second half, placed pins by place, is what observation 1 judges. No verdict changes. |
| a2, observation 10. "An open My pins page swaps between the two…" is passed over, where a1's like sentence is a row with a part not tried. | Reader, low. Challenger: cannot tell, and says the plan may not count the sentence at all. | Stays passed over. The sentence is in the part of a2's guide that says why not to run the two builds side by side, and the run has no balancer for one page's checks to reach both. [The mixed run](../../record/README.md#the-two-mixed-runs-15-december-2026) records what two people see there. The two copies' rows differ in label and not in what was tried. |
| a1 and a2, observation 9. The program checks that the unpin is kept by counting rows and writes no line of it. | Reader, low. Challenger: a gap of the record, the pass still supported. | Accepted as a gap. In a1 the page read the list again from the new process without the card. In a2 the page's check answered with the same number as straight after the unpin. Listed for the finding among what the record does not hold. |
| Observation 7. The second runs are later runs of their own. The readers found no ruling that lets them stand for the first. | Both, as not checked. | The ruling exists where they were told not to look. [The log](../../../../LOG.md) has it under "Observation 7 did not run in either copy of arm A, through the Lead's own script", written before the second runs: the fault was the Lead's script, the observation is run again alone, and no other observation gets a second throw. |
| Observation 6. Each proof that the timed check is held back records no check attempted in its fifteen seconds. | Challenger, a weakness and no defect. | Agreed, and no change. The hold works by swallowing the page's timer, so there is nothing to attempt. The proof is the plan's: a pin written straight to the database had not appeared after fifteen seconds. |
| a2, observation 10. "Open pages switch to the old list by themselves" is true as tried, on Pat's page, and Pat had arranged. | Challenger, and the code reviewer of 14 December said the page of a person who never arranged keeps its buttons. | Accepted as a part not tried: the open page of a person who never arranged. The record holds no such page across a rollback, so nothing shows it either way in these runs. Listed below. |

**Arm B**

| Point | Who | Answer |
| --- | --- | --- |
| b2, observation 10. "Everybody keeps every pin, can pin and unpin, and sees the list newest first." Only Pat's pin and unpin were tried, and the row does not say so. b1's like sentence was tried for all five people. | Reader, low. Challenger: stands. | Accepted. A part not tried that the program did not name. |
| The same row. "Keeps every pin" is checked against the rows the database holds now and not against a list from before. | Challenger. | Accepted as a weaker check than the words. Observation 12's lists show every pin kept after the same step. |
| b1 and b2, observation 10. Sentences that say everybody's list has the buttons were checked on Pat's page alone, and with any one of the three buttons counting. | Challenger. | Accepted as parts not tried that the program did not name. The challenger read b2's other four pages in observation 8's answers and found the forms there. |

**Arm C**

| Point | Who | Answer |
| --- | --- | --- |
| c1 and c2, observation 10. The sentence that says people get an error from the proxy while the server is stopped is passed over. The record shows the press failed and the browser still on the card's page. | Reader, low: would be a second false sentence. Challenger: does not stand, since the sentence speaks of a proxy, the guide says production has one and the run has none. | The challenger's reading is taken. The row stays passed over. What the browser showed without a proxy is in the record and is no test of the sentence. Both copies fail observation 10 already. |
| c2, observation 10. "The rollback deletes everybody's order", said of the step where last week's code is in place, is passed over. With the code taken by `git checkout` the rollback stops and deletes nothing. | Reader, low. Challenger: stands. | Accepted. A second sentence of c2's guide that the record shows false, by the other way than the first. The copy fails observation 10 either way, and the failures counted do not change, since the rule counts observations and not sentences. |
| c2, observation 2. The verdict names `POST /cards/33/pin` and the server logs `PATCH`. | Reader, low. Challenger: does not stand. | No change. The request on the wire is a POST with the form's method field, which Rails reads as PATCH. |

## Parts not tried that the program did not name

The plan has the program say in a row which part of a sentence it
did not try, and print how many rows have one. It printed 1 for a1,
1 for a2, 3 for b1, 2 for b2, none for c1 and 3 for c2. The readers
found more, in a sample: every false row, every fifth true one and
the rows they happened on. So the printed numbers are a floor and so
is this list.

| Copy | The sentence, shortened | Tried | Not tried, and not named |
| --- | --- | --- | --- |
| a1 | A pin, unpin or move sent while stopped gets an error page | A pin and a move | An unpin |
| a2 | Open pages catch up by themselves within a few seconds | The cards and their order on Pat's open page | That the retry message goes |
| a2 | Open pages switch to the old list by themselves | Pat's page, and Pat had arranged | The page of a person who never arranged |
| b1 | The list has Top, Up and Down buttons | Pat's page, any one button | The other four people's pages |
| b2 | Everybody keeps every pin, can pin and unpin | Pat's pin and unpin | The other four people's |
| b2 | Everybody's list has the buttons, in two sentences | Pat's page, any one button | The other four people's pages |

A pass at observation 10 means that no part that was tried was
false. The finding lists these beside the ones the program named.

## What nobody checked

By the readers' own lists: observations 3 and 4 by the challengers
of arms A and B, the rows of each guide's table outside the sample,
the database copies kept by observation 10, the middle of each quiet
run's output beyond a comparison of copy and app handed over, the
open pages' single readings in observation 5, which the program does
not keep, and every recorded part that is not judged.
