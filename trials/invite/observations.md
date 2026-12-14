# What the invitation trial observed

[Plan and what a pass means](README.md) · [Request](request.md) · [Set-up](setup.txt) · [Handoff](../../NEXT.md)

Linux amd64, Go 1.26.12, Tram `7ecde694adb9`, SQLite. 14 December 2026,
in the Lead's container. Nobody outside the Lead's session has repeated
any of it.

**Not finished.** This page has what the two maintainers built and
read. The judging program's results are not in. Until they are,
nothing here says whether either copy passes anything.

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
| A and B | A needed a CSRF token for a POST and looked for it on a page that has no form. A's test failed with `missing hidden _csrf input`. B's `curl` got 403. | Each took the token from a page that has a form. | No. Two maintainers in one trial. |
| A and B | The handed-over build's `migrate` on a file the new build had migrated: `this build lacks an applied migration`. | Nothing. Both wrote it in the guide. | Yes. One maintainer of the quiet trial reported it, as [F8](../../findings/upstream.md#friction-with-no-request-yet). |
| A | `go tool tram db:migrate --help` exited 2 after printing its help. | Ran the command without the flag. | No |
| A | The new build on a file not yet migrated logged `controller error on "GET /boards": HTTP 500`. | No change. Its guide says to migrate first. | Expected |

## What the judging program saw

Not in yet.
