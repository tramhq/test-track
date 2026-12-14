# A join that reads first no longer fails on two processes, and the fault we found was the app's own

**Leave Tram's transaction as it is. Do not let the page a person
lands on after joining depend on the link still working. Ask Tram for
one small thing about a route's name.** Two maintainers each added an
invite link with a limit to Board from the same request. One wrote
the join the way that used to fail at once on Tram: it reads, decides
and then writes inside a transaction. On the Tram that takes the
write lock as a transaction begins, that copy showed nobody an error
page in 240 arranged pairs of joins and kept its limit in the 120
that had one place left. With that one setting taken out of Tram it
showed an error page in nearly every pair and still kept its limit.
The other copy held its limit too and had a fault that no count
shows. It could tell a person it had just let in that the link does
not work. Two more maintainers were then given that copy and a
manager's complaint. Both changed it so that a person who has just
been let in is told so. That was measured on a link replaced after
their change, and copy C's pass rests on the Lead's reading of one
sentence. Each left tests that fail for the reported reason when its
change is taken out. Everything ran on one machine on one day, with
SQLite and two processes, and no person has repeated a run.

## What was asked

[The request](../trials/invite/request.md) is a manager's. She wants a
link to send to three new people. It stops working once the number
she chose have joined, and she can replace it if it gets out. Each
maintainer got a copy of Board at one commit, the request and [a
brief](../trials/invite/maintainer-brief.txt) that says Board runs as
two processes on one SQLite file. Copy A went to an AI coding agent
of one kind and copy B to one of a second kind. Neither knew of the
other. [The plan](../trials/invite/README.md), with ten observations
and a faulty copy for observations 2 to 8, was on `main` before
either started.

## Tram's change held where an application leans on it

Copy B reads the link and the membership and then writes, inside
`ctx.Transaction`. In four sessions at the plan's counts two people
joined at the same moment through the two processes, 120 times with
one place left and 120 times with room for both. Every pair crossed.
Copy B kept its limit in the 120 pairs that had one place left, the
count was right in all 240 and nobody saw an error page. Built
against the same Tram with one setting taken out, the one that takes
the write lock as a transaction begins, and with no line of its own
changed, copy B showed a person "Internal Server Error" in 29 or 30
pairs of 30 with room for both, three sessions out of three. That
person was not let in.

A control beyond the plan was run after the review, by a reviewer and
not by the Lead, to see the same with one place left: sessions
[94](../trials/invite/out/session-094-b-control-obs2-setting-only.txt),
95 and 96, each of 30 crossed pairs. [The reviewer's return](../trials/invite/reviews/pr7/control.txt)
is saved. The limit held in all 90 pairs and exactly one of the two
joined every time. The one who did not join was shown "Internal
Server Error" in 30, 29 and 28 pairs of 30, which is 87 of 90, and
was told the link is used up in the other 3.

So the limit is not what Tram's change protects in copy B. Read in
copy B's source: its write checks the places again as it writes. The
limit held with the setting and without it. What the change protects
is the join itself. Without it, of two people who joined at the same
moment one was shown an error page in 176 of 180 pairs, and where
there was room for both that one was not let in.

That is [request U4](upstream.md#requests), which Tram had answered
earlier the same day, seen from a feature a maintainer wrote without
being told how. Copy B's comment on its join says to run it "in a
transaction that reserves the writer". The sentence Tram added to
`go doc` with the change says a transaction "reserves the writer
before calling work". By their own lists neither maintainer opened
Tram's guide.

Copy A's first statement is the write. It never waits on a read, and
without the setting it broke no rule. So nothing said here of Tram's
transaction rests on copy A, or on copies C and D, which keep its
save.

The join that began second paused before its first statement ran, in
all four copies: 3.2 to 3.8 ms in 147 of 240 crossed pairs, 1.1 to
1.3 ms in 61 and under 0.04 ms in 32. A reviewer computed this from
the statement logs. They are [saved](../trials/invite/out/second/waits-logs),
and the Lead counted the same from them. What the join waited for was
not looked at. [The numbers](../trials/invite/observations.md#what-trams-change-did-here).

## The fault that no count shows

In copy A a join is answered with a redirect to the link's own page,
and that page looks the code up again. If the manager's replacement
lands before the browser follows the redirect, the person who has
just been let in reads "This invite link doesn’t work". It happened
in 1, 3 and 3 races of 20 in three numbered sessions, and in 1 and 3
of 20 in two sessions that checkers ran for themselves. A reviewer
then measured it with no timing: the join is answered, the
link is replaced through the other process, and only then is the next
page asked for. It happened 5 times of 5.

Copy A passed every other observation. For observation 9 the quiet
trial's program was run for its quiet minute alone, on all four
copies. Copy A's maintainer had written a test that opens the
replaced address as people who joined and expects 404. The test is
right about the address. Nothing in it says that the join sends a
person there.

Read at the pin and not run: Tram has no general way to carry one
message across a redirect. Its generated password reset does it for
one fixed notice, with a 60-second cookie that the sign-in page reads
and clears, and Board has that code. Read in the copies' source and
not run: copies A and B each set a cookie of their own on the sign-in
path when a signed-out visitor opens a link, and the sign-in page
shows a notice while it is there. No maintainer used one for the
answer to a join or reports looking for a way to carry a message, and
by the Lead's reading Fizzy's join does not use one. Copy B sends a
new member to the board. We ask Tram for nothing here.

## An agent inherited the feature and a user's report

[The second round](../trials/invite/second/README.md) gave copy A,
its guide, its six commits and [a report in the manager's words](../trials/invite/second/report.md)
to two maintainers who had never seen it, one of each kind. The
report says what a person saw and does not say why.

Both made the same change, and not the one the Lead expected. They
left the redirect alone and added a table that keeps each replaced
code with its board, so the link's page can still tell a person on
the board that they are on it. A replaced code lets nobody in.

| | Copy C | Copy D |
| --- | --- | --- |
| A person let in is told so, measured with no timing on a link replaced after the change | Pass, by [the Lead's reading of one sentence](#limits). 5 of 5 let in were told they are on the board, and 5 of 5 turned away were told the link does not work | Pass. The same counts |
| The twenty races and every other observation | Pass | Pass |
| Copy A's 41 tests, as its maintainer left them | 38 pass. The 3 that fail are the ones the maintainer changed: two expect 404 at a replaced address from people who joined, and one counts statements | The same |
| New or changed tests that fail without the change, for the reported reason | 4, on copy C with its change taken out: three fail 20 times of 20 and one 12 or 15. They do not all compile on the code handed over. The one file that does has two of the four, which failed there 20 and 12 times of 20 | 3, on the code handed over with its generated files made again: two fail 20 times of 20 and one 16. A fourth fails 20 of 20 on the case recorded apart |
| App lines | 70 added and 11 removed, in six files | 44 added and 9 removed, in two files |
| Saw the reported page before changing a file, by its own report | Yes, on two processes | No. Its first change was two failing tests |
| Taken from outside the machine, by its own report | Nothing | Nothing |

One case was recorded apart from every verdict. A person who has been
on the board all along presses Join on a page of a link that has
since been replaced. Copies A and B told them the link does not work
and copies C and D told them they are on the board, each 5 times of
5. By both maintainers' reports and not measured: the address in the
manager's own report was replaced before the new table existed and
has no row in it, so copies C and D still tell a person on the board
that it does not work.

By their own lists, what each took from Tram was one migration for
the new table and `go doc` for a handful of names, eleven for copy C
and four for copy D. Copy C's maintainer also searched Tram's `auth`
source once and read the help of its commands. Neither lists Tram's
guide or its decision log. Copy D's two new tests run in one app,
through Board's test package and the test support of Tram's that it
wraps: signed-in people, pages and their status. Copy C's third runs
on the two-server harness Board has owned since [the quiet trial](003-quiet-list.md). Both
first maintainers raced their save through two servers on that
harness, and both second ones changed or added a test on it. Tram
offers none, and [the ledger](upstream.md#read-in-trams-source-and-waiting-for-a-run)
now says so.

## What the feature cost

Lines added, from each saved patch. A generated file counts as
generated wherever it lies. `db/schema.json` is counted with them,
48, 34, 19 and 19 of the lines in the last row: Tram's guide calls it
the generated schema, though the file carries no such mark. Fizzy's
are counted from its own files for the same feature, read at
`64df0b6fdd34` outside this repository and not run, and its feature
does more.

| | Copy A | Copy B | Copy C on top of A | Copy D on top of A | Fizzy |
| --- | --- | --- | --- | --- | --- |
| App code | 468 | 353 | 70 | 44 | About 320 |
| Tests | 651 | 307 | 181 | 103 | 261 |
| Generated files that are committed | 543 | 395 | 123 | 96 | None |

In all four the generated lines outnumber the app lines the
maintainer wrote. Board has none of this yet. [The handoff](../NEXT.md)
says which copy it takes.

## What we would tell Tram

* **Nothing about the transaction.** It did what request U4 asked,
  for a feature a maintainer wrote without being told how.
* **A route with a form cannot have its table's name, and two
  builders in two trials each tried that name.** Each was stopped by
  `has a table, remove Form or choose a different form name` and
  renamed the route. That is now [request U11](upstream.md#requests).
* **Nothing about the form token, after a review.** The maintainers
  of copies B, C and D each sent a form without a valid one from a
  script outside the tests and got `HTTP 403`. A test by copy A's
  maintainer stopped at `missing hidden _csrf input` before it sent
  one. By their reports those of copies A, B and D then took the
  token from a page with a form, and copy C's says only that its
  script was fixed. We drafted a request, U12, and [withdrew it](upstream.md#requests)
  before it was sent: Board's signed-in test sessions already send
  the token, and Tram's guide says so. What is left is [friction](upstream.md#friction-with-no-request-yet):
  read at the pin and not run, the refusal is the one word
  `Forbidden` and nothing is logged.
* **Smaller things, each from the maintainers' reports and not
  repeated.** Three report that a new build started on a database
  that lacked its newest migration answered `HTTP 500`. Two report
  that the seeded accounts of a development run could not sign in to
  a compiled build, and one of them quotes the page: "Email or
  password was incorrect." [Friction](upstream.md#friction-with-no-request-yet)
  has each.

## Run it again

The judging program, its adapters and every faulty copy are in
[the trial's folder](../trials/invite), with [all it printed](../trials/invite/out)
in 97 numbered sessions. Sessions 94 to 96 are a control beyond the
plan, run after the review. The program gained that one control and
none of its rules changed. Its 93 unit tests run in the hosted check:

```sh
python3 -B -m unittest trials.invite.test_judge
```

The sessions need the four copies, Chrome and a Python with
Playwright. [One page](../trials/invite/rebuild.md) builds the
reviewers' folder again from what is saved here, and the reviewers'
own command lists run any session: [first round](../trials/invite/reports/judge-fix-commands.txt),
[copies A and B again](../trials/invite/second/reports/judge-a1-commands.txt),
[copies C and D](../trials/invite/second/reports/judge-a2-commands.txt),
[the tests of R4](../trials/invite/second/reports/judge-b-commands.txt).
The command of session 93 is in [the return of the agent who ran it](../trials/invite/reviews/pr7/rebuild.txt)
and that of sessions 94 to 96 in [the control's return](../trials/invite/reviews/pr7/control.txt).

A wrong case each check caught: observations 2 to 8 each have a
control built from the copy it judges. Observation 1's control is
Board as handed over, and the plan leaves observations 9 and 10 the
controls of their own trials. A join that counts and then adds in two
statements broke the limit in 26 to 30 pairs of 30 in the numbered
sessions and in as few as 23 in a checker's own. A copy that answers
a refused join as accepted was caught in 30 of 30 on all four copies.
Copy A itself is the wrong case for the second round's measurement
and for its tests.

## Limits

Every maintainer, reviewer and checker was an AI coding agent, of two
kinds, started by the Lead with no memory of the project. The Lead is
one too, wrote both plans and ran none of the sessions. No person has
repeated a run. One machine, four cores, SQLite, two processes each
on its own port, no balancer and no HTTPS, 14 December 2026.

The judging program was wrong before it was right. A checker found
seven places where its first version asserted less than the plan and
built two faulty copies that it passed. After the fixes a second
checker found three only partly done. A fourth reviewer closed two of
the three. The other is a later statement that could change a code
after it is made, and only the measured part of that observation
would see it. A third checker [lists what still gets through](../trials/invite/observations.md#what-the-program-still-cannot-see).
Copy A's fault was seen by every version.

A blind review before this page was merged marked three points as
blocking the merge. Each was right and each named sentences here, and
[the page on that review](../trials/invite/reviews/pr7/README.md)
lists them and what changed. An agent followed [the rebuild page](../trials/invite/rebuild.md),
with changes of its own that [its return](../trials/invite/reviews/pr7/rebuild.txt)
lists, and made session 80's measurement again with the same result
(session 93). After the page was corrected a second agent ran its
blocks as written and made session 92's measurement again with the
same result (session 97).

Each session of the plan ran once. Sessions 93 and 97 each repeat one
measurement and the control beyond the plan ran three times. Twenty
races that fail one time in twenty
would pass about one time in three, which is why the measurement with
no timing decides and the races do not. In copies C and D a replaced
code is never deleted, read in source by a reviewer and not run. Both
maintainers say so.

One verdict is the Lead's judgement. Copy C tells a member at a
replaced address that the link "has been replaced" and that they stay
on the board. The plan's rule forbids a page that says the link does
not work. The Lead passed it and [says why](../trials/invite/observations.md#what-the-reviewers-found).

The Lead's own expectations were a poor guide. Two of three were
wrong in the first round, and five of six were wrong for at least one
copy in the second.

Board `5ffaaf2` as handed over · Tram `7ecde694adb9` · Fizzy `64df0b6fdd34`

[Plan](../trials/invite/README.md) · [Second round's plan](../trials/invite/second/README.md) · [Evidence and limits](../trials/invite/observations.md) · [Asked of Tram](upstream.md) · [Next decision](../NEXT.md)
