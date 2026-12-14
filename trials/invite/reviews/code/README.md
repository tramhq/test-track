# The code review of the invite link in Board

[The trial](../../README.md) · [Finding 004](../../../../findings/004-invite-link.md) · [Board's guide](../../../../board/PINS.md) · [Handoff](../../../../NEXT.md)

Board took copy B's invite link at `aca152e`, exactly as the trial
left it. The trial's reviewers had judged what the copy does and never
its code. Two agents then read the code and ran it. Neither got past
the limit or the permissions. They found two faults a manager would
meet, six smaller ones and places where the guide and the code
disagree. This page has what the Lead decided for each point, written
before any of it was built, and then what was done.

## Who reviewed and what each was given

Two AI coding agents, started by the Lead on 14 December 2026 from an
empty folder, each with a brief, a fresh clone from the remote at
`aca152e` and the feature as one diff against `c53c960`. Neither saw
how the copy was built or judged. [The script that started them](workflow.txt)
has both briefs.

| Return | Who | Did |
| --- | --- | --- |
| [read.txt](read.txt) | A blind reviewer of the first kind | Read the app code of the invite link, wrote tests of its own against it, and broke the code 27 ways to see which breaks the suite notices |
| [run.txt](run.txt) | An agent of the second kind | Ran two server processes on one database and tried the link as a manager, a member, a stranger and a signed-out visitor, with a migration from the build before |

## What the Lead decided

Decided on 14 December 2026, before the fixes were built.

1. **The link's field leaves the form.** Pressing Enter in the
   read-only field replaced the link with one for a single person. The
   field and the count are shown outside any form. The form that
   replaces a link starts from the link's current number.
2. **A link lets each person in once.** The request says the link
   stops "once the number of people I chose have joined". Copy B
   counted joins, so a person the manager removed could come back
   through the same link and take a second place. Board now remembers
   who has used a link. Someone who joined through it and was removed
   is refused by that link. A new link lets them in again, which is
   the manager's choice to make. A person removed who never used the
   link can still join with it, as the guide's own example does.
3. **A form says which link its page showed.** A page opened before a
   link existed, or before another manager replaced it, no longer
   replaces what is there now. It is answered with the Boards page and
   a sentence, as the app answers a stale title.
4. **A build ahead of its database is documented, not softened.**
   Without the migration the Boards page answers 500. The guide will
   say so and give the order. Code that works around a missing table
   would stay in the app for a state the order of deployment prevents.
5. **The tests get an account that manages one board only**, and a
   test for each break the suite missed that a test can see: a manager
   of one board changing another's link, a member's page showing a
   link, one person joining through two processes at once, a join
   that tells no open tab, and the return cookie's settings. Two
   breaks stay unseen and the page will say why: a link made from the
   clock, and the page's script removed.
6. **The guide is corrected where it disagrees with the code**, point
   by point from the reviewer's list, and gains what the feature added
   to the signals and to the statements each write runs.
7. **The link stays stored as it is sent.** The manager's page shows
   it on every load, so the app has to be able to read it. The guide
   will say a backup of the database holds working links.
8. **Signing out clears the return to a link.** The cookie that
   carries a link through sign-in outlived the session that set it.
9. **No way to switch a link off is built.** The request did not ask
   for one. The guide will say so, and it becomes an open question in
   the handoff.
10. **The comment on the limit says what holds it where.** It asked
    for a transaction that reserves the writer, which Tram does on
    SQLite only.
11. **Join with an ended session goes to sign-in and comes back.** It
    answered with a bare "Unauthorized" and lost the link.
12. **The page for a link that does not work says where a member
    finds the board.** A replaced link is gone, so Board cannot know
    which board it was for and cannot tell a member "you're on it".
    This answers the handoff's open question 11.
13. **A number of people out of range comes back on the Boards
    page**, not as a line of plain text.
14. **Four things stay as they are and the guide says so.** Wrong
    codes are neither slowed nor logged, and a code has about 130 bits.
    The manager's Boards page does not update by itself. Removing
    someone does not give a place back. A build from before the links
    answers a link with a bare 404, and there is no command that takes
    the migration back.

## The first build stopped half way

The agent that was building these decisions was stopped by a usage
limit on 14 December 2026, after about a quarter of an hour of work
and before it returned anything. [The script that started it](fix-workflow.txt)
has its brief. What it had changed under `board/` by then is saved as
[fix-partial.patch](fix-partial.patch), against `9d05eb5`: 17 files,
with a migration for who has used a link. Nobody has run or read that
patch. It is kept so the work is not lost, and a second builder may
start from it or from nothing.

## The second build returned

A second agent, of the second kind, was given the same decisions and
told where the first one's unfinished changes were. [The script that started it](fix-workflow-2.txt)
has its brief and [its return](fix.txt) is saved as returned. It kept
nearly all of the first agent's work after reading it, changed five
things in it, and added four tests that run two processes, the
statements of each write and every change to the guide. Its return
lists each test with the lines of its failure when the fix is taken
out.

The Lead applied its patch on this branch at `21d9f9a` and ran, from
`board/`, `go tool tram generate --check`, `go vet ./...` and
`go tool tram test`. Each ended with status 0. The Lead ran nothing
else and has not read the code line by line. No reviewer has seen it.

The return's fifth part says where Tram made a fix harder. Five
things, each with a file and line in Tram's source at the pin, none
yet checked by a second reader:

* A route that takes a form answers a body it cannot read with a
  plain 400 before the app's code runs.
* `FormInt64` gives one error for a repeated field, an upload, a blank
  and a word, and the app cannot tell them apart.
* A visitor with no session is turned away before the form's token is
  checked.
* A migration can make tables, columns and indexes and cannot run SQL
  or move rows, and nothing applies migrations up to a chosen one. A
  test of an upgrade has to fake the earlier database.
* What holds the limit depends on the database. A transaction takes
  the writer first on SQLite alone.

## Each point

The numbers and weights are the reviewers'. R is [read.txt](read.txt)
and U is [run.txt](run.txt). "Built, not reviewed" means the second
build holds it and no reviewer has read that build.

| Point | Weight | Decision | Done |
| --- | --- | --- | --- |
| R1 | MEDIUM | 1 | Built, not reviewed |
| R2 | MEDIUM | 2 | Built, not reviewed |
| R3 | LOW | 3 | Built, not reviewed |
| R4 | LOW | 4 | Built, not reviewed |
| R5 | LOW | 5 | Built, not reviewed |
| R6 a to g | NOTE | 6 | Built, not reviewed |
| R7 | NOTE | 7 | Built, not reviewed |
| R8 | NOTE | 8. The cookie is still set for a well-formed code that names no link. After sign-in that visitor lands on the page that says the link does not work, which is the true answer. | Built, not reviewed |
| R9 | NOTE | 9 | Built, not reviewed |
| R10 | NOTE | Kept. Opening a link changes nothing and joining takes the button, because a page that joins on opening would join for anything that fetches it. The guide says so. | Nothing to do |
| R11 to R16 | NOTE, no defect found | Read. Nothing to answer. | Nothing to do |
| R17 | NOTE | 10 | Built, not reviewed |
| R18 | NOTE | 11 | Built, not reviewed |
| The breaks, 9 of 27 unnoticed | | 5 | Built, not reviewed |
| U1 | LOW | 12 | Built, not reviewed |
| U2 | LOW | 11 | Built, not reviewed |
| U3 | LOW | 13 | Built, not reviewed |
| U4 | NOTE | See R8. | Nothing to do |
| U5 | NOTE | 14 | Built, not reviewed |
| U6 | NOTE | 14 | Built, not reviewed |
| U7 | NOTE | 14, and decision 2 keeps the removed person out. | Built, not reviewed |
| U8 | NOTE | 14 | Built, not reviewed |
