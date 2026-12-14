# The review of the inheritance plan

[The plan](../README.md) · [The method review](plan-method.txt) · [The ground review](plan-ground.txt) · [The script that started both](plan-workflow.txt) · [The check of the answers](answers-check.txt) · [Its script](answers-workflow.txt) · [Drew's brief](../brief.md)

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

## The check of these answers

A third agent of the same kind read the plan's second version, at
commit `f19fcaa`, beside both reviews and the answers above. It was
asked four things: whether each fix is in the plan, whether the rule
for the recommendation gives one answer for every result, what is
newly wrong, and whether the plan's reading of Tram is right. It read
Tram's source again and ran SQLite statements. It built and ran
nothing else. [Its return](answers-check.txt) is saved as returned.
The plan's third version carries what follows.

**What it corrected in the reading of Tram.**

| Its point | Answer |
| --- | --- |
| Tram's migrate command also runs installers that the app owns, and each can run any SQL. Board passes such a list already. So "no step can change a saved row" is true of a migration step and not of an upgrade. | Fixed. The plan says both, and says what an installer lacks: it runs on every migrate, is tied to no version and leaves no record. Question 2's first recommendation now asks for that and no longer for something Tram half has. |
| A new table made by Tram's migration can refer to pins with a reference the database enforces. The old version's unpin is then refused. So a design that looks right can fail observation 12, and the plan said no Tram design could. | Fixed. It is in what is known. It is the new fault F5. The Lead's forecast for observation 12 now names this design as the one that fails. |
| Tram's repository tests an older build of its sample blog against upgraded data, and its guide prints the recipe. The plan said Tram gives nothing for this. | Fixed. The plan says Tram wrote the check for its own app and ships none to an app. Question 2's second recommendation is now "ship the rehearsal it already runs". |
| The guide shows the blog filling saved rows in app code, fifty at a time. | Added to what is known. |
| An added column is filled, and the claim holds for added columns only. | The bullet now says so and the bullet on new tables follows it. |

**What it found in the rule for the recommendation.**

| Its point | Answer |
| --- | --- |
| Failures only in observations 7, 9, 10 or 11 gave no recommendation. | Fixed. Every observation now belongs to one of three places: 1 to 4, 5 to 7, 8 to 13. |
| No failures, and Part 1 finds a repeated mechanism: no line. | Fixed. Part 1 then decides, by the mechanism that later requests changed most often. |
| Ties between places. | Fixed. A tie goes to the place across versions, then to the order itself, and the finding says there was a tie. |
| "Tram copies fail" could mean any or all, and the unit counted was not given. | Fixed. A place's score is failed observations per copy that runs it. T and R are sums over two copies each. All of it counts first attempts. |
| Two lines could both apply, and one pair pointed opposite ways. | Fixed. Question 2 is now four cases of T against R, and exactly one holds. |
| Question 3 could fire when the place was not saved rows, and said nothing for an arm whose faults did not run. | Fixed. It is asked only after three of question 2's lines, and only of faults that ran. |
| The place across processes rests on two copies and the others on four. | Kept, with scores taken per copy, and listed under the plan's limits. |
| Arm A failing where arm B passes changed no line. | Fixed. That is the case where T and R are both nought, and the recommendation is then about the mechanism of Part 1 that arm A's failing code touched. |
| The rule let the Lead depart from it. | Kept, and bounded. Drew left the verdict to the Lead. The finding states what the rule gives first, and any disagreement is a paragraph of its own. |
| The rehearsal recommended did not cover the observation the Lead expected to fail. | Fixed. The rehearsal now ends by coming back to the new version, which is observation 13. |

**What it found newly wrong or still open.**

| Its point | Answer |
| --- | --- |
| M1, M2, G4, G17. A fault may be impossible in a copy's design, visible to nobody, or only possible by breaking some other observation. An answer above claimed a sentence the plan did not hold. | Fixed. The plan now names three cases that end a fault before it runs, and each is recorded. F1's harm now includes a card the person never pinned. F4 says a pin and an unpin still tell the other process. |
| F3 in a design with no fill hides every pin and fails observations 1 and 8, not 13. | Fixed. F3's harm is one missing pin while every other still shows. Where that cannot be done, the fault ends under the rule above. |
| M5, M18. Arm C's builder had the first request alone, and the scenario it must pass moves cards and removes members. | Fixed. The builder is given one more sentence that asks for both, which is what Board at `5a639c1` does. |
| M5. Rails rungs 1 and 2 named no command. | Fixed. Both name one. |
| M7. Every faulty build must pass the framework's check of generated files, so that rung cannot catch a fault. | The plan says so, and that the finding reports it as not able to catch these faults and never as a miss. |
| M8. The answer said a limit was listed and it was not. | Listed now. |
| M10. How finely readers split mechanisms decides how often they agree. | The coarser split is used. |
| M20. The hosted job runs the whole quiet run, which the answer understated. | Right, and it makes the answer's reason stronger. The plan's text needed no change. |
| G6. The seed must make Pat a plain member and the mover a manager of both boards. | Fixed in the saved state. |
| G7. Arm C needs seeds of its own. | Fixed. |
| Observation 10 left "claims something" to the judge. | Fixed. A sentence claims something when it gives a command or says what a command, a version or a page does or shows. The judge lists what it ran and what it passed over. |
| Observation 12 in arm A no longer said how many processes. | Two, as the first version said. |
| The control: who builds it, from which copy, whether Rails gets one, and what "session" means. | Fixed. The judge's author makes one in each arm from a finished copy, and the order is forgotten when the person signs out. |
| The brief for arm C named Board's guides and forbade opening this repository, which tells a Rails maintainer what the trial is about. | Fixed in the brief's header: arm C's copy names its own guides and forbids any repository that holds a copy of the app. |

## The test of the rule

While Part 1 ran, one more agent of the second kind was given the
plan's third version and asked to write the rule for the
recommendation as a program, feed it made-up results and report where
the text gives no answer, two answers or an answer the rest of the
plan contradicts. It ran 72 results. 58 gave one answer, 3 were
results that cannot happen, and 11 stopped at a sentence the text
lacks. None gave two answers. [Its return](../part-1/rule.txt) is
saved as returned. Every change below was made on 14 December 2026,
before any maintainer started and before the judging program was
written.

| Point | Answer |
| --- | --- |
| S1 and 5.1. Nothing says how a copy that does not build, or an observation it cannot reach, counts. | **Fixed.** It counts as failed, in the scores and in T and R. |
| S2 and 5.3. A fault the judging program cannot see has no next step. | **Fixed.** The program is changed until it sees the fault, the change is logged, and every copy already judged is judged again. A harm the program cannot be made to see ends the fault. |
| S3 and 5.4. No rule for a tie on the mechanism "with the most such changes", and no word on which list decides. | **Fixed, without choosing.** The list on `main` decides. "Such changes" are later requests that had to change the mechanism. On a tie the rule names every tied mechanism and the Lead chooses in its own paragraph. Part 1's list was already in when this was written and five mechanisms tie, so a tie-break written now would be a choice dressed as a rule. |
| S4. Nothing says whether an unreliable Part 1 list still decides. | **Did not arise.** The readers named the same 49 of 53. |
| S5. "The mechanism that arm A's failing code touched" has no method, and no answer for none or several. | **Fixed.** The two readers who count lines name the lines at fault. Several mechanisms are all named and the Lead chooses. None gives nothing for Tram from that list. |
| S6, 3.9 and 5.5. Does an earlier test the maintainer changed count for question 3? Must one test catch every fault? Is one caught fault enough? | **Fixed.** A test written or changed in this change counts. Different tests may catch different faults. F3 and F5 must both have run on a Tram copy before the answer can become a page. |
| 3.8. Question 3 reads tests at the final commit, and everything else counts first attempts. | **Fixed.** A test counts only if it was in the copy at its first attempt. |
| 3.2. The forecast does not give its own last line. | **Recorded, not rewritten.** A dated paragraph under the forecast says so. A forecast is not mended after the fact. |
| 3.3, 3.5 and 3.6. Three lines of "What would show the Lead wrong" name results the rule maps elsewhere. | **Fixed.** Each now names the result as the rule reads it. |
| 3.12. Observation 7 holds the copy's own tests, which need not be about processes. | **Fixed.** For the score it is the quiet run alone. The copy's own tests are recorded for every arm and scored nowhere. |
| 3.13. The words of question 2's second line overstate what T counts. | **Fixed.** They now say "the Tram copies that started level with them". |
| 3.14. One failure across processes outweighs one across versions, because two copies run the first and four the second. | **Stays, as the limit it already was.** The first point above shows what it does to the forecast. |
| 5.2. No rule for which copy faults and the control are made from when two tie. | **Fixed.** The copy numbered 1, and the numbering is set when the maintainers are started. |
| 5.6. The line for "every score is nought" does not say whether questions 2 and 3 are asked. | **Fixed.** They are not. |
| 5.7. What the Rails copies fail outside 8, 10, 12 and 13 never reaches the recommendation. | **Meant, and now said.** The recommendation is for Tram. Those results are reported beside arm B's. |
| 4.7. The tie rule names two places and three can tie. | **Fixed.** |
| 4.11. An answer above says arm A failing where arm B passes is the case where T and R are both nought. | **Corrected here.** That holds only when arm C's copies pass 8, 10, 12 and 13 too. Otherwise T is less than R. |
| 4.22. The brief's header does not say that the app's name and folder are replaced for arm C. | **Fixed** in [the brief](../maintainer-brief.txt). |
| 5.8. Stale sentences. | **Corrected here and in the plan.** The answer to M1 above describes F3 as the second version had it, and [the plan's table](../README.md#prove-the-checks-can-fail-and-find-which-check-does) has it as it is. The answer to M18 says the Rails builder is given the first request and nothing else. It was given one more sentence, as the later row for M5 and M18 says. The plan's "both seeds" and "the seed" now say that each arm has its own. |

## The second test of the rule

A second agent of the second kind was given the amended plan and the
first test's return. It wrote the rule as a program of its own that
tries every reading the text leaves open, ran the first test's 72
results again and 53 new ones, and held each answer in the table
above against the plan. [Its return](../part-1/rule-2.txt) is saved
as returned, with [its program and cases](../part-1/rule-2/). Of the
125 results, 96 gave one answer, 10 gave a list for the Lead to
choose from as the rule now says, 3 cannot happen, and 16 turned on a
sentence that was missing or on two that disagree. Three of the
Lead's earlier fixes had opened a new gap. Every change below was
made on 14 December 2026, before any maintainer started and before
the judging program was written.

| Point | Answer |
| --- | --- |
| High. When an upgrade does not finish, the rule named 12 and 13 as examples and left the rest open, and the reading changes the recommendation. | **Fixed.** Such a copy fails those of 8, 9, 12 and 13 that its arm runs. It is not judged at 1 to 6, which count in no place for it, so a failed upgrade is counted across versions and not as a fault in the order. The plan now says where each observation starts. |
| High. A copy that does not build "fails every observation its arm runs", and observation 11 is run "only if the guide says". Two answers. | **Fixed.** Observation 11 is counted only for a copy whose guide says so in words, whatever else the copy does. |
| High. "Wrote or changed in this change" lets a test changed only in a correction decide question 3, against "a correction changes no number". | **Fixed.** The test must have been in the copy at its first attempt and no correction may have changed it. |
| High. A pass at an observation whose fault the program can never be made to see "does not count until it can", and nothing says what it counts as in the end. | **Fixed.** The fault ends and counts as not run. What each copy did at that observation stands as judged, and the finding says no faulty build was shown to fail it. |
| High. On the real list of Part 1 every result with all scores nought gives five mechanisms and no recommendation, while the rule opens with "One recommendation". | **Meant, and now said where the rule opens.** The Lead still does not choose a tie-break, for the reason given at the first test: the list was in before the tie was seen, so any rule written now would be a choice of the answer. The line of "What would show the Lead wrong" for that result now says the Lead must choose with a reason the rule did not supply. |
| Low. A control that never fails observation 1 has no next step. | **Fixed.** The judging program is changed until it does, the change is logged, and no copy of that arm is judged before then. |
| Low. The two readers who name the lines at fault may name different mechanisms. | **Fixed.** A mechanism counts when both name it. One that a single reader names is reported. |
| Low. Which copy the faults are made from can turn on a copy's own tests, which observation 7 no longer scores. | **Fixed.** Observation 7 counts there as in the score. |
| Low. A faulty build that cannot be made to build or to finish its upgrade has no rule. | **Fixed.** It is a fourth case that ends a fault before it runs. |
| Low. The dated note under the forecast says its last line holds only if both of arm A's copies fail across versions. Two made-up results show that false. | **Corrected in the note, which says it was.** The note is the Lead's own of the same day. The forecast above it is untouched. |
| Low. Question 2's fourth line reads every observation an arm A copy failed, so a relay failure can pick the mechanism for a recommendation about versions. | **Fixed.** It reads observations 8 to 13. |
| Low. A test that already fails at the final commit catches every fault. | **Fixed.** A command or a test that fails in the same way without the fault catches nothing. |
| Low. The mechanisms page says 25 of the 42 are written in more than one place, and its own table has 24. It says the rule reads the list in one case, and there are two. One row leaves out a later change. | **Corrected** on [that page](../machinery.md). The count of 25 was the Lead's and was wrong by one. None of the three changes what the rule gives. |
| Low. Point 3.4 of the first test was not answered: the line on F3 and F5 in "What would show the Lead wrong" does not match question 3. | **Fixed.** It now names tests written at the first attempt, F2 where it ran, and that question 3 must be reached. The Lead missed the point the first time. |
| Low. Question 2's first line says "Tram's copies" where T counts arm B alone. | **Fixed.** |
| Low. Observation 10 could judge the section on upgrading Tram that arm B inherited, which is out of date. | **Fixed.** Observation 10 covers what a guide says about going from the version handed over to the copy and back. Sentences about an earlier upgrade or about moving the framework are passed over and listed. |
| Note. The plan's status lines are out of date. | **Fixed.** |
| Note. Only the mechanisms page says a move of Tram's pin is not a request. Counted as one, seven mechanisms would tie. | **Now in the rule.** |
| Note. Nothing says whether the list is made again if the invite link merges before arm A is handed over. | **Now said: it is not.** The tester counted the branch's rows in and got the same five. The Lead has not repeated that count. |
| Note. Nothing runs the tests of arm B's and arm C's copies, though the rule says they are recorded. | **Fixed.** The judge runs each copy's own test command once. |
| Note. "A builder who changes nothing else" is no longer true of arm B. | **Fixed**, with a link to the page that says what the Lead changed. |
| Note. The rule never reads the ladder's costs, faults F1 and F4, reviewer effort, what is used, adapted, bypassed or disabled, or the mechanisms a copy repeats. | **Meant.** The rule picks the recommendation. Those are what the finding reports beside it, and they are what Drew's question asks to see. |
| The agreement of Part 1's readers under three in four still has no rule. | **Did not arise**, as before. |

**Where the testing of the rule stops.** The first test found eleven
results with no answer. The second found sixteen that turn on a
reading. Most of those are results that are unlikely: a copy that
does not build, an upgrade that does not finish, a fault nobody can
make visible. Three came from the Lead's own fixes to the first test,
so a fix can open a gap. For that reason one more agent is asked a
narrow thing: to take the second tester's program, read the plan as
it now stands, and say for each open reading whether the text now
fixes one. Its return is saved as `part-1/rule-3.txt` when it comes
back, and what it finds is answered here. After that the maintainers
start, with no fourth test. A gap met during the run is settled by
the Lead in [the log](../../../LOG.md), before the result it would
decide is known where that can be done, and marked as settled after
the fact where it cannot.

## The narrow check of the second set of amendments

A third agent of the second kind was given the plan as amended, the
second test's return and its program. It set each open reading in the
program to what the text now says, ran the 125 results again and
added 14 of its own and one check of a divisor. [Its return](../part-1/rule-3.txt) is saved as
returned, with [its changed program and cases](../part-1/rule-3/). Of
the nine readings the second test left open, seven are closed, one is
narrower and one cannot arise. Of the 125 results, 109 give one
answer, 11 give a list the rule says the Lead chooses from, 3 cannot
happen and 2 are the two readings just named. It found one new gap
and no result with two answers. It marked nothing high. Every change
below was made on 14 December 2026, before any maintainer started.

| Point | Answer |
| --- | --- |
| New. A rollback that does not finish leaves observation 13 with nothing to start from, and the rule's "two cases and no other" does not cover it. | **Fixed.** A copy whose rollback does not finish by its guide fails 12 and 13. The cases are now three. |
| Narrower. Nothing says what happens when no change to the judging program makes the control fail. | **Fixed.** Then the program cannot see an order at all. Nothing is judged, the rule is not applied, and the Lead logs why. |
| A copy not judged at 1 to 6 could be dropped from the divisor of the order's score, which changes one contrived result. | **Fixed.** The divisor is the number the table gives. |
| "A pass there does not count until it can" still stands beside the sentence that says what stands in the end. | **Fixed.** No result at that observation is final until the program can see the harm or the fault is ended. |
| The pass column of observation 7 still holds "The copy's tests pass." | **Fixed.** The tests are run and recorded and are no part of that pass. |
| Which copy the faults are made from: counted at the first attempt or on the final copy? | **Fixed.** Counted at the first attempt. The faulty build is made from that copy's final commit. |
| The line on F3 and F5 in "What would show the Lead wrong" still does not match question 3. | **Fixed.** It now says what question 3 says. |
| The agreement of Part 1's readers under three in four has no rule. | **Cannot arise.** The list is filed and is not made again. |
| Note. The count with the invite branch's rows in. | The tester repeated it and got the same five. The plan now says two agents did. |
| Not rechecked. The dated note under the forecast takes one relay mistake to fail one observation. | **Now said in the note.** |

Two results changed from the second test for a reason the plan
intends. A relay failure in arm A no longer picks the mechanism of a
recommendation about versions. A test that already fails without the
fault no longer catches it.

**This is where the testing of the rule stops**, as the section above
said it would. Nobody but the Lead has read the eleven sentences
changed after this check.

## What nobody has checked

* The eleven sentences of the plan changed after the narrow check of
  its rule. The Lead wrote them and no agent has read them.
* Whether any maintainer will reach for an installer. Both readers
  of Tram found it only by reading the source of the migrate command.
