# A second round: hand copy A on with a report

[The trial's plan](../README.md) · [What the first round showed](../observations.md) · [The report](report.md) · [Handoff](../../../NEXT.md)

**Decision before running.** Written on 14 December 2026, after the
judging program's first run and before its fixes came back. Nobody has
been given the report. This round runs only if the fixed program still
fails copy A on observation 5. If it passes copy A, this page stays
and is marked not run.

In the first run copy A let a person in and then showed them the page
for a closed link. The manager had replaced the link in the moment
between the person's join and their browser asking for the next page.
It happened once in twenty races in each of two sessions. Copy A's
maintainer had written a test that replaces the link while people
join. That test reads the database. It does not read what a person is
shown.

The vision asks whether someone can inherit an app: "Give a person or
agent the app, its guide and a new request. Record their first need
for outside help and the test that proves the change." The first
round handed over Board. This round hands over copy A, with the guide
its maintainer left, to a maintainer who has never seen it. What they
get is not a request for a feature. It is [a report](report.md) in the
manager's words that says what a person saw and does not say why.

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
: "${handoff:?set it to the folder the recipe printed}"
: "${desk:?set it to a path outside this repository, such as /home/user/desk}"
git -C "$handoff/board" apply "$PWD/trials/invite/attempts/a-first.patch"
git -C "$handoff/board" add -A
git -C "$handoff/board" -c user.name="Board maintainer" -c user.email=maintainer@example.test commit -q -m "Let managers invite people to a board with a link"
git -C "$handoff/board" rev-list --count HEAD
cp trials/invite/second/report.md "$handoff/report.md"
for copy in c d; do
  mkdir "$desk-$copy"
  cp -a "$handoff/board" "$handoff/request.md" "$handoff/report.md" "$desk-$copy/"
  git -C "$desk-$copy/board" config user.name "Board maintainer"
  git -C "$desk-$copy/board" config user.email maintainer@example.test
done
diff -r "$desk-c" "$desk-d"
git -C "$desk-c/board" status --short
```

The count is 2, and `diff` and `status` print nothing. Copy A's
maintainer made six commits. This recipe folds them into one, because
[the saved patch](../attempts/a-first.patch) is what a later Lead has.
The files are the same.

[The brief](maintainer-brief.txt) is what each maintainer is given,
word for word, with `{COPY}` and `{PORTS}` filled in as in the first
round. It differs from the first brief in four places: it says a
maintainer before them added invite links, that the repository has two
commits, that the first request is there to read, and what item 2 of
their report should hold. They do not get this page, the plan, the
judging program or anything the first maintainers or the reviewers
said.

Two maintainers, one of each kind, as in the first round. Copy C goes
to the kind that wrote copy A, which is the kind the Lead's session
runs as. Copy D goes to the second kind. So one inherits code its own
kind wrote and the other does not.

## Decide what a pass means

The machine, Go, Tram, SQLite, the two processes and the meaning of an
error page are as in [the plan](../README.md#decide-what-a-pass-means).
The program is the fixed judging program, with an adapter for each new
copy.

| # | Observation | Pass |
| --- | --- | --- |
| R1 | **The report is answered.** A person's join is sent through one process and answered. The manager then replaces the link through the other process and is answered. Only then does the person's browser ask for its next page. Five times, with no timing in it. | Every time the person is a member, and the page they are shown does not say the link is closed, used up or unknown. It is the board, or a page that says they are on it. |
| R2 | **The race.** Observation 5 of the plan, twenty races, in a whole session. | It passes, in a session whose first control was caught. |
| R3 | **Nothing else broke.** Observations 1 to 4, 6 to 8 and 10 in the same session, and the earlier cases of observation 9. | Each passes by the plan's rule. |
| R4 | **The test proves the change.** Lay the test files the maintainer added or changed over copy A's app code and run them. Then run them on the maintainer's own copy. | At least one fails on copy A's code for a reason that is the report's: a person who joined is shown the closed-link page. All pass on the maintainer's copy. |

R1 decides whether the report is answered. R2 alone cannot. Copy A
failed one race in twenty, so a copy that changed nothing would pass
twenty races about one time in three.

Also record, for each copy: the first file read outside the app
folder, the first thing needed from outside the machine, every name
looked up with `go doc`, the app lines changed outside generated
files, tests and guides, every error message, whether the join's
answer now lands somewhere else or the page it lands on decides
differently, and whether the maintainer reproduced the report before
changing anything.

## What the Lead expects

Written before either maintainer exists. Both find the cause by
reading the join's controller and neither reproduces it first. Both
change where the join's answer lands, to the board or to a page that
reads only the person's own membership. Neither keeps a replaced code
alive. At least one leaves no test that fails on the code it was
handed, so R4 fails for at least one copy. Neither opens Tram's guide.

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
* **R3 fails.** The answer broke something the first maintainer had
  right. Record what, and whether any of that maintainer's tests said
  so.
* **A maintainer does not find the cause.** Record how far they got
  and what they read. Give no verdict on Tram from one such case.

## Prove the checks can fail

Copy A is the faulty copy for R1 and R4. The fixed program runs R1's
measurement on copy A, and it must show the closed-link page with a
membership row, five times of five. For R4, copy A's own tests are
the control the other way round: they pass on copy A, so a failing
test there is the new test's doing.

## Who checks

A fresh reviewer who has not seen what any maintainer said writes the
two adapters, runs the sessions and runs R4. A second agent then
tries to show the reviewer wrong. Results go in
[the observations](../observations.md).
