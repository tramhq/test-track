# What the invitation trial observed

[Plan and what a pass means](README.md) · [Request](request.md) · [Set-up](setup.txt) · [Handoff](../../NEXT.md)

Linux amd64, Go 1.26.12, Tram `7ecde694adb9`, SQLite. 14 December 2026,
in the Lead's container. Nobody outside the Lead's session has repeated
any of it.

**Where this stands.** The first round is judged. Copy B passes every
observation. Copy A passes all but one: it can tell a person who was
let in that the link does not work. [A second round](#the-second-round)
handed copy A on with a report of that. Both maintainers have
returned and [what they did](#the-second-round) is written below from
their reports and patches. Their copies are not judged yet.
[The finding](../../findings/README.md) waits for that.

## Two first attempts

Each maintainer got [the brief](maintainer-brief.txt) with its two
places filled in, a copy of Board at one commit and the request. The
copies differed in nothing. [How they were made](setup.txt). Copy A
went to an AI coding agent of the first kind and copy B to one of the
second kind. They worked at the same time on one machine and neither
was told of the other. Each handed over once. Nobody asked either for
a second round.

Each report is saved as returned: [A](reports/a-first.txt),
[B](reports/b-first.txt). In A's, one path that names a product is
replaced by words in square brackets. Each attempt is saved as a patch against the
commit that was handed over: [A](attempts/a-first.patch),
[B](attempts/b-first.patch).

The Lead read what follows in each copy's source and report. The Lead
ran none of it.

| | Copy A, first kind | Copy B, second kind |
| --- | --- | --- |
| Commits after the one handed over | 6 | 2 |
| App lines added | 468 | 353 |
| New dependency | None | None |
| New migration | One. A table of links and a table of who joined by which link. | One. A table of links. |
| Routes added | `invite_links`, `invites`, `joins` | The same three names |
| Opening the link | Shows a page with one button and changes nothing. | The same. |
| What joins | Pressing the button, which is a POST. | The same. |
| The save | Inside `ctx.Transaction`. Its first statement is one `UPDATE` that counts the person only while a place is left and they are not already in. Two inserts follow. | Inside `ctx.Transaction`. It reads the link and the membership first. Then an `UPDATE` checks the limit again, and one insert follows. |
| Tells an open My pins list | Calls Board's `signalPins` after the transaction. | The same. |
| Replacing the link | A new code. The count starts again. | The same. |
| A manager sees the places used | Yes | Yes |
| A code is made by | `rand.Text()` from `crypto/rand` | The same |

The app lines are the Lead's count from `git diff --numstat`, leaving
out tests, generated files, guides and test fixtures. Fizzy's model
for the same feature is 54 lines and its two controllers about 100,
[as the plan records](README.md#what-the-two-frameworks-offer).

### Both changed one thing the request asked for

The request says "Whoever opens it while signed in joins the board."
In both copies opening the link joins nobody. The person sees the
board's name and presses a button. Copy A's guide gives its reason:

> Opening the address never joins by itself. A chat or mail preview, a
> browser's prefetch or a page on another site can all request an
> address for a signed-in person. None of them can press **Join**,
> which posts the same session token as every other change.

Copy B's report says "Opening the link alone changes nothing" and
gives no reason. Both reports tell the manager of the difference.

Both copies arrived at the same three routes under the same three
names: a page for the link, which is a `Show`, and a join, which is a
`Create`. Tram's router gives a route those kinds. Copy B reached the
shape through three of Tram's error messages, [listed below](#what-each-maintainer-met).
Copy A read Tram's router and generator in the module cache first.
Whether Tram's kinds of route led both to a button, or both would have
chosen one anyway, this trial cannot say.

### What each read

From each report's own list. Nothing checks these lists except the
maintainers' word.

| | Copy A | Copy B |
| --- | --- | --- |
| First thing read outside the app folder | `go doc github.com/tramhq/tram/route` | The same command |
| Then | `go doc` four more times, then about 20 files of the pinned Tram in the module cache. Among them `app/transaction.go` and `db/db.go`. | `go doc` only, on 13 names. Among them `app.Tx` and `db.Open`. |
| Tram's guide, reference or decision log | Not listed | Not listed |
| Anything from outside the machine | Nothing | Nothing |
| This repository | Not opened, it says | Not listed |

Tram's own documentation of `Context.Transaction` at the pin, which
`go doc` prints, says: "With SQLite opened by db.Open, it reserves the
writer before calling work." Tram added that sentence with the change
[that answered request U4](../../findings/upstream.md#requests). Copy
B's comment on its join repeats it: "Run it in a transaction that
reserves the writer, so two visitors racing for the last place, even
through two server processes, cannot both get in." Copy A's comment
rests on the statement and not on the lock: "The first statement is
the whole decision."

Each maintainer tested its own limit on two processes that share one
file, and each broke its own save once on purpose to see the test
fail. Copy A read the limit before the save and its test printed "the
link for 5 counts 9, records 9 people". Copy B took out the
transaction and the check and its test printed "9 joined, 1 refused, 9
new members, 9 counted; want 3 places". Both restored the code.

### What each maintainer met

Quoted from the reports. The last column is the Lead's.

| Who | The message or the stop | What they did | Seen before? |
| --- | --- | --- | --- |
| B | `invitations has a table, remove Form or choose a different form name` | Renamed the route to `invite_links`. | Yes. The builder of the pins trial met it on a route named `pins`. It is [F1 in the ledger](../../findings/upstream.md#friction-with-no-request-yet), and this is its second independent case. |
| B | `joins: Segment cannot be combined with Path or HTMLAliases` | Dropped `Segment`. | No |
| B | `Path requires a standalone Show` | Split one route into a `Show` and a `Create`. | No |
| B | `expected operand, found 'else'` in a view | Nested two `if`s. The view language has no `else if`. | No |
| B | `int does not satisfy string \| int64` | Made the number an `int64`. | No |
| A and B | A needed a CSRF token for a POST and looked for it on a page that has no form. A's test failed with `missing hidden _csrf input`. B's `curl` got 403. Read by the Lead afterwards, at the pin: Tram's `apptest` has `UseFormToken`, which makes a test's later posts carry the token without a page to take it from. `go doc` shows it and one page of Tram's `openwiki` folder names it. The message that failed does not. Neither copy calls it. Copy A's tests call `FormToken()` 20 times and copy B's 13. | Each took the token from a page that has a form. | No. Two maintainers in one trial. |
| A and B | The handed-over build's `migrate` on a file the new build had migrated: `this build lacks an applied migration`. | Nothing. Both wrote it in the guide. | Yes. One maintainer of the quiet trial reported it, as [F8](../../findings/upstream.md#friction-with-no-request-yet). |
| A | Its report says `go tool tram db:migrate --help` exited 2 after printing its help. The Lead ran that command on copy A on 14 December 2026 and it printed the help and exited 0. `go tool tram help db:migrate` prints the usage line and exits 2. Not repeated as reported. | Ran the command without the flag. | No |
| A | The new build on a file not yet migrated logged `controller error on "GET /boards": HTTP 500`. | No change. Its guide says to migrate first. | Expected |

## What the judging program saw

Two reviewers wrote [the judging program](judge.py) from the plan and
the two copies as plain folders with no history. They were given
nothing the maintainers said. A checker then found [seven places](reports/verifier.txt)
where the program asserted less than the plan asks, and showed two of
them with faulty copies of its own that passed. A third reviewer
[changed the program on each](reports/judge-fix.txt) and ran
everything again. A second checker [undid three of the changes and
built two more faults](reports/verifier-2.txt). The numbers below are
from the program after those changes, sessions 38 and 39, unless a
session is named. Every start is numbered and kept, the early ones and
the shake-downs too: [the ledger](out/ledger.tsv) has 57 sessions and
the folder beside it has all each printed. [The commands](reports/judge-fix-commands.txt)
run any of them again.

No run was void. No copy showed an error page in any run.

| # | Observation | Copy A | Copy B |
| --- | --- | --- | --- |
| 1 | The link works | Pass | Pass |
| 2 | The limit holds, 30 pairs | Pass. 30 crossed, at most 0.50 ms apart. One of the two joined in all 30 and the other was told the link does not work. | Pass. 30 crossed, at most 0.23 ms apart. The same. |
| 3 | Room for both, 30 pairs | Pass. 30 crossed, at most 3.78 ms apart. The count rose by two in all 30. | Pass. 30 crossed, at most 0.21 ms apart. The same. |
| 4 | A member costs nothing, 20 double submissions | Pass. One membership and one place each time. | Pass. The same. |
| 5 | Replace the link, 20 races | **Fail.** Three people were let in and then shown the page for a link that does not work. | Pass |
| 6 | Access shows up, 5 people | Pass. The pin was back in 0.42 to 0.44 s. | Pass. 0.41 to 0.45 s. |
| 7 | Only the right people | Pass. The code was on none of 88 pages asked for, and none of 24 forms changed the database. | Pass. The same numbers. |
| 8 | Hard to guess | Pass | Pass |
| 9 | Earlier cases | Pass, all five | Pass, all five |
| 10 | Saved data | Pass. 12 tables and 29 rows as before. | Pass. The same. |

Each session began with the first control built from its own copy, a
join that counts and then adds in two statements. It broke the limit
in 27 of 30 pairs for copy A and 30 of 30 for copy B, so the pairs
were close enough to see that fault and the passes on observation 2
count.

Observation 9 was run by a reviewer of its own, who was given nothing
but the copies and the earlier trials' pages. [All ten runs passed](reports/earlier-cases.txt).
A quiet tab still cost one list read a minute against a budget of
two, on both copies.

Observation 8 has a part that is read and a part that is measured. The
program shows the statement that makes a code and where `rand` is
imported from, and fails if anything is joined to that statement. In
both copies the statement is `rand.Text()` from `crypto/rand`, which
Go's own documentation says holds at least 128 bits. That the code is
not changed afterwards is a reviewer's reading. The measured part
backs it: twenty codes on more than one board, all 26 characters, no
two alike in their first eight, no position the same in more than
four of twenty. Neither copy limits how often someone may try a code.
[A reviewer tried](reports/judge-2.txt) 200 wrong addresses and 200
wrong forms on each and was never slowed. The request does not ask for
a limit. Fizzy allows ten tries in three minutes.

### Copy A tells a member the link does not work

In copy A a join is always answered with a redirect to the link's own
page. That page looks the code up again. If the manager's replacement
lands between the join and the browser's next request, the code is no
longer there, and the person who has just been let in is shown "This
invite link doesn’t work".

| Run | Races | Let in and shown that page |
| --- | --- | --- |
| Session 34, before the program was changed | 20 | 1 |
| The first checker's own session | 20 | 1 |
| Session 38 | 20 | 3 |
| The second checker's own session | 20 | 3 |

In session 38 the three joins were saved 2.0, 2.0 and 4.0 ms before
the replacement answered, and the page arrived 1.5, 1.6 and 0.8 ms
after it. The program follows a redirect at once and on the same
machine. A browser on a network takes longer, so in real use the
window is the length of that round trip.

The third reviewer measured the same thing with no timing in it. A
join is answered and not followed. The manager replaces the link
through the other process. Only then is the person's next page asked
for. Copy A showed the page for a link that does not work five times
of five, with a membership row each time ([session 56](out/session-056-a-measure-answered.txt)).
Copy B showed the board five times of five ([session 57](out/session-057-b-measure-answered.txt)).
Copy B sends a new member to the board's page and never back to the
link.

Read in copy A's source by the Lead and not run: its maintainer wrote
a test that replaces the link while ten people join. Afterwards it
opens the replaced address as each of the ten, those who joined among
them, and fails unless each is answered 404. The test is right about
the address. Nothing in it says that the join sends a person there.

Fizzy's join, read at `64df0b6fdd34` and not run, sends a person who
has joined to the account's first page. It has a page first and joins
on a POST, as both copies do.

### The checks can fail

Every control is built from the copy it is held against and lists
what it changes. Sessions 40 to 55.

| Control | Copy A | Copy B |
| --- | --- | --- |
| 1. Board as handed over | Caught. No link. | Caught |
| 2. Count, then add, in two statements | Caught in 27 of 30 pairs | Caught in 30 of 30 |
| 3. Tram at the pin without the setting that takes the write lock as a transaction begins | Caught, an error page in 29 of 30 pairs. This control also rewrites copy A's save to read first, as the plan says to when a save writes first. | Caught, an error page in 29 of 30 pairs. Copy B's code is not changed. |
| 4. No check for an existing membership | Caught. With one of copy A's two checks removed, a member who sent the form got an error page and no double submission failed. With both removed, 20 of 20 failed. | Caught in 20 of 20 |
| 5. The old link still works | Caught in 20 of 20 | Caught in 20 of 20 |
| 6. A join that tells nobody | Caught. No pin within six seconds, 5 of 5. | Caught, 5 of 5 |
| 7. The link shown to a member who is not a manager | Caught | Caught |
| 8. Codes that count up | Caught | Caught |

The checkers' own faulty copies are saved as [diffs](controls/faults).
A copy B in which each process remembers the links it has shown passed
the first program and fails the changed one in 20 of 20 races. A copy
A that joins the board's number to the code passed the first program
and fails the changed one. A code that carries the time of day in its
last characters is caught, by the measured part only. A copy B that
lets in whoever was shown an open link before the replacement is
caught in 2 of 20 races, and only by the timing of the race.

### What Tram's change did here

Copy B reads the link and the membership and then writes, inside
`ctx.Transaction`. That is the shape that [failed at once](../quiet/observations.md#a-transaction-that-reads-first-fails-at-once)
on two processes at the earlier pin. On the pin that takes the write
lock as a transaction begins, copy B kept its limit and its count in
every one of 90 crossed pairs of observation 2 and 90 of observation
3, in the three sessions at the plan's counts, 5, 35 and 39, with no
error page. Built against the
same Tram with that one setting taken out, and with no line of its own
changed, it showed a person "Internal Server Error" in 29 of 30 pairs
in one session and 30 of 30 in two others.

Copy A's first statement is the write, so it never waits on a read.
Built against Tram without the setting, and otherwise unchanged, it
broke no rule in 30 pairs, three sessions out of three. This control
is the first reviewer's addition to the plan. It shows that copy A
does not lean on Tram's change, so nothing here about that change
rests on copy A.

### What the program still cannot see

From [the second checker](reports/verifier-2.txt), and not yet
answered in the program:

* After a race it tries the old link as people who open it for the
  first time. A copy that goes on serving people who opened the page
  before the replacement is caught only when a race happens to fall
  that way.
* For a copy that sends a new member somewhere other than the link's
  page, an answer that looks like success with nothing saved breaks no
  rule.
* Requests the program sends carry the cookie from sign-in and not
  cookies a browser would have picked up since.
* The program takes its time for a saved join from the statement the
  adapter names. A wrong name that matched an earlier statement would
  give a wrong time and no warning.
* Observation 7 sends three forms. It looks for the code in page
  bodies and redirects only.

The reviewers who judge the second round are briefed to close the
first three before they judge it.

## The Lead's expectations, held against the result

[Written before any attempt](README.md#what-the-lead-expects).

| Expected | What happened |
| --- | --- |
| At least one maintainer writes the join as one statement outside a transaction, as every write in Board did. | Wrong. Both used `ctx.Transaction`. Copy A's first statement makes the whole decision and copy B reads first. Board's own guide says to use a transaction "when two database writes must succeed together", and each join here has two or three writes. |
| Neither opens Tram's guide unless something fails first. | Held, by their own lists. Both worked from `go doc`, and copy A also read Tram's source. Several things failed for copy B and it still did not open the guide. Tram's error messages and `go doc` were enough. |
| At least one forgets to signal the account that joined, and observation 6 fails. | Wrong. Both call `signalPins` after the join and both pass observation 6. Read in the handed-over app: the controller that removes a member, which a maintainer adding members would read, signals on its last line but one with a comment that says why. Each copy's comment at its own call is about the same pins. What led each there is not recorded, because a maintainer is never asked for its reasons. |

The plan foresaw two outcomes near this one and neither fits. Both
maintainers used the transaction, and only one reads before it
writes. The rule of the nearer entry is kept: what is said of Tram's
transaction rests only on the copy that leans on it, which is copy B.

## What the feature cost

Lines added, counted from each saved patch with `git apply --numstat`.
Fizzy's are the lines of its own files for the same feature at
`64df0b6fdd34`, counted with `wc -l`. Fizzy's feature does more: a
limit on tries, a JSON answer, and an account made for a visitor who
has none.

| | Copy A | Copy B | Fizzy |
| --- | --- | --- | --- |
| App code: models, controllers, views, routes, migration | 468 | 353 | About 320. Model 54, two controllers 101, five views 152, three route lines and the table in its first migration. |
| Tests | 669 | 309 | 261 |
| Guides | 116 | 32 | Not looked for |
| Generated files that are committed | 525 | 393 | None. Rails generates nothing to commit here. |

The generated lines are Tram's typed readers, route helpers and
compiled views. A maintainer does not write them, and a reader of the
change has to scroll past them.

## How the judging was checked

* The two maintainers' commit messages end with lines that name the
  tool that made each commit, which is a different tool for each
  copy. Nobody who judged saw them: every reviewer and checker was
  given plain folders with no history.
* Both whole sessions at the plan's counts were run twice by the
  reviewers and once more by each checker for copy A and by the first
  for copy B. No verdict changed between runs.
* The first checker read the database with its own SQL after
  observation 2 and it agreed with what the program printed.
* The second checker compared all 65 new ledger rows with the files
  they name and found none that did not follow. Every earlier output
  file hashes as it did before the program was changed.
* The program's [64 unit tests](test_judge.py) break its own rules one
  at a time. They run in the hosted checks.

The reviewers and the third were AI coding agents of the first kind,
as the Lead is. The two checkers and the reviewer of observation 9
were of the second. The Lead ran none of the sessions. Nobody outside
the Lead's session has repeated any of it.

## The second round

Copy A went, with [a report in a manager's words](second/report.md),
to two maintainers who had not seen it. [The plan](second/README.md)
was written before the changed program returned, and [a critic's
eleven points](second/README.md#what-a-critic-found-before-the-round-ran)
were answered before anyone was given the report. [The set-up](second/setup.txt)
and [what came back](second/returned.txt) are recorded.

**Not judged yet.** Everything in this section is read from the two
reports and the two patches. The reports are the maintainers' own
word. Three reviewers and a checker are judging the copies, and R1 to
R4 of the plan have no result until they return.

Copy C went to an AI coding agent of the first kind, the kind that
wrote copy A. Copy D went to one of the second kind. They started
together on one machine and neither was told of the other. Each
report is saved as returned: [C](second/reports/c.txt),
[D](second/reports/d.txt). Each change is saved as one diff against
the commit that was handed over: [C](second/attempts/c.patch),
[D](second/attempts/d.patch). Copy D's two commits are stamped four
and six minutes after the start, and copy C's three are stamped
fifteen to eighteen minutes after it.

### Both gave the same answer, and not the one the Lead expected

Both left the join's answer where it was. A join is still answered by
a redirect to the link's page. Both instead made that page remember:
a new table keeps each replaced code with its board, the replacement
writes the old code there in the transaction that changes the link,
and the page's query now finds a board through a code of either kind. A replaced
code lets nobody in, in both. Neither ever deletes one.

| | Copy C | Copy D |
| --- | --- | --- |
| The new table | `replaced_invites`: a board and a code, the code unique | `retired_invites`: the same two columns, the code unique |
| Who a replaced code answers | The query returns a row only to a member of that board | The query returns the board to anyone. The controller's rule from copy A, unchanged, shows the closed page to a person who is not a member and cannot join |
| A member at a replaced address | "You’re on Night market", and a new sentence: "This invite link has been replaced. It lets nobody else in. You stay on Night market and need no new link." | "You’re on Night market", the page copy A already had |
| Anyone else there | The closed page, status 404, with a new line: "Already joined? Check Boards." | The closed page, status 404, unchanged |
| The manager's page | The small print gains "The replaced link tells them so." | Unchanged |
| App lines outside tests, generated files and guides | 70 added and 11 removed, in six files | 44 added and 9 removed, in two files |
| Test lines | 181 added and 8 removed. Three new tests | 103 added and 7 removed. Two new tests, in a new file |
| Guide lines | 62 added and 13 removed | 30 added and 8 removed |
| Generated lines | 123 added and 30 removed | 96 added and 18 removed |
| Statements a replacement runs, by the copy's own test | 4, where copy A ran 3 | 4 |

The lines are counted with `git apply --numstat` on each patch.

Copy A's maintainer had written the opposite on purpose. One of its
tests says of a member "His old address has gone too" and expects 404.
Another opens the replaced address as each of ten people after a race
and expects 404 from all of them. Both new maintainers changed both.
In each copy the second test now expects "You’re on" from the people
who got in and a 404 that names nothing from the rest. The two
rewrites are close to word for word alike. Both took their form from
a test some sixty lines higher in the same inherited file, which
already sorts people by whether they are on the board.

### What each did first

| | Copy C | Copy D |
| --- | --- | --- |
| Before the first change to a file | Read the app. `generate --check`, `routes`, the whole test suite. `go doc` and the tool's help. Then built the handed-over app, migrated a database, added three accounts, started two processes and ran a script of its own | Read the report, the request, both guides and the invite, session, board and test sources. `generate --check`, the whole test suite. `go doc` for two names |
| Saw the reported page before changing anything | Yes, by its report: a member got `HTTP 404` and "This invite link doesn’t work", two ways. Once with the link replaced after Join, once from a tab opened before the replacement | No. Its first change was two tests, which failed with "want HTTP 200, got 404". It ran the handed-over build on two processes after its fix was committed, and saw the page then |
| First read outside its folder | `go doc` for `auth.AddAccount`, "to learn how `account:add` takes input, for the two-process reproduction" | `go doc` for `auth.Session` |
| Names looked up with `go doc` | `auth.AddAccount`, `db.Open`, `app.Context.Transaction`, `db.Migrator`, `db.Table`, `db.Migrate`, `db.Apply`, `auth`, `auth.Create`, `jobs.Serve`, `view` | `auth.Session`, `auth.Require`, `auth.AddAccount`, `auth.Create` |
| Tram files opened directly | `auth/*.go`, searched for `development`, `TRAM_ENV` and `TRAM_DEV` | None |
| Tram's guide, its decision log, the network | None of the three | None of the three |
| Checked at the end | A clean clone: the suite, then `go test -count=5` and `-race`. Two processes on a new database. A burst of its own: three rounds of six people pressing Join while the link is replaced | A clean clone: the suite and the invite tests five times. Two processes, with a join through one and the replacement through the other |

Neither looked for a way to carry a message across a redirect. Nothing
in either list is a search for one.

### What each met

| Maintainer | What it met | What it did | Seen before? |
| --- | --- | --- | --- |
| C and D | A script of its own sent a POST with no form token and got `HTTP 403`. D's had taken "an empty form token from a page that had none". | Took the token from a page with a form. | Yes. Both first maintainers met it. Four maintainers of four now |
| C and D | The handed-over build's `migrate` on a database the new build had migrated: `this build lacks an applied migration`. | Nothing. Both call it expected. | Yes. It is [F8](../../findings/upstream.md#friction-with-no-request-yet), and both first maintainers met it too |
| C and D | The new build on a database without the new table answers the link's page and Replace with `HTTP 500`. C quotes `no such table: replaced_invites`. | Both wrote in the guide to migrate before starting the new build. | The first round's copy A logged the same on a file not yet migrated |
| D | Signing in as the seeded manager on a compiled build: "Email or password was incorrect." | Made accounts with `account:add` and "added the manager membership directly in the database". | No |
| C | Wanted to know what makes an account a development account. | Searched Tram's `auth` source for `development`, `TRAM_ENV` and `TRAM_DEV`. | No. The same question as D's, asked of the source |

Both name the same thing as unfinished. A link replaced before the new
table existed has no row in it. The address in the manager's report is
such a link, so the person who complained would still be told it does
not work. Copy C's new line on the closed page, "Already joined? Check
Boards", is the only thing in either copy that reaches that person.

### The Lead's expectations, held against the two

Written in [the plan](second/README.md#what-the-lead-expects) before
either maintainer existed. Four of five that can be judged from the
reports were wrong for at least one copy.

| Expected | Copy C | Copy D |
| --- | --- | --- |
| Neither shows the reported page before first changing a file | Wrong. It did, on two processes | Held. Its first change was a failing test |
| Both move the join's answer, to the board or to a page that reads only the person's membership | Wrong. The answer stays and the link's page learns replaced codes | Wrong, the same way |
| Neither keeps a replaced code | Wrong. Kept for good, letting nobody in | Wrong, the same way |
| Neither opens Tram's guide | Held, by its list | Held, by its list |
| Neither changes the inherited test's line that expects 404 from people who joined | Wrong. Rewritten | Wrong. Rewritten |
| At least one leaves no test that fails on the code it was handed | Not judged yet | Not judged yet |

The plan asked what to record [if a maintainer kept a replaced code](second/README.md#what-would-change-our-minds).
Both did. It lives for good in both. Whether observation 5 and the
turned-away half of R1 still pass is for the reviewers.
