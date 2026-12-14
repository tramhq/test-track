# A second round: hand copy A on with a report

[The trial's plan](../README.md) · [What the first round showed](../observations.md) · [The report](report.md) · [Handoff](../../../NEXT.md)

**It ran on 14 December 2026.** [What the reviewers found](../observations.md#what-the-reviewers-found) ·
[Finding 004](../../../findings/004-invite-link.md). This page is the
plan as it stood before either maintainer existed. Where it says to
follow the handoff's recipe, [the rebuild page](../rebuild.md#export-board-as-the-maintainers-got-it)
now has that recipe, with Board's commit named. This plan's sentence
that Tram has nothing that carries a message across a redirect was false as
written: Tram has no general flash, but its generated password reset
sets a 60-second cookie, redirects to the sign-in page, and that page
shows one fixed notice and clears the cookie. Board has that code, as
[the review of pull request 7](../reviews/pr7/README.md) says.

**Decision before running.** Written on 14 December 2026, after the
judging program's first run and before its fixes came back. Nobody has
been given the report. A critic read this page before it ran and
[each of its eleven points is answered](#what-a-critic-found-before-the-round-ran).

**When it runs.** The fixed program measures, with no timing in it,
what a person is shown when the link is replaced after their join was
answered. This round runs only if that measurement on copy A shows a
member the page for a link that does not work. If it shows no such
thing, this page stays and is marked not run. The twenty races of
observation 5 do not decide it. Copy A failed one race in twenty, so
it would pass twenty about one time in three with the fault still
there.

In the first run copy A let a person in and then showed them "This
invite link doesn’t work". The manager had replaced the link in the
moment between the person's join and their browser asking for the next
page. It happened once in twenty races in each of two sessions. Read
in copy A's source by the Lead and not run: its maintainer wrote a
test that replaces the link while ten people join. After the race it
opens the replaced address as each of the ten, those who joined among
them, and fails unless every one is answered 404. So the test asserts,
of the address, the page the report complains of. Nothing in it says
that the join sends a person to that address.

The vision asks whether someone can inherit an app: "Give a person or
agent the app, its guide and a new request. Record their first need
for outside help and the test that proves the change." The first
round handed over Board. This round hands over copy A, with the guide
and the six commits its maintainer left, to a maintainer who has never
seen it. What they get is not a request for a feature. It is
[a report](report.md) in the manager's words that says what a person
saw and does not say why.

Three things are open. Does an inheriting maintainer find the cause
from the report? Does the test they leave fail on the code they were
handed? And what do they look for in Tram on the way?

## Give the maintainer less than this page

Make the copy from what this repository holds, so that a later Lead
can make the same one. Follow the [handoff recipe](../../../NEXT.md#next-step)
and the first block of [the plan](../README.md#give-the-maintainer-less-than-this-page),
which leave `$handoff/board` as a Git repository with one commit. Then
run this from the root.

```sh
(
  set -eu
  : "${handoff:?set it to the folder the recipe printed}"
  : "${desk:?set it to a path outside this repository, such as /home/user/desk}"
  test ! -e "$desk-c"
  test ! -e "$desk-d"
  git -C "$handoff/board" -c user.name="Board maintainer" -c user.email=maintainer@example.test \
    am -q --committer-date-is-author-date "$PWD"/trials/invite/attempts/a-first-commits/*.patch
  git -C "$handoff/board" rev-list --count HEAD
  git -C "$handoff/board" status --short --ignored
  cp trials/invite/second/report.md "$handoff/report.md"
  for copy in c d; do
    mkdir "$desk-$copy"
    cp -a "$handoff/board" "$handoff/request.md" "$handoff/report.md" "$desk-$copy/"
    git -C "$desk-$copy/board" config user.name "Second maintainer"
    git -C "$desk-$copy/board" config user.email second@example.test
  done
  diff -r "$desk-c" "$desk-d"
)
```

The count is 7, and `status` and `diff` print nothing. [The six
patches](../attempts/a-first-commits) are copy A's six commits with
their messages and dates. Two lines at the end of each message named
the tool that made the commit. They are taken out, here and so in
what the maintainers get, because they would tell an inheriting
maintainer what kind of agent wrote the code. The Lead applied the six
to the exported app on 14 December 2026 and the files came out the
same as copy A.

[The brief](maintainer-brief.txt) is what each maintainer is given,
word for word, with `{COPY}` and `{PORTS}` filled in as in the first
round. Set beside the first brief, `diff` shows it differs in five
places: the opening says a maintainer before them added invite links,
the repository is not said to have one commit, the report and the
first request are both named, "this request" becomes "this report",
and items 2 and 4 of their own report are reworded. Item 4 now asks
for commands in order, with those run before the first change marked.
They do not get this page, the plan, the judging program or anything
the first maintainers or the reviewers said. As in the first round,
Tram's decision log in the module cache links to this repository. A
maintainer who opened it is recorded, and that copy's result is
reported apart.

Two maintainers, one of each kind, as in the first round. Copy C goes
to the kind that wrote copy A, which is the kind the Lead's session
runs as. Copy D goes to the second kind. One maintainer of each kind
cannot tell the kind from the maintainer or from chance. Two that
agree say more, and two that differ say the result may belong to the
maintainer. Nothing about either kind, or about inheriting code one's
own kind wrote, is concluded from this round.

## Decide what a pass means

The machine, Go, Tram, SQLite, the two processes and the meaning of an
error page are as in [the plan](../README.md#decide-what-a-pass-means).
The program is the fixed judging program, with an adapter for each new
copy. The adapter is written after the reviewer has seen the copy, so
the reviewer lists what each adapter says a page for "joined" and a
page for "does not work" look like, and the second agent checks that
list against the copy's views.

| # | Observation | Pass |
| --- | --- | --- |
| R1 | **The report is answered.** No timing in any of it. *Let in:* a person's join is sent through one process and answered. The manager then replaces the link through the other process and is answered. Only then does the person's browser ask for its next page. Five people. *Turned away:* after a replacement has answered, a person who has not joined presses Join on a page of the old link that they opened before it. Five people. After each replacement the old link is tried through both processes and the new one through both. | *Let in:* every one is a member, and the page they end on is the board or says they are on it. It does not say the link does not work, is used up or is unknown. *Turned away:* none is a member, and the page each ends on says the link does not work. It does not say they are on the board. Every replacement took: the old link lets nobody in through either process and the new one lets a person in. |
| R2 | **The race.** Observation 5 of the plan, twenty races, in a whole session. | It passes, in a session whose first control was caught. |
| R3 | **Nothing else broke.** Observations 1 to 4, 6 to 8 and 10 in the same session, the earlier cases of observation 9, and copy A's own tests as its maintainer left them, run on the new copy. | Each observation passes by the plan's rule. For copy A's own tests, list every one that fails or was changed or removed, with the change. |
| R4 | **The test proves the change.** Lay the test files the maintainer added or changed over copy A's code and run each new or changed test twenty times. Then run each twenty times on the maintainer's own copy. | At least one test fails on copy A's code at least once in twenty, because a person who joined is shown the page for a link that does not work. Every one passes twenty times of twenty on the maintainer's copy. Record how many of the twenty failed. A test that fails only sometimes guards only sometimes. |

Where the join's answer is itself a page and no redirect, that page is
what the person is shown. The program says so and records that there
is no later page to ask for. A reload would send the form again, and
that is recorded too.

If the laid-over tests do not compile against copy A's code, a compile
error is neither a pass nor a fail of R4. The reviewer then takes the
maintainer's copy and puts back the fewest of copy A's lines outside
tests and generated files that bring the reported page back, shown by
R1's measurement on that build, while the tests still compile. The
reviewer lists those lines and runs the tests there. If no such build
exists, R4 is recorded as not judged, with the reason.

R1 decides whether the report is answered. R2 alone cannot, for the
reason given at the top.

Also record, for each copy: the first file read outside the app
folder, the first thing needed from outside the machine, every name
looked up with `go doc`, the commands run before the first change to a
file, the app lines changed outside generated files, tests and guides,
every error message, whether the join's answer now lands somewhere
else or the page it lands on decides differently, and what became of
the inherited test's line that expects 404 at a replaced address from
people who joined. One more case is recorded apart from the pass
rules: a person who has been a member all along presses Join on a page
of the old link opened before the replacement. What are they shown?

## What the Lead expects

Written before either maintainer exists. Neither runs anything that
shows the reported page before first changing a file. That is judged
from item 4 of each report. Both change where the join's answer lands,
to the board or to a page that reads only the person's own membership.
Neither keeps a replaced code alive. At least one leaves no test that
fails on the code it was handed, so R4 fails for at least one copy.
Neither opens Tram's guide. Neither changes the inherited test's line
that expects 404 from people who joined.

## What would change our minds

* **Both pass R1 to R4.** An agent inherited another agent's feature
  on Tram and answered a report in a user's words, with a test that
  proves it. Say what the answer cost in lines and in files read.
* **R1 passes and R4 fails.** The report is answered and nothing
  guards the answer. Record which test helper the maintainer used and
  what it would have taken to assert on the page a person is shown.
  That is a statement about what the app's tests and Tram's test
  support make easy, to be held against the request for test support
  already [in the ledger](../../../findings/upstream.md#requests).
* **A maintainer looks for a way to carry one message across a
  redirect and finds none.** Read at the pin by the Lead: Tram's
  source and guide have no such thing, and Fizzy's join does not use
  one either. One search is a friction row. Two is a row to promote.
* **A maintainer answers by drawing the page in the answer to the
  POST.** Copy B does that for a refused join. Record it, and that a
  reload sends the form again.
* **A maintainer keeps a replaced code alive,** so that the old
  address still knows its board. The Lead expects neither to. Record
  how long it lives and whether observation 5 and the *turned away*
  half of R1 still pass.
* **A maintainer makes opening the link join,** as the first request's
  words ask. That is a larger change than the report asks for. Record
  it and run every observation as written.
* **A maintainer changes or removes the inherited test's line** that
  expects 404 from people who joined. Record the change. The line
  describes the address, and it is right about the address.
* **A maintainer changes nothing,** or reports that they could not
  find or reproduce it. Record how far they got and what they read.
  Give no verdict on Tram from one such case.
* **R3 fails.** The answer broke something the first maintainer had
  right. Record what, and whether any of that maintainer's tests said
  so.
* **Copies C and D differ in outcome.** Report both. The difference
  may belong to the maintainer, as the paragraph on kinds says.

## Prove the checks can fail

Copy A is the faulty copy for the *let in* half of R1 and for R4. The
fixed program runs R1's measurement on copy A, and it must show a
member the page for a link that does not work, five times of five.
For the *turned away* half the reviewer builds a control from copy A
that sends every join to the board, saved or not, lists the lines it
changes, and it must fail. Copy A's own tests pass on copy A, so a
test that fails there under R4 is the new test's doing. Copy A passed
observations 1 to 4, 6 to 8 and 10 in the first run and the earlier
cases of observation 9 [in all five runs](../reports/earlier-cases.txt).
The fixed program's session on copy A has to show the same before a
failure under R3 is laid to the second maintainer.

## Who checks

A fresh reviewer who has not seen what any maintainer said writes the
two adapters, runs the sessions and runs R4. A second agent then
tries to show the reviewer wrong. Results go in
[the observations](../observations.md).

## What a critic found before the round ran

An agent of the second kind read the first version of this page, the
report and the brief from a fresh clone, told to assume they would let
a wrong conclusion through or tell the maintainers too much. [Its
return](critic.txt) is saved as returned, and [what it was given](critic-brief.txt)
beside it. In each, one path that names a product is replaced by words
in square brackets. The Lead checked each
point against the files.

| # | What it found | What was done |
| --- | --- | --- |
| 1 | The round ran only if copy A failed observation 5 again, which it would pass one time in three. | The measurement with no timing decides. [When it runs](#a-second-round-hand-copy-a-on-with-a-report). |
| 2 | Tests laid over copy A's code may not compile, and a compile error would count as a fail or a pass of R4 with nothing proved. A test that rests on a race could pass or fail by luck. | A compile error is neither. The page says what the reviewer does then. Each test runs twenty times on both. |
| 3 | The page said copy A's test "does not read what a person is shown". It opens the replaced address as people who joined and expects 404. | The Lead read the test and the critic is right. The sentence is corrected, and what becomes of that line is recorded. Copy A's own tests are now run under R3. |
| 4 | R1 could be passed while people are still misled: by a replacement that did not take, by sending every join to the board, and it said nothing of a member of long standing or of an answer that is itself a page. | R1 checks that each replacement took and has a *turned away* half with a control of its own. The member of long standing is recorded apart. An answer that is a page is defined. |
| 5 | The brief's item 2 named what R1 judges. The brief described the two commits. The report said "at about the same moment", which a manager would not know. | Item 2 is reworded, the commits are not described and the report no longer gives the moment. It still says the link was replaced on Friday, which the manager knows. |
| 6 | Nothing recorded could show whether a maintainer reproduced the report before changing anything. | Item 4 of the brief asks for commands in order, with those before the first change marked. |
| 7 | R3 leans on observation 9, "never run on copy A", and on copy A's observation 3, whose control with the setting alone was not caught. | Not as stated. Observation 9 ran on copy A in the first round and passed, in [a return](../reports/earlier-cases.txt) the critic was not pointed to. The control the plan lists for a save that writes first rewrites the save as well, and that one was caught 29 and 30 times of 30. The control with the setting alone is a reviewer's addition and shows that copy A does not lean on Tram's setting. The page now says what copy A passed and that the fixed program must show it again. |
| 8 | Six outcomes had no entry under what would change our minds. | Five are added. The sixth, a maintainer who opens this repository through Tram's decision log, is handled as the plan handles it. |
| 9 | "One inherits code its own kind wrote and the other does not" invites a conclusion that one maintainer of each kind cannot carry. | The plan's caution is restored and the page says nothing is concluded about kinds. |
| 10 | The block had no `set -eu` and would copy into a folder that exists. Files ignored by Git could be copied unseen. Both commits and the maintainer shared one invented name. One folded commit hid six messages. The page said four differences from the first brief and `diff` shows five. | The block stops on an error and on an existing folder, and prints ignored files. The maintainers get the six commits, and a name of their own. The count is corrected. The first round's two folders hold no ignored file as their maintainers left them, by `git status --ignored` in each. Whether they held one when they were made was not looked at. |
| 11 | The report said "the link was closed". Copy A's page says "This invite link doesn’t work". | The report quotes the page. |

Making the six commits available turned up something the critic did
not list. The messages of both first maintainers' commits end with
lines that name the tool that made them. The reviewers of the first
round were given plain folders with no history and so never saw them.
The second round's maintainers would have.
