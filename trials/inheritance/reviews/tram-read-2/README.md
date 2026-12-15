# Public Tram read again before the finding, 15 December 2026

[The plan](../../README.md#which-recommendation-follows) says that
public Tram's `main` is read once more before the finding is
written, and that if it already gives what the recommendation asks,
the recommendation is to move the pin. This is that reading. Nothing
here was built or run. Every answer is a reading of public Tram at
`2f377935961d`, its `main` on 15 December 2026, against Board's pin
`7ecde694adb9` and the last revision the Lead had read,
`8c87a98e4cc1`. `main` is 213 commits after the pin and 70 after
that last reading.

**Who.** Six fresh AI coding agents of the second kind, started from
an empty folder by [this script](workflow.txt). Three readers took
one subject each. Each reader's return went to a second agent told
to show it wrong in both directions, to open every file the reader
named and to search again, with other words, wherever the reader
said "nothing". They made 282 tool calls between them in 655
seconds. All six read one anonymous clone of Tram that the Lead had
made, and were told to change nothing in it, fetch nothing and run
nothing.

**What they were given.** The questions as [the script](workflow.txt)
has them, the three revisions, and nothing of this trial: not the
plan, not a copy, not a result, and not what the Lead had read or
hoped to find. One question names this repository, because it asks
which of Tram's decisions link to it. The agents were told not to
open the links.

| Subject | The reader's return | The return of the agent who tried to refute it |
| --- | --- | --- |
| What an app can show for a refused request, counting statements in a test, a sentence across a redirect | [refused-read.txt](refused-read.txt) | [refused-refute.txt](refused-refute.txt) |
| Changing the tables of an app that has data, and going back | [migrations-read.txt](migrations-read.txt) | [migrations-refute.txt](migrations-refute.txt) |
| Two builds on one database, two processes, an order a person sets, generated writes, and Tram's decisions that link here | [versions-read.txt](versions-read.txt) | [versions-refute.txt](versions-refute.txt) |

The returns are as they came, with a last line break added. They
quote Tram's commit subjects and name its commits by short hash.

## What stands after the second agent's check

| Question | On public `main` | The same at the pin |
| --- | --- | --- |
| What a refused request gets | Plain text from one table in `app/http.go`, the nine answers [the first reading](../tram-read/README.md) found, one line lower. Go's own server answers a request that matches no route or uses a method not allowed, and a cross-origin check in front of the router answers with Go's sentence. A panic in an action closes the connection with nothing sent. | Yes. Between the two, only a log line changed and a catch was added inside the worker that refreshes a public stream. |
| A page of the app's own in its place | No hook, option, template or setting. The guide shows, by example only, an action catching the error and sending its own page with `ctx.HTMLStatus`: for a record it refuses, a lost edit and an expired form. Its examples for a row that is not there send plain text. That way does not reach a request that matches no route, a wrong method, the cross-origin refusal, a form or an id the generated router cannot read, or a panic. | Yes. |
| Wrapping the router | The guide wraps the generated router for storage and for polling. No page uses a wrapper to answer a refusal. | Storage, yes. Polling came later. |
| A sentence carried across a redirect | None. The one thing like it is code that `tram generate auth` writes into the app: a cookie for one fixed sentence after a password change. The guide describes that cookie. | Yes. |
| Counting SQL statements in a test | `apptest.NewWithSQLCounts`, with a count for one request and a count across a function. It counts one pool in the test's own process, several routers included, and cannot count a second server process. | No. It came between the pin and the Lead's last reading. |
| What a migration can do to a table with rows | Add a column that is never empty, with zero, false or the empty string. Create a table with enforced references, now more than one. Nothing else: no column that may be empty, no other default, no statement over the rows, no rename or removal, no statement the app writes. | Yes, but for the second reference. |
| A way back | None. The guide says to keep the new tables, try the previous build on a restored copy and start it without its migration command. Those lines are spread over the guide, and no one page gives the person on duty both directions in order. | Yes, in another file. |
| A test that starts from the tables as they were | `apptest.NewDatabaseBefore` and `db.ApplyBefore`, in Tram's decision D204. They build the old tables from the current build's own migrations. The comment says they do not recreate a historical build and that the test inserts old records with SQL. | No. |
| Running a previous build on the new tables | Nothing an app can run. A helper gives an app's two builds one database, and the launcher, the old build and the assertions are the team's. Tram runs earlier builds of its own blog in its own tests. | No helper at all. Tram's own checks, yes. |
| Two processes and an open page | A stream for public pages that polls the database once a second. Nothing for a page that is one person's: that decision of Tram's, D181, is open. | No. |
| An order a person sets | Nothing in the library, the generator or the guide. | Yes. |
| Changing a row from generated code | None. Generated code creates a row, finds one, and lists by id. No change, no change on a condition, no order the app names. | Yes. |
| Tram's decisions that link this repository | Eleven: D144, D145, D157, D164, D179, D181, D184, D187, D204, D208 and D214. Six changed the library or the generator. Five changed only Tram's own blog or tests, and one of those is open. | D204, D208 and D214 were added after the Lead's last reading. D144 and D145 were at the pin. |

## Where a reader was corrected

* **The password notice is in the guide.** The reader on refusals
  said the cookie that carries one sentence after a password change
  is described on no guide page. It is, at both revisions.
* **One Forbidden is not a token.** A stream request whose origin
  does not match is refused with the same 403. The reader had called
  it a token check.
* **A page on counting was missed.** Tram's guide counts statements
  across two routers in one process. The answer to the question
  asked, a second process, is still no.
* **Line numbers in the guide** were wrong in three places in the
  migrations return, with the text quoted right.
* **`db.Apply` skips the check that refuses a column that may be
  empty.** The reader said the check always refuses it. It refuses
  it in `db.Migrate`, which is what a deployment runs.
* **A broadcast is not needed across processes.** The reader on
  versions listed it among what the team still writes. With polling
  it matters only on the same process.
* **Two decisions were at the pin already.** The reader left open
  whether D144 and D145 were. The second agent ran the check.

## Limits

* **Read, not run.** What Go's own server writes was read in Go
  1.26.0's source on this machine, and the copies in the trial were
  built with 1.26.12. The trial's runs saw `404 page not found` and
  `Internal Server Error` from Tram copies, which agrees.
* **Six agents of one kind, and no person.**
* **The questions are the Lead's**, and they name what this trial's
  finding leans on. A question the Lead did not think of is not
  answered here.
* **One clone, shared.** The six read the same clone. Each reported
  its working tree unchanged at the end.
* **Whether a recipe in Tram's own test data counts as given to an
  app** was left open by the second agent on versions.
