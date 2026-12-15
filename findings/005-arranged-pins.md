# A feature's fourth change held across versions on Tram, and every maintainer built the page for a refusal alone

**By the rule this trial fixed before it ran: nothing for Tram.** Four
maintainers changed Board so that a person can put their pins in
their own order, and two made the same change to a small Rails app.
[The rule](../trials/inheritance/README.md#which-recommendation-follows)
counts first attempts. Each of the four Tram copies failed
observation 2 and no other observation of the order itself, so that
place scores 1.0, against 0.25 across versions and nought across
processes. For that place the rule says the fault is in the product's
rule, that no framework owns it, and that the recommendation is
nothing for Tram, with [what tripped the maintainers](#what-tripped-the-maintainers)
written for adopters.

**The Lead disagrees on one point and recommends one request: let an
app supply the page that answers a request Tram refuses.** Observation
2 did not fail on the order. Every list was right in every copy. It
failed on what a person is shown when the app says no. In all four
Tram copies that was a page holding only `404 page not found`. The
page is Tram's own. An action can send a page of its own in its
place, each time it would have returned the error, and Tram has no
one place where an app says what such a page is. A person reaches
the bare page by pressing a button on a page left open after the pin
was removed in another tab. The request did not ask for a page
there, and the plan's line that counts a framework's page as a
failure was kept from the maintainers with every other pass
criterion. So this is what four maintainers did unprompted, and what
each built when told. In its one correction each built a
replacement, each alone, and two built the same thing under the same
name: a package that wraps the whole router and rewrites Tram's
plain answers. One Rails copy never showed such a page and the other
mended it in seven lines. Four of the five requests Board has had so
far brought their own answer to a refusal. Public Tram's `main`,
read again on 15 December 2026, has the same table of answers and no
such place.

Everywhere else that this change leaned on Tram, Tram held. No Tram
copy lost a pin or an order through an upgrade, a rollback or a
return at its first attempt, and no faulty build got past the copy's
own tests on Tram. Everything ran on one machine on 14 and 15 December
2026, with AI coding agents of one kind as maintainers, reviewers and
readers. No person has repeated any of it.

## What was asked

[Drew's brief](../trials/inheritance/brief.md) asks where Tram keeps
saving work as a feature grows, and where the app's team starts
maintaining machinery it expected the framework to provide.
[The plan](../trials/inheritance/README.md) was on `main` before any
maintainer started. Its rule for the recommendation was tested twice
on made-up results first.

[The request](../trials/inheritance/request.md) is that a person can
put their pins in their own order. It was given to six maintainers,
two for each of three apps.

| Arm | The app handed over | Runs as |
| --- | --- | --- |
| A | Board from `main`, with all four of its features | Two processes on one SQLite file |
| B | Board as it was when pins were its only feature, moved to the same Tram | One process |
| C | A small Rails app built from Board's first request | One process |

Each maintainer was a fresh AI coding agent of the second kind. It
got the app, the app's guide, the request and [a brief](../trials/inheritance/maintainer-brief.txt)
that states what must stay true for a user after the change, during
an upgrade and after a rollback. It got no observation, no faulty
build and no design. A fresh agent then reviewed each copy as a pull
request. A program written by another agent judged each copy by
thirteen observations in arm A and eight in arms B and C. Every copy
failed something, so each maintainer got one report back, written as
the person who runs the app would write it, and corrected its copy
once. Eleven faulty builds were then made from three of the corrected
copies.

Tram is at Board's pin, `7ecde694adb9`. Arm C is Rails 8.1.4.1 with
Ruby 3.3.6.

## What the rule gives

| Copy | Fails at its first attempt | Passes |
| --- | --- | --- |
| a1 | 2 | 1, 3 to 10, 12, 13 |
| a2 | 2 | 1, 3 to 10, 12, 13 |
| b1 | 2 and 10 | 1, 3, 4, 8, 12, 13 |
| b2 | 2 | 1, 3, 4, 8, 10, 12, 13 |
| c1 | 10 | 1, 2, 3, 4, 8, 12, 13 |
| c2 | 2 and 10 | 1, 3, 4, 8, 12, 13 |

[The record](../trials/inheritance/record/README.md#the-six-first-attempts-15-december-2026)
has each run. The rule scores three places over the Tram copies.

| Place | Observations | Failed, over the copies that run it | Score |
| --- | --- | --- | --- |
| The order itself | 1 to 4 | 4 over 4 | 1.0 |
| Across processes | 5, 6 and 7 | 0 over 2 | 0 |
| Across versions | 8 to 13 | 1 over 4 | 0.25 |

The order itself is highest, and the rule's line for it is the first
paragraph of this page. The rule's second and third questions are not
asked. For the record, the second would have set arm B's one failure
among observations 8, 10, 12 and 13 against arm C's two.

### What tripped the maintainers

Three things, and the rule asks that they be written for a team
adopting Tram.

1. **What a person sees when the app says no.** Five of six copies
   answered a refused request with a page the framework ships, and
   the four on Tram did so for a button a person can press. On Tram,
   an action that returns "not found" gives a page with those words
   and nothing else: no way back, no layout, no reason. The app as
   handed over already did that for a card a person cannot open, and
   all four maintainers followed it for a pin that is no longer
   there. Nothing in the request told them not to. Before calling a
   change done, open the page twice, remove the row in one and press
   each button in the other.
2. **A command in the guide that nobody ran as written.** Three of
   six guides failed observation 10 on one sentence each. b1's backup
   example copies a file the app does not have. c1's and c2's guides
   each offer two ways to put last week's code back, and a sentence
   that is true for one way is false for the other. In c2 the other
   way let the framework's own rollback command drop the column, and
   every order with it. Run every command of an upgrade guide on a
   copy of saved data, once for each way the guide offers.
3. **A test that stands in for last week's build is a copy made by
   hand.** Three maintainers wrote one unasked, and those tests caught
   most of [the faulty builds](#which-check-caught-a-faulty-build).
   Nothing holds the copy against the build it stands for. Say in the
   guide where its statements came from.

Nothing tripped a maintainer in the order's own rule. No copy in any
arm put a list in the wrong order, lost a pin at an upgrade, or
failed after a rollback or a return.

## Where the Lead disagrees with the rule

The rule files a failure at observation 2 under the order itself and
says no framework owns it. The Lead wrote that line expecting a list
in the wrong order. That is not what failed.

Observation 2 has four parts. Sam sends the copy's own arranging
request for three cards that Pat has pinned and Sam has not. In all
six copies Sam's list stayed as it was, Pat's stayed as Pat set it
and no pin appeared that nobody made. The fourth part is that Sam
gets no error page, and [the plan](../trials/inheritance/README.md#reviewer-only-decide-what-a-pass-means)
counts a page the framework ships as one and a page the copy wrote as
none.

That fourth part is the plan's and nobody else's. [The request](../trials/inheritance/request.md)
says nothing of what a refused request should show. No maintainer
was told that a framework's page would count against the copy. The
six code reviews did not call it a defect here either: three
reviewers of Tram copies sent Sam's request, got the 404 and listed
it among the things that work. A team content with a bare 404 for a
stale button would have passed five more copies, and this page would
have no disagreement in it.

| Copy | A card Sam can open and has not pinned | A card Sam cannot open |
| --- | --- | --- |
| a1, a2, b1, b2 | 404, a page that holds only `404 page not found` | The same |
| c1 | 303, back to My pins | 303, back to My pins |
| c2 | 303, back to My pins | 404, the page Rails ships |

a1 answered one request of three with a page of its own, and the
other two as the table says. The same runs pressed a button on a page
left open after the pin was removed in another tab, which is how a
person meets this without forging anything. The four Tram copies
answered `404 page not found`. Both Rails copies went back to My
pins.

**The page is Tram's and an app cannot replace it.** Two readers and
a third who tried to refute them [read Tram's source](../trials/inheritance/reviews/tram-read/README.md)
at the pin without being told what to expect. One table in
`app/http.go` answers nine kinds of refusal in plain text, among them
not found, not signed in, forbidden, conflict, a form it cannot read
and a record the database layer calls invalid. There is no setting
for an app's own page, for all of them or for one. An action that
wants its own page must build it and send it itself, each time. A
form or an id that cannot be read fails in generated code before the
app's action runs, so no action can answer it at all.

Public `main` at `2f377935961d`, 213 commits after the pin, was
[read the same way](../trials/inheritance/reviews/tram-read-2/README.md)
before this page was written. The table is the same, one line lower,
and no commit between adds a place for an app's page. Tram's guide
shows an action sending a page of its own for a record it refuses,
for a lost edit and for an expired form. For a row that is not there
its examples send plain text. The guide wraps the router for storage
and for polling, and no page uses a wrapper to answer a refusal.

**Four maintainers built four replacements.** Each got back one
paragraph that said which page had answered and that the person did
not want it. None was told what should answer instead.

| Copy | What its correction built | Size | The correction took |
| --- | --- | --- | --- |
| a1 | A page of its own for each refusal of the arranging action | A 12-line view, 52 lines in the controller, 75 of tests | 215 s, 23 tool calls |
| a2 | A package `internal/errorpage` that wraps the router. It holds back every plain-text answer of 400 or more and sends Board's page in its place | 128 lines, 99 of tests, a view and 3 lines in `main.go` | 375 s, 32 tool calls |
| b1 | A package of the same name that does the same | 97 lines, 50 of tests, a view | 264 s, 26 tool calls |
| b2 | A helper that shows My pins with a sentence and keeps the 404 | About 33 lines in two controllers, 19 of tests | 114 s, 12 tool calls |
| c2 | `rescue_from ActiveRecord::RecordNotFound` in the app's one base controller, which sends the person back with a sentence | 7 lines | 603 s, 31 tool calls, with its guide mended in the same correction |

a2 and b1 did not see each other's work. Read in the two files, and
not run beyond the observations: each wrapper stands in front of
every request the app serves. Each decides from the status and the
content type which answers to rewrite. a2's lets a WebSocket
handshake through untouched and b1's passes on the taking over of a
connection. Each has to guess from a status what Tram meant, because
a status and a word are all Tram hands on: both tell a person at
every 403 that the page had expired. b1's throws away the sentence
Tram sends for a record the database layer refuses, and a2's keeps
one only if it ends in a full stop. Each has one test. a2's sends
eight refused requests and opens a stream through the wrapper. b1's
sends six and no stream. Neither sends an upload. The next
maintainer of either copy inherits it.

Both Rails copies answer with a redirect that carries a sentence to
the next page, which Rails gives in one argument. Tram has nothing
that carries a sentence across a redirect, at the pin or on public
`main`, so a Tram copy that wants to say why must send a whole page
with the refusal.

**It is the fourth request of five to do this.** [Part 1](../trials/inheritance/machinery.md#where-boards-own-code-goes-around-what-tram-gives)
lists where Board's own code goes around what Tram gives. For pins,
Tram's 401 in plain text became a redirect to sign-in. For titles, a
lost edit got a conflict page of Board's own where Tram would answer
"Conflict". For the invite link, on a branch not yet merged, a number
Tram could not read and a record it called invalid each became
Board's page with a sentence, and [a form the router refuses](upstream.md#friction-with-no-request-yet)
could not be answered at all. For arranging, it is the page for a pin
that is gone. Only the request for a list that stays current on two
processes brought none. Each answer was written by a different
builder in a different way.

So the failure the rule counted is at a place the framework owns, and
the rule's label for it is wrong. Both readings are on this page, as
the plan asks.

## Where Tram kept saving work

**Across versions.** This was the part of the question the plan
expected to hurt. It did not. At the first attempt all four Tram
copies kept every pin and every list's order through the upgrade,
served last week's build on the upgraded file, and kept the orders
through a return. Their one failure across versions is b1's backup
command. A Tram migration can only add, and an added column is never
empty: it is zero. So all four maintainers added one whole-number
column with one generated call, and there was no statement in the
upgrade to get wrong and no way back to write.

* The guide's upgrade on 50,000 pins took 0.2 to 0.9 seconds in the
  Tram copies and 2.0 and 2.1 in the Rails copies.
* Both Rails guides failed on a sentence about taking the release
  out. Rails offers a way back, both maintainers had to say when not
  to use it, and in c2 the trial used it and lost the orders.
* A fault put into the Rails copy's migration passed all 48 of that
  copy's tests, because a Rails test starts from the finished schema
  and never runs a migration's statements. [The same harm on Tram](../trials/inheritance/faults/README.md)
  could not be put in the migration. It had to go in the list's own
  query, where three and seven tests caught it.

The zero has a price, and it is under [the next heading](#where-the-apps-team-writes-what-it-expected-the-framework-to-give).

**Across two processes.** Both copies of arm A passed observations 5,
6 and 7 at the first attempt: thirty crossed pairs of moves, nine of
nine changes on the other process's open page within six seconds, and
a quiet minute inside Board's budgets. Each copy's move runs in
Tram's transaction, which at this pin takes SQLite's writer before
the first read, and neither maintainer wrote anything for that.
What carried a change to the other process is Board's own relay, which
[the ledger](upstream.md) already describes, and each maintainer
called it for the new write.

**The generated-files check.** a2 once committed without running the
generator again, and Tram's own check said so before anything else
ran.

## Where the app's team writes what it expected the framework to give

[Nine agents counted](../trials/inheritance/part-2/README.md#what-each-maintainer-used-adapted-bypassed-and-disabled)
what each maintainer used, adapted, bypassed and disabled, two
readers and a matcher for each arm. The two readers named the same
row in 323 of 370.

| For each copy | a1 | a2 | b1 | b2 | c1 | c2 |
| --- | --- | --- | --- | --- | --- | --- |
| Uses of what the framework gives | 12 | 13 | 12 | 13 | 15 | 18 |
| Adapts | 6 | 6 | 7 | 7 | 4 | 4 |
| Bypasses | 5 | 7 | 5 | 5 | 2 | 1 |
| Disables | 2 | 2 | 0 | 0 | 2 | 3 |
| Mechanisms written | 12 | 10 | 9 | 10 | 11 | 9 |
| Lines in them | 239 | 277 | 252 | 220 | 165 | 128 |
| Of those lines, a kind Board's team already maintains | 161 | 242 | 126 | 96 | 94 | 96 |

The brief asks that useful application logic be told from repeated
work a framework might eliminate.

**The order's rule is the app's, and all six wrote it.** A new pin
goes first. A move changes places. A pin on a board the person has
left keeps its place unseen. Five of six write one row for each pin
on every move, 36 to 41 statements with thirty pins and 204 to 209
with two hundred. Only a1 renumbers in one statement, 6 at either
size. No framework chose that for them.

**Reading and writing one person's rows in an order is not the
app's, and on Tram it is written by hand.** All four Tram copies read
the list and write the order with their own SQL through the database
handle. The file Tram generates for pins offers `Create`, `Last` and
`All` for the pins of one card: no change to a row, no order, no
reading by person. The app as handed over already works that way, so
the maintainers followed the house. [Part 1](../trials/inheritance/machinery.md#what-the-plans-rule-reads-here)
found the same before this trial: four of the five mechanisms that a
later request had to change sit on the path of a write Board put
together by hand, because what Tram generates creates a row. The
Rails copies have one or two such places each. Public `main`
generates the same functions and no more: nothing that changes a
row, changes it on a condition, or reads in an order the app names.

**Zero that means "not placed yet".** The reviewers marked it new in
every Tram copy. An added column cannot be empty on Tram, so each
maintainer gave zero a meaning and wrote the code that treats a pin
at zero as newer than every placed pin. Both Rails copies left the
column empty for such a pin. The zero is also why a pin made by last
week's build during a rollback needs nothing done for it on Tram.
It is stored exactly as an unplaced pin is. The saving and the cost
are the same fact.

**A test that stands in for last week's build.** a1, b2 and c1 each
wrote one, of 39, 24 and 10 lines. The two on Tram replay the
statements last week's build sent, copied by hand into the test. The
plan had already read that Tram runs such a check for its own sample
blog and ships none to an app. Three of six maintainers wrote the
app's own without being asked. Public `main` now gives a test the
database as it stood before a named migration, in Tram's decision
D204, which cites [a row of Board's ledger](upstream.md#friction-with-no-request-yet).
Its own comment says it does not recreate a historical build and
that the test inserts old records with SQL. So the statements of
last week's build are still copied by hand, and D204's guide says to
try the actual older build on a disposable copy before a deployment.

**The page for a refusal**, as above.

**In the grown app, most of what a maintainer wrote was a kind the
team already maintains.** 161 of a1's 239 lines of mechanism and 242
of a2's 277, against about half in arm B. The request was the same.
Arm A's maintainers took 634 and 672 seconds and 58 and 67 tool
calls for the first attempt. Arm B's took 355 and 353 seconds and 51
and 43. Arm A's own tests take 36 seconds to run and arm B's under
two, because one package of Board's tests starts two processes, and
every later change pays that on every run.

## Which check caught a faulty build

[The faulty builds' page](../trials/inheritance/faults/README.md) has
all of it. Eleven builds, each the smallest change a fresh agent
could make that does one of five harms and nothing else, put into
the corrected copies of a1, b2 and c1.

| Check | What it caught | What it cost |
| --- | --- | --- |
| The language's checks, the framework's check of generated files, the framework's database commands | None of eleven. The builds were made to build and to finish an upgrade | 0.1 to 2 seconds each |
| The copy's own tests | Ten of eleven, each by at least one test its maintainer wrote in this change at the first attempt | 2 seconds in arm B, 5 in arm C, 36 to 41 in arm A |
| A code review by a fresh agent | Eleven of eleven. Ten reviewers saw the tests red first. One found the eleventh with every test green | About 22 tool calls and two to five minutes each |
| The observations | Ten at first. The eleventh passed the observation it had to fail, because the judging program was wrong | 23 seconds to 14 minutes a run, and a program that took ten rounds with its author and six readings |

The eleventh build at the tests is the Rails copy's faulty
migration. The eleventh at the observations is a build in which one
person's arranging changes other people's lists. The program read
"the list as it was" after the arranging, so it compared the damage
with itself. Five readings and three controls had not shown that. The
faulty build showed it in one run. The program's author moved the
reading, two agents read the change, and every tree was judged again
at that observation: the build fails, and no other line moved.

The Lead forecast, before any ran, that the two faults across
versions would pass every check below the observations in every arm.
That was wrong in all three arms. The tests that stand in for last
week's build caught both.

## What the change cost

| | a1 | a2 | b1 | b2 | c1 | c2 |
| --- | --- | --- | --- | --- | --- | --- |
| First attempt, seconds and tool calls | 634, 58 | 672, 67 | 355, 51 | 353, 43 | 319, 25 | 367, 39 |
| Lines added: app, tests, guide, generated | 201, 264, 118, 140 | 179, 369, 113, 112 | 209, 187, 70, 131 | 167, 177, 64, 113 | 120, 176, 71, 3 | 83, 196, 99, 3 |
| Code review, seconds and tool calls | 330, 32 | 248, 27 | 185, 26 | 238, 33 | 216, 19 | 216, 22 |
| Observations failed at the first attempt | 1 | 1 | 2 | 1 | 1 | 2 |
| Corrections | 1 | 1 | 1 | 1 | 1 | 1 |
| The correction, seconds and tool calls | 215, 23 | 375, 32 | 264, 26 | 114, 12 | 88, 7 | 603, 31 |
| Lines the correction added: app, tests, guide, generated | 64, 75, 18, 55 | 184, 140, 30, 89 | 183, 79, 44, 136 | 37, 19, 3, 34 | 0, 0, 30, 0 | 74, 50, 32, 0 |
| Observations failed after it | 0 | 0 | 0 | 0 | 0 | 0 |

Observation 7, the quiet minute and the copy's own tests, was made
for the corrected a1 and a2 after the other runs. Both pass.

**Reviewer effort.** The six reviews hold 26 numbered points. Two
readers [tied each point to an observation](../trials/inheritance/part-2/README.md#which-review-points-an-observation-should-bear-out)
without seeing a verdict. Five are tied to observation 10 and none
to any other. The first attempts bore out one of the five, the wrong
file name in b1's backup command. They also bore out a point on c1's
listing that one reader alone had tied. The sentence c2 failed on is
in no review. No reviewer named the bare page at observation 2 as a
defect. Four of the six did name it for a button pressed on a page
left open across a rollback.

**What the next maintainer inherits**, by the same count, before the
corrections:

| | a1 | a2 | b1 | b2 | c1 | c2 |
| --- | --- | --- | --- | --- | --- | --- |
| Columns and indexes added | 1, 0 | 1, 0 | 1, 0 | 1, 0 | 1, 1 | 1, 1 |
| Tests added | 7 | 6 | 3 | 4 | 15 | 17 |
| Sentences in the guide that oblige someone | 13 | 15 | 13 | 14 | 13 | 12 |
| Steps to put the version in, and to take it out | 6, 3 | 6, 3 | 5, 3 | 6, 4 | 8, 7 | 8, 4 |

The corrections added to that a page for refusals in each Tram copy
and, in a2 and b1, the wrapper round the router.

**Human observations.** There are none. No person built, reviewed,
ran or read any part of this.

## Rails beside Tram

The comparison is arm B against arm C, which start level.

* **Across versions, close, and Tram ahead by one.** Arm B failed one
  of the four observations it shares with arm C, and arm C failed
  two. All three are sentences in a guide. No copy in either arm lost
  a pin or an order.
* **At a refusal, Rails ahead.** One Rails copy never showed a
  shipped page, the other showed it for one card of three and mended
  it in seven lines at one documented place. Both Tram copies showed
  Tram's page for every refusal, and mended it with 33 lines in one
  and a 97-line package in the other.
* **In lines of mechanism, Rails ahead.** 165 and 128 lines against
  252 and 220.
* **In what the guide obliges, Tram ahead.** Three or four steps to
  take the version out against seven and four, and no sentence about
  when the framework's own rollback is safe.
* **In time, a tie.** 355 and 353 seconds against 319 and 367.

## What we would tell Tram

One request, drafted in [the ledger](upstream.md) as U13 and not
sent. Sending it is Drew's decision.

> Let an app supply the page that answers a request Tram refuses.
> Today nine kinds of refusal are answered in plain text from one
> table. An action can send its own page at each place it would have
> returned the error, and there is no one place for the app's page.
> Four maintainers given the same request each shipped Tram's bare
> `404 page not found` to a person who pressed a button on a stale
> page. Each then built a replacement alone. Two wrapped the whole
> router in a package of 97 and 128 lines that rewrites any plain
> answer of 400 or more. Board had already written its own answer to
> a refusal for each of its three earlier requests.

The Lead asks for nothing else from this trial. It gives no reason
to ask Tram for a way back or for statements in a migration. The
copies with neither did a little better across versions than the
copies with both.

Two rows of friction go with it. F15 is marked as seen on public
`main`: D204 gives the test Board had to fake. A new row, F17, is
the test that stands in for last week's build.

**Tram's team already reads the ledger.** Eleven of Tram's decisions
link this repository, three of them added since 14 December 2026,
and D204 answers a row that was never sent. A row written in public
may be acted on before Drew decides whether to send it. That is no
reason to write less. It does mean "not sent" is no longer the same
as "not seen".

## What public Tram already gives

[The plan](../trials/inheritance/README.md#which-recommendation-follows)
says that if public `main` already gives what the recommendation
asks, the recommendation is to move the pin. It does not. Three
readers and three who tried to refute them [read `main`](../trials/inheritance/reviews/tram-read-2/README.md)
at `2f377935961d` against the pin. Nothing was built or run.

| What this trial leaned on | At the pin | On public `main` |
| --- | --- | --- |
| One place for an app's own page at a refusal | None | None |
| A sentence carried across a redirect | None | None |
| Changing a row, or reading in an order, from generated code | None | None |
| A column that may be empty, a default other than zero, a statement over old rows, a way back | None | None |
| A test that starts from the tables as they were before one migration | None, and Board faked it by hand | `apptest.NewDatabaseBefore`, in D204 |
| Running last week's build on the new tables | For Tram's own blog | For Tram's own blog, and a helper that gives an app's two builds one database. The launcher and the old build are the team's |
| Counting SQL statements in a test | None, and Board keeps its own counter | `apptest.NewWithSQLCounts`, for one process |

The last two rows bear on [Board's pin move](../NEXT.md#next-step), which
is the next piece of work, and on [the operator question](../questions/operator.md).

## What would change the Lead's mind

* **One documented place that was missed.** If Tram's guide shows
  one place where an app answers these refusals with its own page,
  the request becomes a line in Board's guide and nothing for Tram.
  Three readers at the pin found none, and neither did a reader
  on public `main` or the agent who tried to refute it.
* **A team that does not mind the bare page.** The failure is the
  plan's criterion and not the request's. If the people who use
  Board are content with `404 page not found` for a stale button,
  nothing failed in the order itself and the rule's result stands
  without a second paragraph.
* **Maintainers who do not ship the bare page.** All six were agents
  of one kind. If a person, or agents of another kind, given the same
  app and request, write the page at the first attempt without being
  told, then what this trial saw is one kind of agent following the
  house, and the fix is in Board.
* **A wrapper that is small when someone who knows Tram writes it.**
  If the Tram team shows the wrapper in twenty lines that also hold
  for a stream and an upload, a guide page would do.
* **A request for which Board needs no answer to a refusal.** Four of
  five have needed one. The next feature is another chance to see it
  not happen.

What would strengthen it: either wrapper breaking a stream or an
upload in a later change.

## Run it again

Everything a team needs is in this repository, in public Tram at the
pin and in public Rails. The data is invented.

```sh
git clone https://github.com/tramhq/test-track.git test-track
cd test-track
git fetch origin '+refs/heads/*:refs/remotes/origin/*'
test -f trials/inheritance/kit/rebuild.sh || git checkout --detach origin/trial/inheritance
sh trials/inheritance/kit/rebuild.sh "$PWD" /home/user/inherit-judge
python3 trials/inheritance/kit/check-trees.py "$PWD" /home/user/inherit-judge
```

The first command that matters makes the three apps handed over,
the six first attempts, the six final copies and the eleven faulty
builds, in about a second and without the network. The second holds
each of the 26 trees against the hash its saved run prints.
[The rebuild page](../trials/inheritance/rebuild.md) has the rest:
the gems for the Rails arm, the Go modules, the browser, and one
short run of record to set beside a saved one. The judging program
names fixed folders, so the folder has to be made at that path.

* To repeat the trial and not only its judging, give [the request](../trials/inheritance/request.md)
  and [the brief](../trials/inheritance/maintainer-brief.txt) to a
  maintainer of your own with one of the apps handed over, and judge
  the copy with [the program](../trials/inheritance/judge/judge.py).
  It needs an adapter for a new copy, and [its author's briefs](../trials/inheritance/judge-brief.txt)
  say what one holds.
* To check the Lead's disagreement, read the two wrappers:
  `internal/errorpage/errorpage.go` in the final copies of a2 and
  b1.
* To check what is said of Tram, [the questions put to its source](../trials/inheritance/reviews/tram-read-2/workflow.txt)
  are saved with the answers.

Two agents made the folders again this way and all 26 trees matched.
[The page on that check](../trials/inheritance/reviews/rebuild/README.md)
says what was tried. A third, the reviewer of this branch's pull
request, then followed the page to its end and made two short runs
from the folder it had built, one of b1 and one of c2. Each gave the
saved run's verdicts for observations 1, 12 and 13, on the same
program, the same saved state and the same tree. The gems a rebuild
installs are not the very gems the Rails arm ran on, and the short
run of c2 is the only run made on them. [Its report](../trials/inheritance/reviews/pr14/README.md#run-it-again)
is saved. No whole run has been made from a rebuilt folder.

## Limits

* **One kind of agent, and no person.** Every maintainer, reviewer,
  reader, fault maker and the program's author was an AI coding agent
  of the second kind. The plan meant maintainers of two kinds. A
  limit on the first kind's use on these days left one.
* **Two maintainers an arm.** A score of 1.0 is four copies. The
  difference between T and R is one sentence in one guide.
* **The Lead's disagreement rests on the Lead's reading of what
  failed.** The rule was fixed beforehand and the disagreement was
  not. A reader should weigh it as an argument made after the result.
* **The plan's own choice made a shipped page a failure**, and no
  maintainer knew of it. The request does not mention it. A team
  that is content with a bare 404 for a stale button would have
  passed five more copies. What the trial shows of maintainers is
  what they built once told, and that each was told once in one
  paragraph.
* **Neither wrapper was run beyond the observations.** What each
  does to an upload or a long answer is read from its file.
* **The agents shared a machine.** One maintainer listed the Lead's
  scratch folder and opened nothing. One saw the Lead's two server
  processes. One reviewer of a faulty build stopped servers by name.
* **The judging program was wrong once that we know of**, at
  observation 2, and only a faulty build showed it. Observation 11 is
  recorded and never judged, and its copy of the same reading was
  left as it was.
* **A ruling made after the fact.** Nine faulty builds also failed
  observation 10, on guide sentences that state the promise the fault
  breaks. The Lead ruled that this ends no fault and [logged it](../LOG.md)
  after seeing the results. The reviewer of this branch's pull
  request is asked to rule on it apart from the Lead.
* **Parts of guide sentences were not tried**, between one and five
  rows a copy. [The record](../trials/inheritance/record/README.md)
  names each.
* **Observation 7 was not run on a faulty build.** It takes eighteen
  minutes a build.
* **Rails' way back was used once, by the trial and not by a
  maintainer.**
* **Line counts are agents' counts**, and "a kind Board's team
  already maintains" means for arms B and C only that Board has a
  mechanism of that kind.
* **Read, not run:** everything said of Tram's source, at the pin
  and on public `main`.
