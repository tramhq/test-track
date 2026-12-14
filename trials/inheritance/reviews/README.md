# The review of the inheritance plan

[The plan](../README.md) · [The method review](plan-method.txt) · [The ground review](plan-ground.txt) · [The script that started both](plan-workflow.txt) · [Drew's brief](../brief.md)

Two AI coding agents of one kind read the plan's first version, at
commit `7156fc2`, each in a clone made from the remote and with
nothing the Lead said outside the repository. One held the method
against Drew's brief. The other checked what the plan said about
Board and Tram in the code, and tried what it could on this machine.
Their returns are saved as returned. This page is the Lead's answer
to every point. The plan's second version carries the fixes.

The two reviews changed the plan in five ways that matter.

* What Tram's migrations can and cannot do is now written down as
  known before the run, and nothing settled by that reading is counted
  as a finding.
* Three observations that could have failed a correct copy are
  rewritten, and one that could not be run at all is replaced.
* The fault that could not be built on Tram is replaced by one that
  can be built in any design.
* The comparison no longer waits on a condition that was sure to be
  met. It runs, on two small apps that start level, and the plan says
  why.
* The recommendation is no longer written down in advance as a
  forecast alone. A rule fixed before the run says which result gives
  which recommendation.

## The method review

M is [plan-method.txt](plan-method.txt), numbered as there.

| Point | Answer |
| --- | --- |
| M1. The plan's own example of F3 cannot be made on a table with rows, so the rung that catches F3 turns on the fault agent's choice. | **Fixed.** F3 is now one exact fault that any design allows: a pin whose place was never set is left out of the new list. A faulty build must finish its upgrade on the saved state. That Tram's migrations cannot break the old version's insert is written as known. |
| M2. Observation 2 and F1 assume an arranging request names one person's rows. With cards named and the account taken from the session, a correct copy fails. | **Fixed.** The two people now hold different pins that overlap. The forged request names cards only the other has pinned. The pass line is about what each list holds afterwards. F1 is taking what the form names without holding it against the person's own pins, which exists in both designs. |
| M3. F2 is invisible if the seed pins in card order. | **Fixed.** The seed writes out each person's order, and it matches neither the cards' numbers nor their titles in either direction. |
| M4. The recommendation was stated before the run and only an unreachable outcome withdrew it. Several results had no line. | **Fixed.** "Which recommendation follows" asks three questions in a fixed order, with a line for a maintainer's own test catching the faults, for Rails doing better or worse, for no failure at all and for the cost sitting elsewhere. The Lead's forecast is kept apart under "What the Lead expects". The line that let the Lead write a new part after seeing results is gone. |
| M5. The comparison did not compare like with like: another starting app, other obligations, measures that only fit Tram, one maintainer against two, a way back that might not count, and an existing Rails app left unused. | **Fixed, by a different design.** Arm B is Board when pins were its only feature, moved to the same pin. Arm C is a Rails app built from the same first request. Both must pass the first trial's scenario, get the same request, and have two maintainers. Each rung of the ladder and each counted word is defined for both frameworks. A rollback is now whatever the copy's guide says, so a way back counts and is held to the same observations. The reference app needs a newer Ruby than this machine has and is far larger than the part compared, and the plan says so. |
| M6. The condition for the comparison was close to sure to be met, and the labels decided it. | **Accepted.** There is no condition now. The plan says why the comparison could change the recommendation in either direction. |
| M7. "The first rung that catches it" could not always be decided. | **Fixed.** Rungs 1 to 4 catch on a status other than 0 or a failing test. Rung 5 is judged by two readers apart, and a difference is reported as disputed. A faulty build must pass the check of generated files, so the way a fault was made cannot trip a rung. Faults are made from the final copy with the most observations passed, tests are taken at the final commit, and a test the app had and the maintainer changed has a cost label of its own. F4 is expected to fail observation 5 as well as 6. |
| M8. The request and the brief tell a maintainer what will be tested. | **Partly fixed, partly kept.** Drew's brief says to tell the maintainers the user requirements, and each requirement has an observation. The plan now says so in place of claiming the brief points at no fault. Taken out of the brief: the sentence that weighted the second part of the request, and the report item that asked which rollback steps were run. Kept, and listed as limits: that last week's version is the commit handed over, the line about the log, and the rule against opening this repository. |
| M9. Thirteen observations each left something for a judge to decide. | **Fixed one by one.** Observation 1 fails on any wrong run. 3 uses a card moved away and back and a removal by a manager, which Board can do. 5 passes any order the two requests give when applied one after the other. 6 names the hold and proves it before each run. 7 no longer runs old test files against a changed copy. 8 counts rows. 9 says what being told means and where the pin is tried. 10 fails a copy on a false sentence. 11 treats a silent guide as one that forbids. 12 does every command of the guide's rollback and lists pins on cards the person can open. 13 judges no placement. |
| M10. The four labels gave no single answer on Board's own code. | **Accepted, and the unit is changed.** Part 1 no longer labels lines. Readers list mechanisms, with every place each is written and whether those lines also carry a rule. Agreement is measured on the list of mechanisms. |
| M11. A maintainer who follows Board's own style is scored as bypassing Tram. | **Fixed.** For each bypass the readers say whether the inherited code does the same in that file, and the plan forbids presenting house style as a gap in the framework. |
| M12. The quiet trial's budgets were called a promise to a user. | **Fixed.** Promise 3 is what Board's guide tells a maintainer. The six seconds are this trial's budget. |
| M13. Three texts defined a rollback three ways. | **Fixed.** One definition, under "What must stay true", and observation 12 uses it. |
| M14. Corrections were underspecified. | **Fixed.** Comparisons use first attempts and faults use final copies. The Lead writes the report from the program's output in a user's words, one paragraph for each failed observation, and saves it before sending. |
| M15. Something disabled and restored between commits does not show. | **Accepted as a limit**, stated where the log is described. |
| M16. Reviewer effort measured the fit to the harness, not a review of the change. | **Fixed.** Every finished copy gets a code review by a fresh agent, and its tool calls and points are the count. Adapter lines are reported apart. |
| M17. What two maintainers and one change cannot show. | **Accepted.** Each is under "Limits known before the run". Arm A beside arm B now gives some contrast for growth. |
| M18. Another team cannot rerun the same agents. The Rails builder knows the trial. The large seed needs a generator. | **Partly fixed.** The Rails builder is given the first request and nothing else. Both seeds are programs kept in the folder. That the records name a kind and a tool and no settings is a stated limit. This repository keeps product names for agents out of its pages. |
| M19. The forecast for F4 rested on a wrong reading of Board's guide. | **Fixed.** With its socket open the page checks once a minute. The forecast now says F4 is caught by observations 5 and 6. |
| M20. The quiet run's instrument was built for an older pin. | **Not changed.** The hosted checks run the quiet list's two-process test on every pull request at Board's current pin. The full quiet run is one of the things the handoff says to see again when the pin moves. Observation 7 runs it on the app handed over first, so a failure there is seen before any copy is judged. |

## The ground review

G is [plan-ground.txt](plan-ground.txt), numbered as there.

| Point | Answer |
| --- | --- |
| G1. What Tram offers for a database is known from its source, and it settles rung 4 and the comparison's condition before anything runs. | **Accepted.** The plan has a new section, "What is known before anything runs", with what the reviewer read and ran. It says which two outcomes are thereby not findings. A second reader has still to check that reading. |
| G2. F2 can be invisible with the saved state as described. | **Fixed**, as M3. |
| G3. Observation 2 can fail a correct copy. | **Fixed**, as M2. |
| G4. The page's own check runs once a minute with the socket open, so the forecast for F4 was wrong. Holding the check back from outside works. | **Fixed.** The forecast is corrected. Observation 6 uses the hold the reviewer showed, and shows before each run that a pin written with no signal does not appear. |
| G5. Observation 7 would fail a correct copy on the test that fixes the statements of a pin. | **Fixed.** Earlier tests a maintainer changed are listed with their diff and counted under "disables". They are not judged in observation 7. |
| G6. Observation 3 cannot be done: Board has no way to leave a board or to be added back. | **Fixed.** It now uses a card moved away and back by a manager, and a removal by a manager. |
| G7. Nothing in the repository makes the saved state, and the demo's accounts do not sign in on a built server. | **Accepted.** The judging program's author writes the seed, with accounts a built server accepts. "Its owner" is gone. |
| G8. The saved state's counts did not add up. | **Fixed.** Pat has thirty pins on cards Pat can open, and two more that are hidden. Each is said. |
| G9. Rung 4 changes the tree it runs in. | **Fixed.** Every rung runs in a throwaway copy of the faulty tree. |
| G10. The log misses every `go` that Tram itself runs, and more. | **Accepted.** The plan now says what the log shows, which is the commands a maintainer typed, and lists what it does not. |
| G11. The list was also changed by the titles trial, so "the feature's third change" was wrong. | **Fixed.** The sentence is gone. Part 1 takes each change and the request it served from `git log`. |
| G12. Two rules for a void run. | **Fixed.** The invitation trial's rule is used as it stands. |
| G13. Board as handed over failing observation 1 shows nothing. | **Fixed.** The control is a copy that keeps the order only in the session. |
| G14. Observation 12 inherits the guide's "skip that step" for `migrate`. | **Accepted.** Observation 12 does what the copy's guide says and no more. |
| G15. Observation 9 was unclear about where a pin is tried and what counts as being told. | **Fixed**, as M9. |
| G16. Tram's own pages link to this repository. | **Accepted as a limit**, as in the invitation trial. |
| G17. No line said what happens if no copy passes. | **Fixed.** Faults are made from the final copy with the most observations passed, and a fault whose observation that copy already fails is not run. |
| G18. The request says about thirty pins and the saved state had twelve. | **Fixed.** Thirty. |
| G19. The plan did not say whether the handover includes the invite link. | **Fixed.** Arm A is `main` on the day, with the invite link if it has merged. The commit of each arm is written on the page before its maintainers start. |

## What nobody has checked

* The reading of Tram under "What is known before anything runs" is
  one reviewer's. A second reader has been asked the same of Tram's
  source on another branch's review and has not returned.
* Whether a new Rails app installs and runs on this machine. The
  reviewer showed only that the network allows the gems.
* Whether Board at `5a639c1` builds on the current pin with small
  changes. A builder finds out, and the plan's arm B depends on it.
* These answers themselves. A third agent checks them against the
  plan's second version before anything runs.
