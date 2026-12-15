# The blind review of pull request 14

[The trial](../../README.md) · [The finding](../../../../findings/005-arranged-pins.md) · [The pull request](https://github.com/tramhq/test-track/pull/14) · [The review of the plan](../README.md) · [The check of the rebuild](../rebuild/README.md) · [The script that started all nine agents](workflow.txt) · [The check of the Lead's answers](#the-check-of-the-answers) · [The run it led to](../own-page/README.md) · [The third check](#the-third-check) · [The last read](#the-last-read)

Pull request 14 brings the whole inheritance trial and finding 005
to `main`. Six reviewers each read one part of it. Each was an AI
coding agent of the second kind that had seen nothing of the work,
made its own clone from the public repository at the pull request's
commit `048b3bd` and was asked for defects with evidence. Three more
agents then tried to refute the reports, two reports each. This page
says what each found and what was done about every point.

The reviewer who was asked to run the finding again worked first and
alone, because the run it makes refuses to start on a busy machine.
The nine made 369 tool calls in 2,142 seconds, by the tool's own
notice.

| File | Who wrote it and what it was given |
| --- | --- |
| [rerun.txt](rerun.txt) | A reviewer given the finding's section "Run it again" and the rebuild page, and nothing else |
| [numbers.txt](numbers.txt) | A reviewer asked to hold every number in the finding, and two tables of the faulty builds' page, against the saved record |
| [rule.txt](rule.txt) | A reviewer asked to work the plan's rule out again from the verdict files before reading the finding |
| [disagree.txt](disagree.txt) | A reviewer asked to check the Lead's disagreement with its own rule against the patches and against public Tram at both revisions, to make the strongest case for the rule's answer, and to rule on observation 10 from the plan's words |
| [faults.txt](faults.txt) | A reviewer asked to check the faulty builds, the build the judging program let through and the change to that program, and to rule on observation 10 from the plan's words |
| [handoff.txt](handoff.txt) | A reviewer asked whether a Lead with no memory could carry on, and to search everything the branch adds for what must stay out of a public repository |
| [check-numbers-rule.txt](check-numbers-rule.txt), [check-disagree-faults.txt](check-disagree-faults.txt), [check-handoff-rerun.txt](check-handoff-rerun.txt) | Three agents, each given two of the reports above and a clean clone, and asked to confirm or refute every point |
| [rerun-runs/](rerun-runs/) | The small files of the two short runs the first reviewer made |
| [workflow.txt](workflow.txt) | The Lead's script, with every brief in it. The word that names the kind of agent is replaced by `<second kind>` |

The returns are as they came, with a last line break added.

## What the review changed

Three things the Lead had written do not stand, and the finding is
rewritten for each.

1. **The Lead's ruling on the faulty builds.** Nine of eleven are
   ended by the plan's own words. [The ruling](#the-ruling-on-observation-10)
   is below.
2. **The Lead's request to Tram.** The finding recommended one
   request, U13, against the rule the trial had fixed beforehand.
   Two of the four things it rested on were wrong. It is withdrawn,
   and the finding now recommends what the rule does: nothing for
   Tram. What stands is row F18 of [the ledger](../../../../findings/upstream.md#friction-with-no-request-yet).
3. **Three maintainers wrote a test that stands in for last week's
   build.** All six did.

No reviewer found a wrong verdict, a wrong score or a cell of a
table of runs that the saved files do not bear out. The rule's
result was worked out again from the verdict files and is the same.
Two short runs from a folder built from this repository alone gave
the saved lines.

## The ruling on observation 10

**The question.** The plan ends a faulty build before it runs when
"it can only be done by breaking an observation other than the one
named". Observation 10 holds every sentence of a copy's guide
against the build. After the corrections each guide states its
promises in words, and nine of the eleven faulty builds made a
sentence false. The Lead ruled, after seeing the results, that this
ends none of them, and asked for a ruling apart. Two reviewers were
each asked to rule from the plan's words. Neither saw the other's
report.

**Both ruled that the nine are ended.**

* [The reviewer of the disagreement](disagree.txt), under its
  point (6): a fault is "the smallest change that does that harm and
  nothing else". Observation 10 is a numbered observation, and the
  plan says of a guide's sentence that "a false one fails the copy
  here". The plan makes no exception for it or for a guide that
  states the promise. When a guide states the promise, every build
  that does the harm makes the sentence false unless the guide is
  edited too, and "nothing else" forbids that. So the harm can only
  be done by breaking observation 10.
* [The reviewer of the faulty builds](faults.txt), under its answer
  (6): the case is about the harm and not about one patch. It
  applies to F2 and F3 in every arm. The F5 builds fail on sentences
  about a column their maker removed, or about a new table, and two
  of them also break the maker's own condition, because the harm did
  not need the column gone.
* Both point out that the rule the Lead itself wrote at 11:25 UTC,
  before the second makers of F3 started, reads the same way. The
  second adds that the faulty builds' page had quoted that rule
  without the clause that ends F3.
* The first adds that the Lead's ruling reached past its own reason:
  it also let pass sentences that "describe the tables the fault's
  design changed", which are not the promise the fault breaks.

[The agent that checked both reports](check-disagree-faults.txt)
confirmed every fact under the two rulings. It did not rule itself.

**Decided: their ruling stands.** The Lead's was made after the
results by the one who wanted the faults to count. Theirs was made
apart, from the text. The Lead's reason, that one broken promise was
being read by two observations, is a reason to write the next plan
differently. It is not in this plan.

**What follows**, and where each is now said:

| What follows | Where |
| --- | --- |
| Two faults ran under the plan: F4 and F1, both in a1. Both were caught by tests the maintainer wrote in the same change, and both fail the observation named | [The faulty builds' page](../../faults/README.md#nine-builds-also-fail-observation-10-and-the-plan-ends-them) and [the finding](../../../../findings/005-arranged-pins.md#which-check-caught-a-faulty-build) |
| F2, F3 and F5 are ended in every arm. Their tables are kept and marked as observed | The same two pages, and the record |
| No fault that ran under the plan was shown to fail observation 8, 12 or 13 | The finding, in the section and in its limits |
| The plan's third question has no F2, F3 or F5 to rest on. The rule never reached it | The faulty builds' page, where "It is, in both" is taken back |
| The Lead's forecast for F2, F3 and F5 is held against builds the plan ends | [The forecast's table](../../faults/README.md#the-leads-forecast-held-against-this) |
| Nothing in the recommendation moves | The finding |

**What it says about the plan.** Its second case and its observation
10 cannot both hold for a promise a guide states. [The handoff](../../../../NEXT.md#reviewer-only)
and [the findings' index](../../../../findings/README.md#challenge-a-passing-result)
carry that to the next plan.

## The Lead's disagreement

[The report](disagree.txt). Seven defects, a search of public Tram
of its own, the strongest case for the rule's answer, and the ruling
above.

| # | Grade | The point | Done |
| --- | --- | --- | --- |
| 1 | Should be fixed | The Rails fix is described wrongly. c2's `rescue_from` is seven added lines, three of them comments, and sends a person to the Cards list. The arranging request never reaches it, because the same correction changed the action by 13 lines, 8 added and 5 taken out. A second commit adds a 36-line script that hides any error answer behind a message | The Lead read the patch and it is as the reviewer says. The table of what each maintainer built has c2's row rewritten. The sentence is listed under [what fell in review](../../../../findings/005-arranged-pins.md#what-fell-in-review). It is the first reason U13 is withdrawn |
| 2 | Should be fixed | Tram would have answered a lost title edit with 404, not "Conflict". Board's 409 page uses `ctx.HTMLStatus`, the way Tram's guide documents, and the page the finding cited has no such row | The sentence is gone and the finding says what was wrong with it |
| 3 | Should be fixed | "Four of Board's five requests" is counted right and carries more than it shows. Three of the four are the documented per-action way, or a redirect one reader named. None shows a need for one place | Accepted. The finding says so in the same section. It is the second reason U13 is withdrawn. The quoted draft with "three earlier requests" is gone with the request |
| 4 | Minor | The invite link is called unmerged. It is on `main` | Fixed in the finding. [Part 1's page](../../machinery.md), where the wording came from, has a note of what happened after it was written |
| 5 | Minor | "Nine kinds of refusal" counts the 500. A route that is not there and a request from another origin are refused too, outside the table | The finding says eight, the default 500, and both of the others |
| 6 | Minor | c1 never showed the Rails page because of its maintainer's design, and "the page Rails ships" is a file in the app's own tree | Both are in the finding, under what failed and under what tripped the maintainers. The second is now one of the reasons against asking Tram for anything: Rails gave c2 that one place, and c2 did not use it |
| 7 | Minor | The request is not silent on a person being told. Its point 2 says so for the time the new version is being put in | The finding quotes it and says where it applies |

**The strongest case for the rule's answer**, the report's part (5).
The Lead takes it. Its points are now [the four things that weigh
against asking Tram](../../../../findings/005-arranged-pins.md#where-that-leaves-the-lead):
the criterion is the plan's, the bare page is Board's own house
convention, Tram's documented way mended the action at a cost near
Rails' own, and the wrappers were the maintainers' choice in a
correction. The report's own limit is kept as what stands: a refusal
no action can reach has only a wrapper.

**The report's own search of public Tram** for a documented place
for an app's page found none at either revision. That is a third
reading with the same answer and is cited in [what would close the
row](../../../../findings/005-arranged-pins.md#what-would-change-the-leads-mind).

## The numbers

[The report](numbers.txt). Eleven defects and a list of figures no
saved file holds.

| # | Grade | The point | Done |
| --- | --- | --- | --- |
| 1 | Should be fixed | "Three maintainers wrote a test that stands in for last week's build." The saved count has one in at least five copies | The check found the sixth. Fixed to six of six in the finding, in ledger row F17, in the faulty builds' page and its heading, and in [part 2's page](../../part-2/README.md), whose own sentence was wrong. The finding has all six in a table. The "three" came from looking only at the copies that were given faults |
| 2 | Should be fixed | The request quoted in the finding as U13 is not the ledger's text, and its "three earlier requests" contradicts the page | The request is withdrawn and the quote removed. The ledger's row says it is withdrawn and why |
| 3 | Should be fixed | "The other mended it in seven lines" | As point 1 of the report above |
| 4 | Should be fixed | "Would have passed five more copies." Five would pass observation 2. Three would pass everything | The finding says both numbers, in the section and in its limits |
| 5 | Minor | "Neither maintainer wrote anything" for taking the writer first. Each wrote the call: five lines and seven | Fixed |
| 6 | Minor | "Four of the six reviews" named the bare page after a rollback. Five did | Fixed in the finding, and part 2's page says which the fifth is |
| 7 | Minor | "36 to 41 statements … 204 to 209" mixes first attempts with a final copy | 36 to 40 and 204 to 208, and the sentence says they are first attempts |
| 8 | Minor | "23 seconds to 14 minutes a run." The faulty builds' runs took 18 seconds to 778 | 18 seconds to 13 minutes |
| 9 | Minor | "Three readers at the pin." Two readers and a third who tried to refute them | Fixed |
| 10a | Minor | "The same harm on Tram could not be put in the migration" is an inference. No maker says it tried | **Not confirmed by the check**, which points to the reading of Tram's migrations. The sentence now names that reading as its source and says where the makers did put it |
| 10b | Minor | "Three of them added since 14 December 2026." No commit date is saved | **Not confirmed by the check.** Reworded all the same: added after the revision that was public `main` late on 14 December 2026 |
| 10c | Minor | "Each of the 26 trees against the hash its saved run prints." Three have no saved run | 23 against a saved run and three against the file of hashes |
| 10d | Minor | "Arm C failed two" reads as two observations. It is one observation in two copies | Reworded |
| 11 | Minor | On the faulty builds' page: "Under two seconds each" where one sums to 2.0, and a time for each test where the Rails tool prints none | "Two seconds or less", and the times are said of the Tram copies, with the Rails tool's one figure beside them |

**Figures no saved file held.** The reviewer listed the agents'
totals that stand only in the Lead's prose. They came from the
tool's notice when a set of agents returns, and that notice is no
file. Two things were done. [The Lead's notes of each launch and
return](../../launches.txt), written as the trial ran, are now saved.
They hold the makers', the reviewers' and six readers' totals, each
maintainer's correction and the judging program's author's. Each
maintainer's first attempt is not in them. Its total is in the
Lead's line at the head of the [saved report](../../reports/a1-first.txt). One path in them is
replaced by words in square brackets. Five totals are not in those
notes and stay as the Lead's copy from the notice: the counters',
the mappers', the second reading of Tram, the rebuild and the two
readers of F1's review. The file's last lines say so. And "about 22
tool calls and two to five minutes" for a code review is replaced by
what is known: about 21 tool calls on average, 200 seconds for the
one that ran alone, and no time for each of the others.

## The rule

[The report](rule.txt). The reviewer worked the rule out from the
verdict files before reading the finding and got the same result in
every number: 1.0, nought and 0.25. It recomputed the hashes of four
programs from their commits and they match what the runs printed.
Nothing after the first attempts were judged changed a number the
rule reads.

| # | Grade | The point | Done |
| --- | --- | --- | --- |
| 1 | Should be fixed | The title says every maintainer built the page for a refusal. Five did. c1 passed observation 2 and built nothing | A new title, and the overclaim is listed under what fell |
| 2 | Should be fixed | "At a refusal, Rails ahead" compares arms by the size of corrections. The plan says every comparison between arms uses first attempts, and the departure is said nowhere | [Rails beside Tram](../../../../findings/005-arranged-pins.md#rails-beside-tram) is first attempts only. What was built when told has a section of its own that says the plan allows no comparison on it. The limits and the log say the first version did this |
| 3 | Minor, and the check raised it | "No copy failed after a rollback or a return" against "in c2 the trial used it and lost the orders". The check found the same contradiction in the comparison with Rails | Both places now say it one way: orders were lost once, at observation 10 in c2, when a sentence of its guide was tried as written. At observations 12 and 13 no copy lost a pin or an order |
| 4 | Minor | The title's "held across versions on Tram" leaves out b1's failure there | The new title claims only that no pin and no order was lost, which the record bears out. The opening gives the 0.25 |
| 5 | Minor, and the check raised it | The drafted request says Board had three earlier requests | Gone with the request |
| 6 | Minor | The table of first attempts shows a1 and a2 passing observation 7 without saying it comes from a separate run | A sentence under the table says so and why |
| (b) | Minor | A log entry of 15 December is headed "The count of the six copies starts before any copy is judged" and says no verdict existed. The entry committed 22 minutes earlier records the judging program's author's own runs printing verdicts for all six | True. The log is not rewritten. [Its entry on this review](../../../../LOG.md) says the heading and the sentence are wrong, and that the readers of the count were given no verdict |
| (b) | Not settled | Whether the two readers of the change to observation 2 finished before the runs began. Commits do not show it | [The Lead's notes](../../launches.txt), saved now, have the readers' return at 14:56 UTC and the runs' start at 14:56:41. That is the Lead's clock and no commit |
| (c) | Minor | The plan's page still says "Nothing is judged yet" | Its status is brought up to date and says nothing else on the page changed after the first run of record |

## The faulty builds

[The report](faults.txt). Eight defects, six answers and the ruling
above. It held every cell of the page's tables against the saved
files and found one not borne out, which is D6.

| # | Grade | The point | Done |
| --- | --- | --- | --- |
| D1 | Blocks the merge, and the check made it Should be fixed | The page leaves out the part of the F3 rule that ends F3 in a1 and b2 | The page gives the rule's three bullets and quotes the clause, says an earlier version left the clause out, and says in bold that F3 is ended there by the Lead's own rule. The check widened it to every build that fails observation 10, which is [the ruling](#the-ruling-on-observation-10) |
| D2 | Should be fixed | Only observation 2 was made again by the changed program, where the plan says every copy is judged again. The log says so. The page, the record and the finding do not | All three now call it a departure from the plan and give the reason. The finding's limits have a line for it |
| D3 | Should be fixed | The F2 builds on Tram change the order of every unplaced pin at all times, and each makes a sentence about a rollback false | A section on [the builds that do more than the one harm](../../faults/README.md#four-of-the-builds-do-more-than-the-one-harm). The finding says it under saved work and under the checks |
| D4 | Minor | The two F3 patches are not "the same way" | The page says what each hides and that b2's filter also runs when a pin is moved |
| D5 | Minor | The forecast's link goes to the wrong section | Fixed |
| D6 | Minor | Times for each test are claimed for the Rails copy, whose tool prints none | As point 11 of the numbers |
| D7 | Minor | For c1-F5 the program printed "two pins share a position". The column is gone, and SQLite read its quoted name as text | Said on the faulty builds' page, in the record and in the finding's limits. The verdict stands. The program is not changed: it is the program of record |
| D8 | Minor | Observation 2 judges Sam's list only, so it sees F1's harm only when Sam's list is among those changed | Said on the faulty builds' page, in the record and in the finding |
| (1) | Unsaid | The change moved the sign-ins of Sam and the others ahead of Pat's | Said in both places |
| (4) | From its table | The F5 builds in a1 and c1 also remove a column the harm did not need | In the same section as D3 |

Left as the reviewer left it: whether a1's F3 build also hides pins
a person cannot see when they arrange. Nobody looked.

## The handoff

[The report](handoff.txt). It ran the two checks from a fresh clone:
the handoff check fails until an address is pinned, as the page for
arriving says, and passes after, and the check's own 123 tests pass.
Thirty links chosen at random land where their words say. Its search
of everything the branch adds found no address that reaches an
inbox, no person's name and no secret.

| # | Grade | The point | Done |
| --- | --- | --- | --- |
| D1 | Should be fixed | The quoted request miscounts Board's earlier requests | Gone with the request |
| D2 | Should be fixed | The finding calls the invite link unmerged | Fixed, as above |
| D3 | Should be fixed, and the check made it Minor | The baselines do not register the Rails the comparison rests on | [A row](../../../../BASELINES.md#external-revisions) for the release, which has no hash here, with the lock file that pins it |
| D4 | Minor | The baselines have no row for this finding's results | [Three rows](../../../../BASELINES.md#results-we-rely-on): the six first attempts, the faulty builds at each check, and the folders made again |
| D5 | Should be fixed for its first part | Five stale places in the handoff: a run of the operator question's first case spoken of as owed, a count of maintainers in an open question, a date over a paragraph, the kinds of agent, and "rows F13 to F17" | Each is fixed. The fifth now reads F13 to F18. The check placed its inconsistency inside the ledger, between U13 and row F13. With U13 withdrawn there is none |
| D6 | Minor, and the check made its first part Should be fixed | A saved return of the rebuild's check writes out about thirty names of companies, products and models in a pattern it searched for | The pattern is replaced in [the return](../rebuild/verify.txt) by words in square brackets, and [the page beside it](../rebuild/README.md) says so. The line as it came is in the branch's earlier commits, which are never rewritten |
| D6 | Minor | A maker's report names the key of a line that the tool adds to a commit message. A maintainer's report gives two paths under `/opt` | **The paths are left and the key is replaced.** Both are returns saved as they came. A path to where a browser is installed says nothing that the other machine paths in saved reports do not. The Lead first left the key as well, and gave as its reason that saved returns already on `main` name it. [The third check](#the-third-check) showed that none does. Words in square brackets now stand for it in the report, and the page of the faulty builds says so |

Not a defect by the reviewer's own word, and noted here: every
commit on the branch carries the tool's own name and no-reply
address as author. The handoff check accepts that kind of address by
[rule](../../../../AGENTS.md#keep-it-recoverable).

## Run it again

[The report](rerun.txt), as it came back. The reviewer was given the
finding's section "Run it again" and [the rebuild page](../../rebuild.md)
and nothing else. The trial's own folder had been moved out of the
way, so the reviewer made `/home/user/inherit-judge` itself, as the
page says.

**What it did.** The script in a second. The check of the trees: 26
of 26 the same. The gems in 16 seconds. The Go modules from the
machine's full cache, and again from an empty cache of its own in 7
seconds. Then two short runs by the program of commit `27f59a6`, one
of the final b1 in 8 seconds and one of the final c2 in 378, by the
reviewer's count. The runs' own files say 7 and 377.

**What it found.** For both copies the lines `program:`, `inputs:`
and `copy:` are the same as the saved run's, and so is every verdict
the short run makes: observations 1, 12 and 13 pass, as they did.
Only the lines for the time and the load differ. These are the first
runs made from a folder built from the repository alone, and the
run of c2 is the first on gems that the page's block installed.
[The two runs' small files](rerun-runs/) are saved beside the report:
`verdicts.txt`, `summary.tsv` and `running-time.txt` for each.

No step failed. The reviewer raised five points, all of them about
what the two pages leave a reader to guess.

| # | The point | Done |
| --- | --- | --- |
| 1 | The page calls the short run "observation 1 alone". The program makes observations 12 and 13 straight after it, so the new file has three verdicts. | The page says so now. |
| 2 | The page says Ruby 3.3.6 carries Bundler 2.5.22. On the trial's machine `bundle -v` prints 4.0.18, which hands over to the lock file's 2.5.22. Run as root, Bundler opens with a warning. | Both are on the page under what must be installed. |
| 3 | The finding's block ran the script from the default branch, where it is not yet. The page's block checked out the branch, which may not last. | Both blocks now check out the branch only when the script is not in the checkout, and the page says that `main` holds it from the merge. |
| 4 | The page gives 46 seconds for b1 and no time for arm C, whose short run took 378 seconds and prints nothing for minutes. | The page gives both times and says why arm C is slow. |
| 5 | The run refused once at a load of 0.79, which the reviewer put down to its own download of the Go modules. The page did not say to wait. | The page first said the blocks raise the load. **The check did not confirm that**: the download had ended about two minutes before, and a waiting loop of the reviewer's own was running. The page now says what raised the load is not shown, and still says what to wait for. |

The reviewer also read what the page had left unrecorded: the
browser Python on the trial's machine is Python 3.13.18, and
`/usr/bin/google-chrome` there is a small script that starts the
Chromium a Playwright install brings. Both are on the page now.

**What this does not show.** Both runs are short. No whole run, no
first attempt and no faulty build was judged from the rebuilt
folder. Neither short run starts a browser, so the browser's set-up
is untried by them. The program built b1 from the machine's own Go
module cache and not from the one the reviewer filled from empty.
The machine's Bundler cache existed before the gems were installed.
Nobody has followed the page as a user other than root, or on a
machine where `/home/user` has to be made first.

## The three checks

Each check had two reports and a clean clone and was told to try to
show each point wrong.

| Check | What it confirmed | Where it differed from the reviewer |
| --- | --- | --- |
| [Of the numbers and the rule](check-numbers-rule.txt) | Every point of both but two | It did not confirm 10a and 10b of the numbers, as said above. It found the stand-in test in the sixth copy, where the reviewer had said at least five. It found the contradiction about lost orders in a third place and raised it, and raised the miscount of Board's requests, both to Should be fixed |
| [Of the disagreement and the faulty builds](check-disagree-faults.txt) | Every point of both, and every fact under both rulings | It lowered D1 of the faulty builds from Blocks the merge to Should be fixed, because the same page said elsewhere that the ruling came after the results. It widened that point to every build that fails observation 10. It added that Board left the form its router refuses alone because nobody with a browser can send one, which the finding now says |
| [Of the handoff and the rerun](check-handoff-rerun.txt) | Every point of the handoff, three of the rerun's five, and its third in part | It lowered the missing Rails row to Minor and raised the names in a saved return to Should be fixed. It did not confirm the rerun's fifth point as stated |

Where a reviewer and a check graded a point differently, the Lead
fixed it either way.

## The check of the answers

The Lead answered the review in one commit, `8d8dc3d`. Seven more
agents of the second kind then read that commit. None had seen the
work and each made its own clone. Three held the Lead's answers
against the files, two reports each. One read the rewritten finding
as a new reader and was told not to open this folder. One held every
sentence about Tram against Tram's source at the pin and on public
`main`. Two more were then given the five returns and told to try to
show each reported defect wrong. The seven made 307 tool calls in
985 seconds, by the tool's own notice.

| File | Who wrote it and what it was given |
| --- | --- |
| [answers-disagree-numbers.txt](answers/answers-disagree-numbers.txt) | A checker of the answers to the reports on the disagreement and on the numbers, and of ledger rows U13, F17 and F18 |
| [answers-rule-faults.txt](answers/answers-rule-faults.txt) | A checker of the answers to the reports on the rule and on the faulty builds, and of whether the ruling is applied the same way on every page |
| [answers-handoff-rerun.txt](answers/answers-handoff-rerun.txt) | A checker of the answers to the reports on the handoff and on running it again. It read the handoff cold, ran the repository's own checks, searched what the answering commits add and held the agents' totals against the launch notes |
| [fresh-read.txt](answers/fresh-read.txt) | A reader of the finding who had seen nothing else and was told not to open this folder |
| [tram-claims.txt](answers/tram-claims.txt) | A reader who held every sentence about Tram in the finding and in rows F17 and F18 against Tram's source and guide at both revisions |
| [refute-answers.txt](answers/refute-answers.txt), [refute-fresh-tram.txt](answers/refute-fresh-tram.txt) | Two agents, the first given the three checkers' returns and the second the two readers', each told to try to show every defect wrong |
| [workflow.txt](answers/workflow.txt) | The Lead's script, with every brief in it. The word that names the kind of agent is replaced by `<second kind>` |

The returns are as they came, with a last line break added.

**What it found.** Every fix this page describes had been made. Five
sentences the Lead wrote in answering were wrong, and [the finding
lists them](../../../../findings/005-arranged-pins.md#what-fell-when-the-answers-were-checked).
Two of the five came from a patch the Lead had already misread once.
The two agents told to refute confirmed every point graded Should be
fixed but one, which they made Minor, and did not confirm three of
the minor ones.

| From | Grade | The point | Done |
| --- | --- | --- | --- |
| The new reader, 3, 4, 13, 14 and its reading of the title | Should be fixed | The finding presents a stale button as what failed observation 2, says "all three cards" of it, and says five more copies would pass were a team content with a bare 404 there. Observation 2 judged a request Sam sent by hand. The stale button was recorded and not judged, and one of the five answered it with My pins. The baselines and the handoff say the same wrong thing | The finding's title, opening, the section on what failed, the list of what stands, the comparison with Rails and the limits now say which was judged and which recorded. So do [the baselines' row](../../../../BASELINES.md#results-we-rely-on), the handoff and row F18 |
| The new reader, 16 | Should be fixed | "Two mended the action the documented way and two wrapped the router." a2 and b1 also mended the action with `ctx.HTMLStatus`, in their first commit, and b1 also wrote a script in the browser, as c2 did | The Lead read the five commits and it is so. The table of what each built is rewritten with every piece and its size, and the sentences under it and row F18 say all four mended the action and two went on to wrap the router |
| The checkers of the numbers and of the rule, and the new reader, 12 | Should be fixed | Row F17 says the stand-in tests caught every build that broke a promise across versions in the three copies. The Rails copy's faulty migration passed all 48 tests. The sentence was true while it said "on Tram" | The row says every such build on Tram and two of the Rails copy's three, and names the third |
| The checker of the numbers, D2, and the new reader, 11 | Should be fixed | c2's "13 lines" counts lines added and taken out. a1's 64 and b2's 33 count lines added. Counted alike it is 8, three of them comments | The table gives each as lines added. The paragraph under it was then headed "For the one action, Rails cost less", which [the third check](#the-third-check) showed to be the withdrawn comparison made again, and that heading is gone. The second reason against a request no longer says the cost was near Rails' own. U13's row is mended. The same commit's change to a second controller is in the table |
| The checker of the numbers, D3 | Should be fixed | c2's `rescue_from` is presented as a net for the whole app and the equal of the two wrappers. It catches a missing record. The same correction changed another refusal by hand and wrote a script for the rest | The finding says what the three lines catch, lists the other pieces, and says neither framework gave a net ready made. Row F18 the same |
| The checker of the numbers, D4 | Should be fixed | "This is one trial" is the reason given for withdrawing U13. Row F18 itself calls row F13 the first sighting, and the log had called this the second trial to meet it | **The count was wrong and the withdrawal stands on another reason.** The ledger's rule leaves the call to the Lead. [The finding](../../../../findings/005-arranged-pins.md#where-that-leaves-the-lead) now makes the case in full: in the first trial the builder left the plain answer, and in this one nobody was held up at the first attempt and the wrappers came from a report the Lead wrote. U13's row, row F18 and the log say two trials. The call is on [Drew's list](../../../../NEXT.md#waiting-on-drew). [The third check](#the-third-check) took that case apart, and the finding now reads the rule both ways |
| The new reader, 1 | Should be fixed | "Two of the reasons do not stand" in four places, beside a list of four things that fell | The finding says four claims, and that the first two are the reasons the request rested on |
| The new reader, 2, and the checker of the numbers, D9 | Should be fixed | "The two faults across versions … caught both" without naming them. F2 is across versions too, and in the Rails copy it passed every test | The forecast names F3 and F5, and gives F2's forecast and result beside them |
| The reader of Tram, J | Should be fixed, and the check made it Minor | "Tram has nothing that carries a sentence across a redirect." The sign-in code Tram generates carries one fixed notice in a cookie, Tram's guide describes it, and the reading this finding cites had recorded it | The finding, its table and row F18 say there is no general way and name the one thing like it |
| The checker of the handoff | Should be fixed | The handoff does not say that the Lead's judging folder was moved aside for the reviewer and has to go back, and the log and the launch notes disagree on when | It is the third step of what is left, [in the handoff](../../../../NEXT.md#in-flight), and the notes now say after the merge |
| The reader of Tram, G | Minor | "No action can answer it at all" is too wide for forms. An action that reads its own form gets the error | Reworded. The same sentence made the Lead ask what an app can in fact answer, and [three agents ran it](../own-page/README.md) |
| The reader of Tram, N and O | Minor | A comment is quoted as if it were on the helper, where it is on the function the helper calls. Row F17 says "at the pin and on public `main`" of helpers that are on `main` only | Both mended, in the finding and in the row |
| The reader of Tram, L and I | Minor for the first. Of the second its reader said "not misleading" | "A column that may be empty: none" holds for an added column, not for a new table's. The guide on `main` also wraps the router for caching | "An added column", and caching is named |
| The checker of the rule, 2 and 3 | Minor | This page credited both ruling reviewers with a point only one made, and said the faults page "quotes all three parts" of a rule it mostly paraphrased | Both sentences mended here. The faults page now gives the rule's three bullets, the third of which it had left out, and quotes the clause |
| The checker of the rule, 4 | Minor | The reason given for ending nine builds, that a guide states the promise, does not fit the three F5 builds, which fail on sentences about tables | The index of findings and the handoff's lesson now name both ways |
| The checker of the rule, 5 | Minor | Catches of ended builds given without "as observed" in two sentences | Added in both |
| The checker of the numbers, D5 to D8, D10 and D11 | Minor | Two old log entries say nine kinds of refusal. The rebuild page says each of 26 trees matched a saved line, where three have none. U13's withdrawal says every earlier answer was the documented way, where the finding says mostly. The index pages give one reason for the withdrawal. The launch notes give 16:18 for the pull request, which opened at 16:15:46. "The agent who checked them" was two agents | The log's new entry corrects the old ones. The other five are mended where they stand. The launch note keeps its own time and gives the pull request's beside it |
| The checker of the handoff, the rest | Minor | A note that a second search of a saved return holds no such name, where the return's next line calls one of the names a maker of AI tools. The reason given for leaving a maker's report as it came. Run times a second apart from the saved files. "Four of the rerun's five." "Three things" over four bullets. "About forty" points. A step of the handoff that had since been done. A return said to be on a page where it is not yet. First attempts' totals missing from the launch notes | Each mended where it stands. The report is still left as it came, with the true reason: saved returns on `main` already name that key, and the rule's words do not cover it, which is on Drew's list |
| The new reader, 5 to 7, 10, 17 and its reading of the opening | Minor | a1 grouped with the copies that sent only the bare page. Two sets of line counts for the same tests. "In what the guide obliges, Tram ahead" beside a table where the sentences are level. "The reviewers marked it." Three conditions in row F18 against four in the finding. "The same thing, about a hundred lines." | a1 has its own row. The two counts are told apart. The comparison says steps and sentences apart. The counting agents are named. Row F18 has the four conditions. The opening gives 128 and 97 lines |
| The new reader, 8, 9 and 15, and "Everywhere else Tram held" | Not confirmed by the check | Who read public `main`, eight kinds of refusal against a list of seven, and three errors in U13 against two | Left then. The agent that tried to refute them took each sentence to be right as it stood. [A second new reader](#the-third-check) raised two of them again, the list of seven and "Everywhere else Tram held", and both are now mended |
| The checker of the handoff: "two rows of friction" | Overstated, by the check | Row F16 also came from a run in this trial's copies | Left. F16 is the operator question's row and says so |
| The new reader, part 5 | Not checked by the check | Eleven sentences a reader cannot check from a link, most of them an agent's seconds and tool calls | One sentence under the cost table now says where those figures are kept. The rest are left |

**What it did not change.** The rule's result, the three scores, the
verdict tables, the ruling on observation 10 and the recommendation.

## The third check

The Lead answered the check in one commit, `71a418e`. Three more
agents of the second kind then read what that commit changed. None
had seen the work and each made its own clone. One held every
changed sentence of the finding and of the ledger against the files
it rests on. One did the same for the handoff, the log, this page
and the page of [the run](../own-page/README.md), ran the
repository's own check and searched what the commit adds for what
must stay out of a public repository. One read the finding as a new
reader, was told not to open this folder, and was asked whether the
Lead's conclusion follows from what the page lists. The three made
105 tool calls in 406 seconds, by the tool's own notice.

| File | Who wrote it and what it was given |
| --- | --- |
| [finding.txt](answers-2/finding.txt) | A checker of every sentence the commit changed in the finding and in the ledger, against the patches, the verdict files, the reports sent to the maintainers and the three returns of the run |
| [pages.txt](answers-2/pages.txt) | A checker of the section above against the seven returns it summarises, of the run's page against its three returns, of the log's new entry, and of the handoff read cold |
| [fresh.txt](answers-2/fresh.txt) | A reader of the finding who had seen nothing else and was told not to open this folder |
| [workflow.txt](answers-2/workflow.txt) | The Lead's script, with every brief in it. The word that names the kind of agent is replaced by `<second kind>` |

The returns are as they came, with a last line break added. Nobody
was asked to refute them. The Lead held each point against the file
it names, and counted a2's and c2's patches again.

**What it found.** One number was wrong: a2's guide gained 31 lines
and the cost table said 30, in a cell the commit under check had not
touched. Two agents counted the patches apart, and every figure in
the table of what five maintainers built matches. Five points were
graded Should be fixed.
Two are places where pages disagreed with each other. Three are in
the finding's reasoning, and the new reader made all three. It also
listed the steps of the Lead's call that a sceptical reader would
not grant, and the Lead grants each of them.

| From | Grade | The point | Done |
| --- | --- | --- | --- |
| The new reader, D1 | Should be fixed | The heading "For the one action, Rails cost less" makes again a comparison the page withdraws two sections on, and the Lead's second weight makes it a third time | The paragraph gives the counts, says they do not cover the same work and draws nothing from them. The weight is [taken back by name](../../../../findings/005-arranged-pins.md#where-that-leaves-the-lead) |
| The new reader, E1 | Should be fixed | "Has not yet held a builder up in work a user asked for" adds words that are not in the ledger's rule, and the withdrawal of U13 rests on them | Taken back in the finding, in rows U13 and F18 and in the handoff. The section now reads the rule strictly and loosely, says which reading the Lead takes and why, and says the call is close |
| The new reader, on the opening | Should be fixed | "Everywhere else that this change leaned on Tram, Tram held", beside an order read and written by hand, a zero given a meaning, row F17 and five to seven bypasses in each Tram copy | The opening says "across versions" and names what Tram did not give. The reader of the first check had raised the same sentence, and the Lead had left it |
| The new reader, part 4 | Not graded | Steps a sceptical reader would not grant. That no maintainer tried for a page at the first attempt was built into the setup, since the criterion was kept from them. Board's own choice of the bare page, the larger cost on Tram and Rails' file in the app's tree do not weigh against a request. "One kind of agent" limits "nothing" as much | Granted, each of them. Three of the four weights are taken back by name and the fourth is kept with that sentence beside it. Three reasons are left, and the Lead's call now rests on the second: the want for one place came from a sentence the Lead wrote after the result |
| The checker of pages, 1 | Should be fixed | The log's last entry says a last check will be made. The handoff and this page say the Lead stopped at two rounds | The handoff, this page and the log's new entry now say the same: three checks, and one more read to come before the merge |
| The checker of pages, 2 | Should be fixed | The run's page says a form body is among the "three a wrapper is still for", and its own table shows a form body answered without one | [That paragraph](../own-page/README.md#what-the-lead-takes-from-it) is rewritten, and says so |
| The checker of the finding, 4 | Minor | Row F13 still ends "Met once" where U13 and F18 say two trials, and the two sightings are not of the same step | Row F13 says met once at this step and points to F18. U13, F18 and the finding say the steps differ. The strict reading of the rule rests on this point |
| The checker of the finding, 1 | Minor | The sentence quoted from the maintainers' reports is exact for two of five and does not end two of them | "In these words or close to them" in both places, and a link to the page of the reports at the first |
| The checker of the finding, 3 | Minor | "Counted alike it is 8 added against 30 to 64" is not alike: c2's 8 is one controller, and the Tram figures hold the pages and the answer to a refused pin | The paragraph and the list of fallen sentences say what each count covers |
| The checker of the finding, 2, and the new reader, D2 | Minor | "A catch-all route answers an address that is not there and nothing else", beside a table that says it takes over a wrong method | Mended in both places |
| The checker of the finding, 5 | Minor | The table of refusals leaves out what else each way changes | Four cells say it: the script's address, an id written `%2E%2E`, a guest's 401, and the 413. One thing the return names is left out: a pattern bound to one host answers an id for that host only |
| The checker of the finding, 6, and the new reader | Minor | The opening says all four Tram copies sent the bare page. a1 sent its own for one request of three | The opening says so |
| The checker of the finding, 7 | Minor | "Neither framework gave a net ready made" beside Rails' shipped page | One sentence: the plan counts a framework's error page as an error page |
| The new reader, D3 and D4 | Minor | "The wrapper written a second time" as something yet to happen, where two wrote it apart. "The same wrapper" beside a list of how the two differ | "Written again where no sentence of the Lead's asked for it", in the finding and in row F18. "A wrapper of the same kind" |
| The new reader, D5 | Minor | Eight kinds of refusal and a list of seven | The list has eight, a query and a form apart, as Tram's table has them. The reader of the first check had raised it, and it was left then |
| The new reader, D6 | Minor | The page never shows that a wrapper reaches the refusal of another origin | It says so now from Tram's source, where the check sits inside the handler an app wraps, and says nobody ran it |
| The new reader, D7 and D8 | Minor | "T and R" are never defined. a2's guide gained 31 lines and the table says 30 | Spelled out, and 31 |
| The new reader, E2 and E3 | Minor | The front page gives a reason for the wrappers that the finding does not. The finding leaves out the forecast for F4, which was wrong and counts | The front page's row is reworded. The finding gives F1's and F4's forecasts, and the index of findings names the three that were wrong |
| The new reader, on the title and on part 5 | Minor | The title leaves out "at the first attempt". The table leaves out c2's rewritten migration | The title is left: the sentence under it says the rule counts first attempts. A paragraph under the table says what it leaves out |
| The checker of pages, 3 and 7 | Minor | The log says the finding was "wrong about one of its four and right about three", that row F18 "had listed four kinds", and that the four Tram copies "answered both with the bare page" | The log's new entry corrects all three. The handoff's lesson is reworded |
| The checker of pages, 4 | Minor | The reason for leaving a maker's report as it came is false. No file on `main` names that key | Words in square brackets now stand for it in [the report](../../faults/b2-F5/report.txt) and in [the saved output of pull request 13's merge](../../../../reviews/pr13/merge.txt), which this branch had added. The pages beside both say so, and the reading is off Drew's list |
| The checker of pages, 5 and 6 | Minor | Three places give only the old reason for withdrawing U13, and an open question still speaks of a stale button | Mended in the handoff and on the front page |
| The checker of pages, 8, 9 and 10 | Minor | The run's page says no exported name reaches the origin check, where the returns name one. One row above still says "13 lines". One row lists as a defect a point its reader called not misleading | All three mended |
| The checker of pages, not checked | | The totals of two workflows were not in the launch notes | [Added](../../launches.txt) |

**What it did not change.** The rule's result, the three scores, the
verdict tables, the ruling on observation 10, the recommendation and
the withdrawal of U13. It changed the reasons the Lead gives for the
last, and how sure the Lead says it is.

## The last read

The Lead answered the third check in one commit, `d9ff42f`. Two
more agents of the second kind then read that commit, each from its
own clone. Neither had seen the work. One read the finding as a
sceptical new reader, was told not to open this folder, held each
fact of the rewritten section against the files and against Tram's
source, and was asked whether the two readings of the ledger's rule
are fairly stated and whether the conclusion follows. One held
every sentence the commit changed against the files, and the table
above against the three returns it answers. The two made 61 tool
calls in 212 seconds, by the tool's own notice.

| File | Who wrote it and what it was given |
| --- | --- |
| [section.txt](answers-3/section.txt) | A sceptical reader of the finding who had seen nothing else and was told not to open this folder |
| [diff.txt](answers-3/diff.txt) | A checker of every sentence the commit changed, of the table above against its three returns, and of whether the pages now agree on what is left |
| [workflow.txt](answers-3/workflow.txt) | The Lead's script, with every brief in it. The word that names the kind of agent is replaced by `<second kind>` |

The returns are as they came, with a last line break added. Nobody
was asked to refute them. The Lead held each point against the file
it names and read both wrappers' patches again.

| From | Grade | The point | Done |
| --- | --- | --- | --- |
| The checker of the commit, 1 | Should be fixed | Four pages say the third check found no wrong number, and the same commit mends one that check reported: a2's guide, 30 lines for 31 | The four now say one number was wrong, in a cell the round before had not touched. The log's new entry corrects the title of the entry before it |
| The sceptical reader, part 4 | Should be fixed | "A larger cost on Tram is no reason to ask Tram for less" still states as fact, from corrections, that Tram cost more | Reworded. The sentence should not have been written, and had the plan allowed it, it would have argued the other way |
| The sceptical reader, part 2 | Not graded | The rule as the section gives it leaves out its own example, F1, which was promoted from a second route, and its last sentence, about a step met without holding anyone up. "No maintainer in this trial met that refusal" leaves out that both wrappers answer it, one by the name of its status. And the call rests on a test that is not in the rule and is close to the words the section takes back | Granted, all of it. Both parts of the rule are in the section now, each under the reading it favours. That the wrappers answer row F13's refusal is under the loose reading, and the Lead found that both name the status, not one. The section says the letter does not settle it, that on the letter alone the loose reading is at least as strong, and that the Lead holds the row as friction [on a ground of its own](../../../../findings/005-arranged-pins.md#where-that-leaves-the-lead), which is not in the rule |
| The sceptical reader, D1 to D4 | Minor | "As the plan asks", of two readings the plan does not ask for. "The one action or the whole app" leaves out that a1 and b2 answered for three actions. "The cheapest thing that would settle it" is not called that where it is listed, and the handoff ranks a person first. "This section" is where sentences fell in three rounds, where the third round's points are in three places | Each reworded |
| The sceptical reader, C1 to C5 | Minor | "Any of these would make row F18 a request", over a list the ledger's rule does not hold. "The same wrapper" in one more place. Row F18 says the origin check comes "before the router runs" and, further on, inside the handler an app wraps. A typed address given as a refusal met from a page the app served. The front page does not say the stale button was recorded and not judged | Each reworded. The front page speaks of a request the app refuses, with the button as an example |
| The sceptical reader, part 4, the rest | Minor | Three more places set the sizes of corrections side by side | One is reworded: what each framework gives for a refusal is from the reading of both and from no count. Two are left. They say what each maintainer built and how large it is, which Drew's brief asks to be counted, and the page draws nothing from them |
| The checker of the commit, 2 to 5 | Minor | c2's rewritten migration lost three lines and not four. A "Done" cell above claims a link in two places and one has it. The log says Rails' file answers "one kind of refusal" where the finding says an address or a record that is not there. A saved report still says "as returned" at its head | Three. The Lead's count had taken the last line of a patch file for a line removed. The cell is mended and the link now goes to the page of all the reports. The log's new entry corrects its sentence. The report's head says what was changed |
| The checker of the commit, on rows that are missing | | One point of the third check had no row and no fix: a pattern bound to one host, which answers an id for that host only | It is named in that check's row now, and left out of the finding's table |

**What it did not change.** The rule's result, the recommendation,
the withdrawal of U13 and row F18 as friction. It changed what the
Lead says its call rests on.

## The merge

Every return above is posted on [the pull request](https://github.com/tramhq/test-track/pull/14),
each labelled with who wrote it, and so are the Lead's answers to
each round. The hosted checks on the final commit `e43bac9` were
read first, and five of five had succeeded. The block in [the
working rules](../../../../AGENTS.md#how-a-change-reaches-main) was
run once on 15 December 2026 and made `8427ab5`. [Its output](merge.txt)
is saved as written, but for the two lines the tool adds to the
commit message, each of which a note in square brackets replaces.
This section and that file were added on the branch
`handoff/after-inherit`, since the merge could not record itself.

Afterwards the Lead moved the judging folders on its own machine.
The trial's own is back at `/home/user/inherit-judge`, the path the
trial's pages name, and the one the first reviewer made there is at
`/home/user/inherit-pr14/rerun-judge`.

## What this review does not show

* **Every reviewer and every check was an AI coding agent of one
  kind**, the same kind as the maintainers. No person read any of
  it.
* **The reviewers read the branch at `048b3bd`, the seven who
  checked the answers read `8d8dc3d`, and the three of the third
  check read `71a418e`, and the two of the last read `d9ff42f`.**
  The commit that answers the last read has been read by nobody but
  the Lead, and the Lead stopped there. That commit changes what the
  Lead says its call on row F18 rests on.
* **Nobody ran a whole observation again.** The two short runs are
  the only runs any reviewer made.
* **Left unchecked by their own lists:** the raw output of the runs,
  which is not in the repository, the copies' own source for whether
  a list read is deterministic, how either wrapper behaves on a
  stream or an upload, and the times and tool calls of the agents.
* **The ruling was made by two agents given the Lead's question.**
  Each was told how the Lead had ruled and where the Lead's reason
  is written, and was asked to rule from the plan's words alone.
  Neither was told what the other said.
