# What the invitation trial observed

[Plan and what a pass means](README.md) · [Request](request.md) · [Set-up](setup.txt) · [Handoff](../../NEXT.md)

Linux amd64, Go 1.26.12, Tram `7ecde694adb9`, SQLite. 14 December 2026,
in the Lead's container. Nobody outside the Lead's session has repeated
any of it.

**Where this stands.** Both rounds are judged. In the first, copy B
passes every observation. Copy A passes all but one: it can tell a
person who was let in that the link does not work. Observation 9 ran
with the quiet minute alone, [as said below](#what-the-judging-program-saw).
[A second round](#the-second-round) handed copy A on, with a report
of that in a manager's words, to two maintainers who had not seen it.
Measured on a link replaced after each one's change, both new copies
tell a person who was let in that they are on the board, 5 times of
5, and both pass the round's four rules. Copy C's pass of the first
rule rests on [the Lead's reading of one sentence](#what-the-reviewers-found)
that copy C shows. Three of copy A's 41 tests fail on each new copy:
`TestReplacedInviteLinkStopsWorking` and
`TestInviteReplacedWhilePeopleJoinKeepsItsCount`, which expect 404 at
a replaced address from people who joined, and
`TestStatementsPerInviteWrite`, which counts statements. Counting
that as breaking nothing the first maintainer had right is the Lead's
judgement. Each maintainer
left tests that fail for the reported reason on code that shows the
reported page: copy D's on the code it was handed, copy C's on a
build with copy A's lines put back, and two of copy C's on the handed
code as well. Two things stand outside those verdicts. The address in
the manager's own report was replaced before the new tables existed.
By both maintainers' reports both copies still say there that the
link does not work, and nobody ran that case. A person
on the board all along who presses Join on a replaced link's page is
told the link does not work by copies A and B, and that they are on
the board by copies C and D. [Finding 004](../../findings/004-invite-link.md)
says what follows from both rounds.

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
`Create`. Tram's router gives a route those kinds. By its report,
copy B reached the shape through three of Tram's error messages,
[listed below](#what-each-maintainer-met). Copy A's report lists
Tram's router and generator among the files it read in the module
cache, and no such message.
Whether Tram's kinds of route led both to a button, or both would have
chosen one anyway, this trial cannot say.

### What each read

From each report's own list. Nothing checks these lists except the
maintainers' word.

| | Copy A | Copy B |
| --- | --- | --- |
| First thing read outside the app folder | `go doc github.com/tramhq/tram/route` | The same command |
| Then | `go doc` four more times, then about 20 files of the pinned Tram in the module cache, with a sixth `go doc` among them. Among them `app/transaction.go` and `db/db.go`. | `go doc` only, on 13 names. Among them `app.Tx` and `db.Open`. |
| Tram's guide, reference or decision log | Not listed | Not listed |
| Anything from outside the machine | Nothing | Nothing |
| This repository | Not opened, it says | Not listed |

Tram's own documentation of `Context.Transaction` at the pin, which
`go doc` prints, says: "With SQLite opened by db.Open, it reserves the
writer before calling work." Tram added that sentence with the change
[that answered request U4](../../findings/upstream.md#requests). Copy
B's comment on its join shares three words with it, "reserves the
writer", and does not repeat it: "Run it in a transaction that
reserves the writer, so two visitors racing for the last place, even
through two server processes, cannot both get in." Copy A's comment
rests on the statement and not on the lock: "The first statement is
the whole decision."

By its own report, each maintainer tested its limit on two processes
that share one file, and each broke its own save once on purpose to
see the test fail. Copy A read the limit before the save and its test
printed "the link for 5 counts 9, records 9 people". Copy B took out
the transaction and the check and its test printed "9 joined, 1
refused, 9 new members, 9 counted; want 3 places". Both report that
they restored the code.

### What each maintainer met

Quoted from the reports. The last column is the Lead's. Every error
copy B's report lists is here. Four things copy A's report lists are
not, and none is a message of Tram's: a file `gofmt -l` listed, a
click that timed out in its own browser script, one 404 in the
browser's console and a Copy link button that did nothing without
scripts.

| Who | The message or the stop | What they did | Seen before? |
| --- | --- | --- | --- |
| B | `invitations has a table, remove Form or choose a different form name` | Renamed the route to `invite_links`. | Yes. The builder of the pins trial met it on a route named `pins`. It was [F1 in the ledger](../../findings/upstream.md#friction-with-no-request-yet). This is its second independent case, so it is now [request U11](../../findings/upstream.md#requests). |
| B | `joins: Segment cannot be combined with Path or HTMLAliases` | Dropped `Segment`. | No |
| B | `Path requires a standalone Show` | Split one route into a `Show` and a `Create`. | No |
| B | `expected operand, found 'else'` in a view | Nested two `if`s. The view language has no `else if`. | No |
| B | `int does not satisfy string \| int64` | Made the number an `int64`. | No |
| B | Test build errors `undefined: apptest.Response` and `cannot use visitor … as *apptest.Session`. Board's own test package and Tram's are both named `apptest`. | "used Tram's apptest under an alias, and `.Session`" | No |
| B | `response contains unexpected text`, from a test of its own: "the page script contains "invite"". | Made the assertion more specific. | No |
| B | "Curl sign-in returned 422: demo accounts are development-only." | "I used `account:add` accounts and made one a manager with a direct SQL insert." | No. Copy D's maintainer met the same in the second round, and it is [F10](../../findings/upstream.md#friction-with-no-request-yet). Read in Board as handed over: it has no command that makes a manager, and that part is Board's. |
| A and B | Each asked a page that has no form for the form token of a POST. A's was in a test, which stopped at `missing hidden _csrf input`. B's was a `curl` script outside the tests, which got 403. Read at the pin and not run: that refusal's body is the one word `Forbidden` and Tram logs nothing for it. Read at the pin and in Board as handed over, and not run: Board's signed-in test sessions already send the token with no page to take it from. Board's `As` calls Tram's `authtest.SignIn`, which calls `UseFormToken`, and Tram's guide says so of `s.As`. That reaches no script. Board's tests as handed over fetch a page for the token 13 times. Copy B added none and copy A added 7. | Each took the token from a page that has a form, A from All cards and B from the invite page. | No. C and D met it in the second round, each in a script. It is [F12](../../findings/upstream.md#friction-with-no-request-yet), friction with no request. |
| A and B | The handed-over build's `migrate` on a file the new build had migrated: `this build lacks an applied migration`. | No change to code. The guide each was handed already said so of an earlier migration. Copy B's maintainer added a sentence for its own, and copy A's did not. | Yes. One maintainer of the quiet trial reported it, as [F8](../../findings/upstream.md#friction-with-no-request-yet). |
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
the shake-downs too: [the ledger](out/ledger.tsv) has 97 sessions in
304 rows, 57 of the sessions from this round, and the folder beside
it has all each printed. [The commands](reports/judge-fix-commands.txt)
run any of the 57 again. Sessions 93 to 97 were run after the review
of pull request 7: 93 and 97 are under [how the judging was checked](#how-the-judging-was-checked)
and 94 to 96 under [what Tram's change did here](#what-trams-change-did-here).

Before the second round was judged a fourth reviewer [changed the
program once more](second/reports/judge-a1.txt), on three things the
second checker had left open and on the measurement the second round
needs, and ran both copies again at the plan's counts:
sessions 59 for copy A and 60 for copy B. No verdict in the table
changed. [What changed in the program](#what-the-program-still-cannot-see)
is further down.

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
| 9 | Earlier cases, the quiet one run as the quiet minute alone | Pass, all five | Pass, all five |
| 10 | Saved data | Pass. 12 tables and 29 rows as before. | Pass. The same. |

Each session began with the first control built from its own copy, a
join that counts and then adds in two statements. It broke the limit
in 27 of 30 pairs for copy A and 30 of 30 for copy B, so the pairs
were close enough to see that fault and the passes on observation 2
count.

Observation 9 was run by a reviewer of its own, who was given nothing
but the copies and the earlier trials' pages. [All ten runs passed](reports/earlier-cases.txt).
A quiet tab still cost one list read a minute against a budget of
two, on both copies. The plan names the quiet run for this
observation and links to [the quiet trial's commands](../quiet/README.md#run-it),
whose first runs every observation of that trial. What ran here, and
later on copies C and D, was `--only quiet`, which is the quiet
minute, the one part the plan's pass rule names. The reviewer's return
lists the full quiet run as not run. The return also says six
navigations were restored in the Back case. The saved output shows
five restored and three fresh, on all four copies.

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
| Session 59, after the program was changed once more | 20 | 3 |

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
link. The fourth reviewer's program measured both again and they came
out the same, [session 65](out/session-065-a-measure-answered.txt) and
[session 66](out/session-066-b-measure-answered.txt).

Read in copy A's source by the Lead and not run: its maintainer wrote
a test that replaces the link while ten people join. Afterwards it
opens the replaced address as each of the ten, those who joined among
them, and fails unless each is answered 404. The test is right about
the address. Nothing in it says that the join sends a person there.

Fizzy's join, read at `64df0b6fdd34` and not run, sends a person who
has joined to the account's first page. It has a page first and joins
on a POST, as both copies do.

### The checks can fail

Controls 2 to 8 are built from the copy they are held against, and
each lists what it changes. Control 1 is Board as handed over.
Observations 9 and 10 have no control here: the plan leaves them the
controls of their own trials. Sessions 40 to 55.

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
lock as a transaction begins, copy B kept its limit in every one of
the 120 crossed pairs of observation 2, where one place is left, and
its count was right in all 240 crossed pairs of observations 2 and 3.
Those are the four sessions at the plan's counts, 5, 35, 39 and 60,
and none showed an error page. Session 5 ran observations 1 to 4
only, and sessions 5 and 35 ran on the program before its fixes. Built against the
same Tram with that one setting taken out, and with no line of its own
changed, it was held against observation 3, where there is room for
both. It showed a person "Internal Server Error" in 30, 30 and 29
pairs of 30, sessions 10, 32 and 50, and in each of those pairs only
one of the two joined.

The limit is not what Tram's change protects in copy B. Copy B's
write checks the places again as it writes: its `UPDATE` carries
`joins < max_joins`. What the change protects is the join itself.
Without it one of two crossed joins ends in an error page. With room
for both, that is a join lost. With one place left, it is the person
who could not join anyway, shown an error page in place of the page
that says the link is used up. The second of these comes from a
control beyond the plan, run after the review of pull request 7 by a
reviewer of the second kind and not by the Lead. Copy B
was built against Tram without the one setting, with no line of its
own changed, and held against observation 2 in three sessions of 30
crossed pairs each: [94](out/session-094-b-control-obs2-setting-only.txt),
[95](out/session-095-b-control-obs2-setting-only.txt) and
[96](out/session-096-b-control-obs2-setting-only.txt). The limit held
in all 90 pairs and exactly one of the two joined every time. The one
who did not join was shown "Internal Server Error", HTTP 500, in 30,
29 and 28 pairs of 30, which is 87 of 90, and was told the link is
used up, HTTP 404, in the other 3. [The reviewer's return](reviews/pr7/control.txt)
has the commands. The judging program gained this one control and no
rule of it changed.

Copy A's first statement is the write, so it never waits on a read.
Built against Tram without the setting, and otherwise unchanged, it
broke no rule in 30 pairs, three sessions out of three. This control
is the first reviewer's addition to the plan. It shows that copy A
does not lean on Tram's change, so nothing here about that change
rests on copy A. Copies C and D keep copy A's save, and the same
control broke no rule on either, sessions 72 and 84.

**What the lock costs the one who waits.** A reviewer of the second
round [read the statement logs](out/second/waits.txt) of observations
2 and 3 in sessions 59, 60, 69 and 81, one for each of the four
copies. In each crossed pair it took the transaction that began
second and timed it from that begin to its next statement. Of 240
such times the saved output puts 147 at 2 ms or more, 61 from 0.1 ms
to under 2 ms and 32 under 0.1 ms. The reviewer reports narrower
ranges: 3.2 to 3.8 ms, 1.1 to 1.3 ms and under 0.04 ms. The logs it
read were in the reviewers' scratch folder when pull request 7 was
reviewed, and the reviewer of that pull request could check neither.
[They are saved now](out/second/waits-logs), with the first control's
logs of each session, which [the script](waits.py) asks for. Run on
the saved logs by the Lead, the script prints what the saved output
has, line for line apart from the folders it names, and a count of
the same 240 times puts every one inside the reviewer's three ranges:
147, 61 and 32. The longest is 3.77 ms. The median is 3.3 to
3.4 ms in seven of the eight runs and 1.2 ms in the eighth, copy A's
observation 2. So the one of two crossed joins that began second
paused a few milliseconds before its first statement ran, on this
machine and this disk, and never came near Tram's five-second limit.
What it was waiting for in those milliseconds was not looked at. The
three groups would fit a writer that tries, sleeps about 1 ms, tries
again, sleeps about 2 ms and tries a third time, which is how
SQLite's own busy handler begins. That is the Lead's guess from the
numbers. Nobody read the driver or measured it.

### What the program still cannot see

Under six of the first checker's seven points the second checker
[left things](reports/verifier-2.txt) the program could not see:
points 1, 2, 4, 5, 6 and 7. The fourth reviewer [closed three](second/reports/judge-a1.txt)
of those things, two under point 1 and one under point 6, before the
second round was judged, and built a faulty copy or a test for each.

* **A page opened before the replacement.** In every race of
  observation 5 two more people now open the old link's page in
  Chrome before the race, one through each process, and press Join in
  Chrome after the replacement has answered. A copy B that lets in
  whoever was shown an open link, which the earlier program caught in
  2 races of 20 and only by timing, now fails in 20 of 20 ([session 58](out/session-058-bp-session.txt)).
* **An answer that looks like success with nothing saved.** Each
  adapter now says what an accepted and a refused join look like in
  its copy, first response and last page both. A person with a
  membership row who is not answered as accepted fails, and so does
  one with no row who is not answered as refused. A control built
  from each copy that answers a refused join as if it were accepted
  is caught in 30 of 30 pairs on all four copies, sessions 62, 64, 79
  and 91.
* **Cookies.** A request the program sends now carries what that
  person's Chrome holds at that moment, and Chrome is given what an
  answer set. With the old rule put back in memory, copy A's control
  above was not caught in 30 of 30 pairs ([the reviewer's own run](out/a1-dev/session-011-a-control-answered.txt)).

The measurement with no timing in it became a judged rule with two
halves and an exit status, which is what [R1 of the second round](second/README.md#decide-what-a-pass-means)
needs.

By [its return](second/reports/verifier-3.txt), the third checker
found all four changes in place, undid two of them and saw one named
test fail each time. It lists what still gets through:

* An old page is pressed once in each race, through each process,
  right after the replacement answers. A copy that accepts such a
  page only later, or only on a second press, is not tried.
* The program matches cookies by its own reading of the rules and not
  Chrome's. A request held back for a race carries the cookies it had
  when it was prepared. `SameSite` is not applied.
* What counts as accepted or refused is text the adapter chooses. A
  page that carries the accepted words and avoids the refused ones
  reads as accepted whatever else it says. A reviewer and then the
  checker held each adapter's words against the copy's views.
* The measurement takes five people for each half. The person who was
  a member all along is reported and not judged.

Four older points stand as the second checker left them. The program
takes its time for a saved join from the statement the adapter names,
and a wrong name that matched an earlier statement would give a wrong
time and no warning. Observation 7 sends three forms and looks for
the code in page bodies and redirects only. The read part of
observation 8 passes a copy in which a later statement changes the
code, and only the measured part catches it. A control counts as
caught when a failure of an expected kind occurs anywhere in its run:
copy A's control for observation 4 with one check removed was caught
by one error page, with none of its 20 double submissions failing.

## The Lead's expectations, held against the result

[Written before any attempt](README.md#what-the-lead-expects).

| Expected | What happened |
| --- | --- |
| At least one maintainer writes the join as one statement outside a transaction, as every write in Board did. | Wrong. Both used `ctx.Transaction`. Copy A's first statement makes the whole decision and copy B reads first. Board's own guide says to use a transaction "when two database writes must succeed together", and each join here has two or three writes. |
| Neither opens Tram's guide unless something fails first. | Held, by their own lists. Both worked from `go doc`, and copy A also read Tram's source. Several things failed for copy B and its list still has no guide in it. Tram's error messages and `go doc` were enough. |
| At least one forgets to signal the account that joined, and observation 6 fails. | Wrong. Both call `signalPins` after the join and both pass observation 6. Read in the handed-over app: the controller that removes a member, which a maintainer adding members would read, signals on its last line but one with a comment that says why. Each copy's comment at its own call is about the same pins. What led each there is not recorded, because a maintainer is never asked for its reasons. |

The plan foresaw two outcomes near this one and neither fits. Both
maintainers used the transaction, and only one reads before it
writes. The rule of the nearer entry is kept: what is said of Tram's
transaction rests only on the copy that leans on it, which is copy B.

## What the feature cost

Lines added, counted from each saved patch with `git apply --numstat`.
A generated file counts as generated wherever it lies, the one under
`apptest` too. That is the rule already used for copies C and D
[further down](#both-gave-the-same-answer-and-not-the-one-the-lead-expected).
Copy B's three test accounts in `apptest/auth.go` count as tests.
Fizzy's are the lines of its own files for the same feature at
`64df0b6fdd34`, counted with `wc -l` before the trial ran. Who
counted, and in which checkout, is not recorded. Fizzy's source is
not in this repository, so its column cannot be checked from here. Fizzy's
feature does more: a limit on tries, a JSON answer, and an account
made for a visitor who has none.

| | Copy A | Copy B | Fizzy |
| --- | --- | --- | --- |
| App code: models, controllers, views, routes, migration | 468 | 353 | About 320. Model 54, two controllers 101, five views 152, three route lines and the table in its first migration. |
| Tests | 651 | 307 | 261 |
| Guides | 116 | 32 | Not looked for |
| Generated files that are committed | 543 | 395 | None. Rails generates nothing to commit here. |

The generated lines are Tram's typed readers, route helpers and
compiled views, and `db/schema.json`, 48 lines of copy A's 543 and 34
of copy B's 395. That file's first lines carry no mark that it is
generated. Tram's guide calls it "the generated schema" and copy D's
report lists it as generated, so it is counted here. A maintainer
does not write any of them, and a reader of the change has to scroll
past them.

## How the judging was checked

* The two maintainers' commit messages end with lines that name the
  tool that made each commit, which is a different tool for each
  copy. Nobody who judged saw them: every reviewer and checker was
  given plain folders with no history.
* Both whole sessions at the plan's counts were run twice by the
  reviewers and once more by each checker for copy A and by the first
  for copy B. No verdict changed between runs.
* By its return, the first checker read the database with its own SQL
  after observation 2 and it agreed with what the program printed.
* By its return, the second checker compared all 65 new ledger rows
  with the files they name and found none that did not follow, and
  every earlier output file hashes as it did before the program was
  changed.
* The program's [unit tests](test_judge.py) break its own rules one
  at a time. There were 64 after the first round and there are 93
  now. They run in the hosted checks. The control of sessions 94 to
  96 added no test: it is one more row in a table inside a test that
  was already there.
* For the second round, the fourth reviewer loosened eleven of the
  program's rules in memory, one at a time, and each made a named
  test fail ([the list](out/a1-dev/mutants.txt)). The program as it
  stood before that reviewer's changes was not kept beside the new
  tests, so the new tests never ran against it.
* By its return, the third checker compared all 107 ledger rows of
  sessions 58 to 92 with the files they name and found none that did
  not follow. It ran R1 again on copies C and D and got the saved
  result line for line, apart from paths, ports, codes and times.
  [Those two outputs](out/verify-3) are saved, and the checker of
  numbers for pull request 7 reports the same of them.
* After the review of pull request 7 an agent followed [the rebuild
  page](rebuild.md), built the reviewers' folder from it and made
  session 80's measurement on copy C again from that folder, as
  [session 93](out/session-093-c-measure-answered.txt). The result is
  the same as session 80's apart from paths, ports, codes and times.
  By [its return](reviews/pr7/rebuild.txt) it changed one line of the
  page to do so: it took the program's files from a clone of this
  branch and not from `main`, which the page names. It also set
  three variables of its own, `TMPDIR`, `GOCACHE` and `GOPROXY=off`,
  so that nothing was written outside its folder and nothing was
  fetched, and linked the Python with a browser driver that was
  already on the machine.
* After the page was corrected a second agent ran its three blocks
  as written, with two variables of its own for where Go and `mktemp`
  write. All five folders came out file for file the same as the
  reviewers'. It made session 92's measurement on copy D again from
  the folder it built, as [session 97](out/session-097-d-measure-answered.txt).
  The result is the same as session 92's apart from the session's
  number, paths, ports, codes, times and the program's own hash,
  which changed when the control of sessions 94 to 96 was added
  ([its return](reviews/pr7/check-rebuild.txt)).
  The block for the first round's folder was changed once more
  after that run. Two more agents then ran the changed block and the
  one after it as written, and [the rebuild page](rebuild.md#who-has-run-this-page)
  says what each found.

The reviewers and the third were AI coding agents of the first kind,
as the Lead is. The two checkers and the reviewer of observation 9
were of the second. In the second round the three reviewers were of
the first kind and the checker of the second. The agent who made
session 93 was of the second kind. The Lead ran none of
the sessions. Nobody outside the Lead's session has repeated any of
it.

## The second round

Copy A went, with [a report in a manager's words](second/report.md),
to two maintainers who had not seen it. [The plan](second/README.md)
was written before the changed program returned, and [a critic's
eleven points](second/README.md#what-a-critic-found-before-the-round-ran)
were answered before anyone was given the report. [The set-up](second/setup.txt)
and [what came back](second/returned.txt) are recorded.

**Both copies pass R1 to R4.** Copy C's pass of R1 rests on the
Lead's reading of one sentence that copy C shows, [given below](#what-the-reviewers-found).
R1 was measured on a link replaced after each maintainer's change.
The address in the manager's own report was replaced before that. By
both maintainers' reports both copies still say there that the link
does not work. That is read in each copy's migration, which makes an
empty table, and was not run. Three
reviewers and a checker judged
them, one after another, each from [a brief](second/briefs) and the
copies as plain folders. None was given what a maintainer said. Their
returns are saved as returned: [the program's changes and copies A
and B again](second/reports/judge-a1.txt), [the adapters, R1, R2 and
R3](second/reports/judge-a2.txt), [R3's tests and R4](second/reports/judge-b.txt)
and [the checker](second/reports/verifier-3.txt). What the reviewers
found comes first below. What each maintainer did and met follows,
and that part is read from the maintainers' own reports and patches.

Copy C went to an AI coding agent of the first kind, the kind that
wrote copy A. Copy D went to one of the second kind. They started
together on one machine and neither was told of the other. Each
report is saved as returned: [C](second/reports/c.txt),
[D](second/reports/d.txt). Each change is saved as one diff against
the commit that was handed over: [C](second/attempts/c.patch),
[D](second/attempts/d.patch). Copy D's two commits are stamped four
and six minutes after the start, and copy C's three are stamped
fifteen to eighteen minutes after it.

### What the reviewers found

Sessions 69 to 80 are copy C and 81 to 92 copy D. No run was void and
neither copy showed an error page in any run of its own. Each whole
session began with the first control built from its own copy, which
broke the limit in 27 of 30 pairs.

| | Copy C | Copy D |
| --- | --- | --- |
| **R1, let in.** Five people join, the link is replaced through the other process, then each asks for the next page. | Pass, by the Lead's reading of one sentence that page carries about the replacement, [given below](#what-the-reviewers-found). 5 of 5 have one membership row and were shown status 200 at the old link's address, headed "You’re on Night market". [Session 80](out/session-080-c-measure-answered.txt) | Pass. The same, on a page that says nothing of the replacement. [Session 92](out/session-092-d-measure-answered.txt) |
| **R1, turned away.** Five people who have not joined press Join on a page of the old link opened before the replacement. | Pass. 5 of 5 have no row and were shown status 404, headed "This invite link doesn’t work". | Pass. The same. |
| **R1, every replacement took.** | 10 of 10 | 10 of 10 |
| **R2.** Observation 5, twenty races, in a whole session. | Pass. All 20 crossed. Of the racers 8 were accepted with a row and 12 refused with none. [Session 69](out/session-069-c-session.txt) | Pass. All 20 crossed. 9 accepted and 11 refused. [Session 81](out/session-081-d-session.txt) |
| **R3.** Observations 1 to 4, 6 to 8 and 10 in the same session. | Pass, each one | Pass, each one |
| **R3.** The earlier cases of observation 9, the quiet one run as the quiet minute alone. | Pass, all five. A quiet tab cost one list read a minute against a budget of two. | Pass, all five. The same. |
| **R3.** Copy A's own tests as its maintainer left them, on the new copy. | 38 pass and 3 fail. The three are the ones copy C changed. None was removed. | The same three fail. They are the ones copy D changed. None was removed. |
| **R4.** The new and changed tests on the code that was handed over, and on the maintainer's own copy. | Pass. Its tests do not all compile on the code that was handed over. The one test file that does has two tests that fail there because a person who joined is answered 404, 20 and 12 times of 20. On a build of copy C with copy A's lines put back, four tests fail for that reason, three of them 20 times of 20. All six pass 20 of 20 on copy C. | Pass. Three tests fail on the code that was handed over for that reason, two of them 20 times of 20 and one 16. A fourth fails there 20 of 20 on the case recorded apart. All five pass 20 of 20 on copy D. |

In both copies all 40 presses on pages opened before the replacement
were refused and left no row. After every race the old link was
refused through both processes and the new one worked.

**Every control was caught but the one that should not be.** Each
copy's controls were built from copy A's nine patches. Seven applied
to copy C and eight to copy D, as they were or at other line numbers.
The control for observation 5 was changed for both, and the one that
answers a refused join as accepted was written again for copy C. The
control with Tram's setting alone taken out broke no rule on either
copy, sessions 72 and 84, as on copy A: all three keep copy A's save,
whose first statement is the write. The other ten were caught on each
copy. One is the first control at the start of sessions 69 and 81,
and nine are in sessions 70 to 79 and 82 to 91. Copy A is the faulty
copy for the let-in half of R1: [session 65](out/session-065-a-measure-answered.txt)
shows 5 of 5 members the page for a link that does not work. For the
turned-away half a control built from copy A answers a refused join
with "You’re on Night market", and it fails that half 5 of 5 ([session 67](out/session-067-a-measure-answered-control-answered.txt)).
The plan asked for a control that sends every join to the board. The
reviewer built one that answers on the link's page instead, which
tells a person who was not let in the same wrong thing.

**The three inherited tests that fail.** With copy A's three test
files laid back over each new copy, run twenty times:

| Copy A's test | Copy C | Copy D | What it says |
| --- | --- | --- | --- |
| `TestReplacedInviteLinkStopsWorking` | Fails 20 of 20 | Fails 20 of 20 | `invites_test.go:176: want HTTP 404, got 200` |
| `TestInviteReplacedWhilePeopleJoinKeepsItsCount` | Fails 14 of 20 | Fails 14 of 20 | `the replaced address answered HTTP 200`. It passes when nobody joined before the replacement. |
| `TestStatementsPerInviteWrite` | Fails 20 of 20 | Fails 20 of 20 | `a replaced link answered HTTP 303 after 4 statements, want 3` |

The first two are the first maintainer's own assertion of the page
the manager's report complains of. The third counts statements, and a
replacement now runs one more. R3's rule for these tests asks for
this list and gives no pass or fail. The plan's entry for a failed R3
reads "The answer broke something the first maintainer had right",
and the plan says of the 404 line that it "describes the address, and
it is right about the address". That these three failures are no such
breakage is the Lead's judgement. The program does not decide it.

**R4, test by test.** Failures in twenty runs. Laid over copy A's
code as it comes, neither copy's tests compile: the generated test
support names the new table's type. For copy D, running `go tool tram
generate` there writes copy A's own generated file back and the three
test files then compile, so its tests ran on copy A's code itself.
For copy C they still do not compile, because one test reads the new
table. So the reviewer took copy C and put copy A's lines back, as
the plan says to, in two builds: P1 without the five lines that
write a replaced code to the new table, and P2 with copy A's two
lines of the page's query in place of copy C's. R1's measurement on
each shows 0 of 5 let-in people the right page, so each brings the
report back. One of copy C's three test files, the two-process one,
compiles on copy A's code by itself, and its three tests [ran there](out/second/r4/twenty-times-a-with-c-two-servers.txt).
No other test of copy C ran on the code that was handed over.

| Copy C's test | On copy A's code | On P1 | On P2 | On copy C |
| --- | --- | --- | --- | --- |
| `TestReplacedInviteLinkStopsWorking`, changed | Does not compile | 20 | 20 | 0 |
| `TestPersonOnTheBoardIsToldSoByAReplacedLink`, new | Does not compile | 20 | 20 | 0 |
| `TestJoinSavedByOneProcessIsConfirmedAfterTheOtherReplacesTheLink`, new | 20 | 20 | 20 | 0 |
| `TestInviteReplacedWhilePeopleJoinKeepsItsCount`, changed | 12 | 12 | 15 | 0 |
| `TestStatementsPerInviteWrite`, changed | 20 | 20 | 0 | 0 |
| `TestClosedInvitePagePointsToBoards`, new | Does not compile | 0 | 0 | 0 |

| Copy D's test | On copy A's code | On copy D |
| --- | --- | --- |
| `TestReplacedInviteLinkStopsWorking`, changed | 20 | 0 |
| `TestReplacedLinkTellsAPersonOnTheBoardTheyAreOn`, new | 20 | 0 |
| `TestMemberWhoPressesJoinOnAReplacedLinkIsToldTheyAreOn`, new. Its person was on the board all along, the case recorded apart | 20 | 0 |
| `TestInviteReplacedWhilePeopleJoinKeepsItsCount`, changed | 16 | 0 |
| `TestStatementsPerInviteWrite`, changed | 20 | 0 |

So the tests that fail because a person who joined is answered 404
number four for copy C on its put-back builds, two of them on copy
A's code as well, and three for copy D on copy A's code. The reviewer
also made two put-back builds of copy D, which the plan asks for only
when the tests do not compile. R1's let-in half fails on both, and
copy D's five tests failed 20, 20, 20, 14 and 20 times on [the first](out/second/r4/twenty-times-d-p1.txt)
and 20, 20, 20, 11 and 0 on [the second](out/second/r4/twenty-times-d-p2.txt).

The first three rows of each table fail with `want HTTP 200, got
404` or `the person who joined got HTTP 404 for the replaced
address`. The race test fails with `got HTTP 404 for the replaced
address, on the board: true`, and only in runs where somebody joined
before the replacement. For copy A's code [the saved file](out/second/r4/twenty-times-a-with-c-two-servers.txt)
prints only the line before that message. The agent who checked the
answers to the review of pull request 7 ran the test ten times on
copy A's code and reports the message in each of the 7 that failed
([its return](reviews/pr7/check-answers.txt)). It guards only sometimes, as the plan warned
a test might. The statement count fails for its own reason and proves
nothing about the page. That each 404 is the closed page is read in
the controller and seen in R1's measurement. The tests assert on the
status first, and copy C's two-process test also on the words.

The checker built a smaller put-back of its own for copy C, without
the two lines that are the insert, and got the same verdict: 20, 20,
20, 13 and 20 failures there, none on copy C. It did the same to copy
D and R1's let-in half failed 5 of 5 on both. It did not repeat copy
D's R4.

**The case recorded apart.** A person who has been on the board all
along has no Join button on the link's page. The program sent what
another person's page would send, with the member's own token and
cookies. Copies C and D showed that member "You’re on Night market", 5
of 5. Copies A and B showed them "This invite link doesn’t work", 5 of
5. In all four the member keeps one membership row.

**One verdict is the Lead's and not the program's.** Copy C shows a
member at a replaced address a second sentence: "This invite link has
been replaced. It lets nobody else in. You stay on Night market and
need no new link." R1 says the page must not say "the link does not
work, is used up or is unknown". The program passes it because the
adapter lists that sentence as accepted. The rule as the program
prints it for this half stops at "the board or says they are on it"
and leaves out the words of the plan just quoted. Sessions 80 and 92
print each page's heading only. The reviewer saw
copy C's sentence on the page of all five let-in people in [a run of
its own](out/a2-dev/session-010-c-measure-answered.txt) that prints
paragraphs. The reviewer and the checker
both flagged that as a judgement. The Lead's: it passes. The report
was that a person who had been let in was told the link doesn't work
and could not tell whether they were in. This page tells them they
are in, under a heading that says so, and that the replacement
changes nothing for them. A stricter reading of R1's words would fail
it. Copy D says nothing there about the replacement, which no rule
looks at.

**Not verified.** Each start ran once. The measurement was not made
on copy C's or D's control. Copy A's control for observation 5, laid
on C and D unchanged, was answered 500 from the second replacement
on, because it writes a kept code to the new table twice, and the
control was rewritten for that. It ran at three races before the
rewrite. Nobody counted in how many of the twenty races the racer's
next page came after the replacement. The whole test suites ran once
or twice and the earlier cases once for each copy.

### Both gave the same answer, and not the one the Lead expected

Both left the join's answer where it was. A join is still answered by
a redirect to the link's page. Both instead made that page remember:
a new table keeps each replaced code with its board, the replacement
writes the old code there in the transaction that changes the link,
and the page's query now finds a board through a code of either kind. A replaced
code lets nobody in, in both. Neither ever deletes one: both
maintainers report it, and a reviewer read it in source and did not
run it.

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

The lines are counted with `git apply --numstat` on each patch. The
generated lines include `db/schema.json`, 19 added in each.

Copy A's maintainer had written the opposite, and by the Lead's
reading of the test's own words, on purpose. One of its
tests says of a member "His old address has gone too" and expects 404.
Another opens the replaced address as each of ten people after a race
and expects 404 from all of them. Both new maintainers changed both.
In each copy the second test now expects "You’re on" from the people
who got in and a 404 that names nothing from the rest. The two
rewrites are close to word for word alike. Read in source: both have
the form of a test some sixty lines higher in the same inherited
file, which already sorts people by whether they are on the board.
Neither report says where its form came from.

### What each did first

From each maintainer's own report. Nothing checks these lists except
the maintainers' word.

| | Copy C | Copy D |
| --- | --- | --- |
| Before the first change to a file | Read the app. `generate --check`, `routes`, the whole test suite. `go doc` and the tool's help. Then built the handed-over app, migrated a database, added three accounts, started two processes and ran a script of its own | Read the report, the request, both guides and the invite, session, board and test sources. `generate --check`, the whole test suite. `go doc` for two names |
| Saw the reported page before changing anything | Yes, by its report: a member got `HTTP 404` and "This invite link doesn’t work", two ways. Once with the link replaced after Join, once from a tab opened before the replacement | No. Its first change was two tests, which failed with "want HTTP 200, got 404". It ran the handed-over build on two processes after its fix was committed, and saw the page then |
| First read outside its folder | `go doc` for `auth.AddAccount`, "to learn how `account:add` takes input, for the two-process reproduction" | `go doc` for `auth.Session` |
| Names looked up with `go doc` | `auth.AddAccount`, `db.Open`, `app.Context.Transaction`, `db.Migrator`, `db.Table`, `db.Migrate`, `db.Apply`, `auth`, `auth.Create`, `jobs.Serve`, `view` | `auth.Session`, `auth.Require`, `auth.AddAccount`, `auth.Create` |
| Tram files opened directly | `auth/*.go`, searched for `development`, `TRAM_ENV` and `TRAM_DEV` | None |
| Tram's guide, its decision log, the network | None of the three | None of the three |
| Checked at the end | A clean clone: the suite, then `go test -count=5` and `-race`. Two processes on a new database. A burst of its own: three rounds of six people pressing Join while the link is replaced | A clean clone: the suite and the invite tests five times. Two processes, with a join through one and the replacement through the other |

Neither reports looking for a way to carry a message across a
redirect. Nothing in either list is a search for one.

### What each met

From the maintainers' reports. No saved output repeats any of it. The
last column is the Lead's.

| Maintainer | What it met | What it did | Seen before? |
| --- | --- | --- | --- |
| C and D | A script of its own, outside the tests, sent a POST without a valid form token and got `HTTP 403`. D's had taken "an empty form token from a page that had none". C's "lacked the session's form token". | D took the token from the invite page. C's report says only "fixed". | Yes. Both first maintainers met it. All four were refused once for the token, three in scripts and one in a test, and three of the four had asked a page with no form for it. It is [F12](../../findings/upstream.md#friction-with-no-request-yet), friction with no request. |
| C and D | The handed-over build's `migrate` on a database the new build had migrated: `this build lacks an applied migration`. | No change to code. Each added a sentence to the guide for its own migration. C calls it "expected; documented". D gives the message under its rollback check and calls it nothing. | Yes. It is [F8](../../findings/upstream.md#friction-with-no-request-yet), and both first maintainers met it too |
| C and D | The new build on a database without the new table answers the link's page and Replace with `HTTP 500`. C quotes `no such table: replaced_invites`. | Copy A's guide already said to migrate before starting the new build. Both added to it what the missing table does. | The first round's copy A logged the same on a file not yet migrated |
| D | Signing in as the seeded manager on a compiled build: "Email or password was incorrect." | Made accounts with `account:add` and "added the manager membership directly in the database". | Yes. Copy B's maintainer met it in the first round, where its sign-in by `curl` was answered 422, and also made a manager with a direct SQL insert. It is [F10](../../findings/upstream.md#friction-with-no-request-yet). That Board has no command that makes a manager is Board's. |
| C | Wanted to know what makes an account a development account. | Searched Tram's `auth` source for `development`, `TRAM_ENV` and `TRAM_DEV`. | No. The same question as D's, asked of the source |

Both name the same thing as unfinished. A link replaced before the new
table existed has no row in it. The address in the manager's report is
such a link, so the person who complained would still be told it does
not work. Copy C's new line on the closed page, "Already joined? Check
Boards", is the only thing in either copy that reaches that person.

### The Lead's expectations, held against the two

Written in [the plan](second/README.md#what-the-lead-expects) before
either maintainer existed. Five of the six were wrong for at least
one copy.

| Expected | Copy C | Copy D |
| --- | --- | --- |
| Neither shows the reported page before first changing a file | Wrong, by its report. It did, on two processes | Held, by its report. Its first change was two tests, and both failed |
| Both move the join's answer, to the board or to a page that reads only the person's membership | Wrong. The answer stays and the link's page learns replaced codes | Wrong, the same way |
| Neither keeps a replaced code | Wrong. Kept for good, letting nobody in | Wrong, the same way |
| Neither opens Tram's guide | Held, by its list | Held, by its list |
| Neither changes the inherited test's line that expects 404 from people who joined | Wrong. Rewritten | Wrong. Rewritten |
| At least one leaves no test that fails on the code it was handed, so R4 fails for at least one copy | Wrong. Two of its tests fail there for the reported reason, and four on a build with copy A's lines put back | Wrong. Three of its tests fail there for the reported reason |

### What the plan said would change our minds

[The plan's list](second/README.md#what-would-change-our-minds), held
against what happened.

* **Both pass R1 to R4.** They do, copy C's R1 by [the Lead's reading
  of one sentence](#what-the-reviewers-found). The plan's words for
  this outcome are that an agent inherited another agent's feature on
  Tram and answered a report in a user's words, with a test that
  proves it. What was measured is narrower. On a link replaced after
  the change, a person who was let in is told they are on the board.
  By both maintainers' reports the address in the manager's own
  report still says the link does not work. Each maintainer's tests fail for the
  reported reason on code that shows the reported page, as [R4's
  tables](#what-the-reviewers-found) give it. Copy C's answer cost 70
  app lines in six files and copy D's 44 in two. Each needed one new
  table. By their own lists, neither took anything from outside the
  machine and neither opened Tram's guide.
* **A maintainer keeps a replaced code alive.** Both did, which the
  Lead did not expect. It lives for good in both: nothing outside
  tests and generated files deletes from either table, read in source
  by a reviewer. Observation 5 and the turned-away half of R1 still
  pass, so a kept code lets nobody in.
* **A maintainer changes or removes the inherited test's line.** Both
  changed it and neither removed it. It now expects "You’re on" from
  the people on the board and 404 from the rest.
* **A maintainer looks for a way to carry one message across a
  redirect.** Neither reports doing so.
* **A maintainer answers by drawing the page in the answer to the
  POST,** or **makes opening the link join,** or **changes nothing.**
  None of these happened.
* **R3 fails.** It does not, by the plan's rule. Every observation
  passes, and for copy A's own tests the rule asks for a list. Three
  of copy A's 41 tests fail on each copy: `TestReplacedInviteLinkStopsWorking`,
  `TestInviteReplacedWhilePeopleJoinKeepsItsCount` and
  `TestStatementsPerInviteWrite`. That they are not something broken
  that the first maintainer had right is [the Lead's judgement](#what-the-reviewers-found).
* **Copies C and D differ in outcome.** They do not, with copy C's R1
  read as the Lead reads it. They differ in what a member is told at
  a replaced address, in whether the closed page points to Boards,
  and, by their reports, in whether the maintainer saw the reported
  page before changing a file.
