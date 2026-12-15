# Part 1: what Board's team already maintains

[The plan](README.md#part-1-what-boards-team-already-maintains) · [Reader A's list](part-1/reader-a.json) · [Reader B's list](part-1/reader-b.json) · [The matcher's return](part-1/match.txt) · [The test of the plan's rule](part-1/rule.txt) · [The script and all four briefs](part-1-workflow.txt)

Status on 14 December 2026: read, matched and written up. Nothing here
was built or run. It is a reading of Board's source and history and of
Tram's source at the pin.

**Since then.** The branch `board/invite` was merged into `main` as
pull request 11 at 22:42 UTC on 14 December 2026, 24 minutes after
this page was last written. Where the page says that pull request is
still open, or that the branch's rows wait for a merge, it speaks of
the time it was written. The page was not read again against `main`
after the merge.

Two AI coding agents of the second kind each read Board on `main` and
on the branch `board/invite` and listed every mechanism the app's
team wrote and now has to keep working: code that is not the
product's rule itself and that the next change has to carry along.
Neither saw the other's list. A third matched the two lists against
the source, removed what was not a mechanism, corrected line ranges
and commits, and judged again what Tram at the pin offers for each.
Where one reader split finer than the other, the coarser split was
used, as the plan says.

## What came out

* **53 mechanisms** stood after the matching: 42 on `main` and 11 that
  exist only on `board/invite`, whose pull request is still open.
* **Both readers named 49 of the 53**, which is 0.92. The plan calls
  the list unreliable under three in four. On `main` alone it is 39
  of 42. The four that one reader missed are small: 6, 9, 19 and 27
  lines.
* **On `main` the 42 take about 2,200 lines** by the matcher's count,
  which adds the two readers' places together. A few rows share
  lines, so the true total is a little lower.

| On `main`, by what Tram at the pin offers | Mechanisms | Lines |
| --- | --- | --- |
| Tram offers it | 2 | 25 |
| Tram offers part of it | 17 | 1,032 |
| Tram does not offer it | 23 | 1,158 |

| On `main`, by the request that brought it | Mechanisms | Lines |
| --- | --- | --- |
| Personal pins, the first request | 12 | 451 |
| Titles that stay current, the second | 11 | 281 |
| A list that stays current across two processes, the third | 19 | 1,483 |

Two thirds of the lines came with the third request, and the three
largest rows on `main` are test machinery it needed: two
server processes in one test, a budget of statements per write, and
the counter that budget reads. Together they are 811 lines, and Tram
at the pin gives a test one app in one process and no count of
statements.

Both of the two rows Tram fully offers are sentences in Board's guide
that repeat Tram's own on stopping, backing up and going back.

## What the plan's rule reads here

[The rule](README.md#which-recommendation-follows) comes to this list
in two cases. The first is when no Tram copy fails anything in
Part 2. The second is when what fails across versions fails only in
arm A, and the rule then asks which rows the failing code touched.
In the first case it asks for the mechanism "written out in more than
one place or that two or more later requests had to change", and
among those the one with the most such changes.

* 24 of the 42 on `main` are written out in more than one place.
* None was changed by two later requests. `main` has had three
  requests, so few could have been.
* Five of the 24 were changed by one later request, each by the
  request about titles: the stale-form guard with its conflict page
  (64 lines), the permission checked inside the write (60), access
  through the membership join (33), required single-line text (21)
  and one value per text field (8).

So the rule as it stood names five mechanisms and not one. [The test
of the rule](part-1/rule.txt) found the same hole with made-up lists.
The plan now says what a tie gives. The Lead's reading of the five:
four sit on the path of a write that Board put together by hand,
because what Tram generates creates a row and a change to a row under
a condition is the app's to write. The fifth is the join that decides
who may read a card.

## The mechanisms

Sorted by lines. "Brought for" is the request whose commit first
held it. "Changed by" lists later requests that had to change it, and
"Pin move" is a move of Tram's pin, which no user asked for. The
places, line ranges and commits for each row are in
[the matcher's return](part-1/match.txt), part B.

| Mechanism | What it does | Named by | On | Lines | Brought for | Changed by | In more than one place | Tram at the pin |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Invite test helpers | Helpers read sections, forms and counts out of pages, add fixture accounts and a sole manager, fire concurrent Joins through two processes, and build the pre-invite_uses schema | both | `board/invite` | 419 | Invite | none | yes | offers part |
| Two server processes in one test | Two DB handles and routers on one SQLite file, real listeners, cookie-jar browsers that scrape the form token, WebSocket tabs and a simulated tab | both | `main` | 394 | Quiet | none | yes | offers part |
| Statement budget per write | Tests count the statements of each write and of a quiet stream, and fail when a count leaves its budget | both | `main` | 274 | Quiet | none | yes | does not offer it |
| SQL statement counter | A driver wrapper opens the SQLite file with db.Open's settings and reports every statement; a classifier names the ones that matter | both | `main` | 143 | Quiet | Pin move | yes | does not offer it |
| One reader per process while tabs are open | Open streams pass a turn so one of them reads new signals every 2 s for the whole process, and nothing runs with no stream open | both | `main` | 139 | Quiet | none | no | does not offer it |
| Capped, once-per-person redemption | One transaction reads the link, raises the count only while below the limit, records the use and adds the membership; unique indexes are a second guard | both | `board/invite` | 133 | Invite | none | yes | offers part |
| Local demo seeding | A command refuses a set DATABASE_URL or a used database, adds two dev accounts and three boards in one transaction, and prints random passwords | both | `main` | 119 | Pins | none | yes | offers part |
| Signal outbox table | One numbered row per affected account (MAX(seq)+1) so other processes can read what changed after a number | both | `main` | 92 | Quiet | Pin move | yes | does not offer it |
| Content-free signal per account over a stream | A WebSocket on /pin-version sends a fixed empty update on connect and after each signal to the account's topic; the page then reads under its own session | both | `main` | 78 | Quiet | none | no | offers part |
| High-water mark that starts over | The relay passes on only rows above the highest number it has seen, starts from the newest when the first stream joins, and after 30 empty reads resets to 0 if the numbering went back | both | `main` | 66 | Quiet | none | yes | does not offer it |
| Stale-form guard with a conflict review | The form carries what it showed; the write matches it; on zero rows the action rereads and answers 409 with the saved title beside the draft | both | `main` | 64 | Pins | Titles | yes | does not offer it |
| Check, confirm, then swap in place | Fetches its own URL, rereads the version, and replaces the list only if both agree | both | `main` | 63 | Titles | Quiet | no | offers part |
| Permission checked inside the write | Each write carries its permission test in WHERE/EXISTS, so a forbidden or stale write changes nothing and returns 404 | both | `main` | 60 | Pins | Titles | yes | offers part |
| Signal after commit without failing the request | After commit it saves a signal and broadcasts locally; if the save fails it logs and still finds and tells local tabs | both | `main` | 60 | Quiet | none | yes | offers part |
| Return to the link after sign-in | A signed-out visitor's code waits one hour in an HttpOnly cookie scoped to the sign-in page, is used once after sign-in, and is cleared on sign-out | both | `board/invite` | 60 | Invite | none | yes | does not offer it |
| A dead link reveals nothing | An unknown, replaced, full or used link and a non-manager's form get 404 without the board name; a member sees the name | both | `board/invite` | 57 | Invite | none | no | offers part |
| Guide: invite operations | Tells the operator to add accounts with account:add, migrate first, restore the backup to go back, replace a link after removing a pre-upgrade joiner, and keep backups private | both | `board/invite` | 53 | Invite | none | no | offers part |
| Replace a secret link to revoke it | Saving upserts the board's one row with a new code and a zero count, only if the page's shown code still matches | both | `board/invite` | 52 | Invite | none | no | does not offer it |
| Refused form re-shown in place, with an anchor | A refused invite form re-renders Boards with 422 or 409 and a sentence at that board's form; a success redirects to #board-ID | both | `board/invite` | 50 | Invite | none | yes | offers part |
| Timed version check | A bounded uncached read of the version (no-store, manual redirect, 15 s) every 3 s without a live socket and every 60 s with one; replaces a socket that stayed silent | both | `main` | 47 | Titles | Quiet | no | does not offer it |
| Reconnect with growing wait and jitter | Waits 250 ms doubling to 8 s plus a random part up to as much again, and resets after 8 s connected | both | `main` | 44 | Quiet | none | yes | offers part |
| Test timing and log hooks | Test-only code shortens the relay period, slows one relay, captures log lines and makes signal saves fail with a trigger | both | `main` | 43 | Quiet | none | no | does not offer it |
| Nested records from one joined query | One LEFT JOIN returns boards with their members; a loop groups the rows | both | `main` | 41 | Pins | Invite | no | does not offer it |
| Hang up when hidden, catch up on return | A hidden tab closes its socket and stops checking; return or online reconnects and owes one check; offline checks at once | both | `main` | 37 | Titles | Quiet | no | offers part |
| End a stream with its session | Each signal rechecks the session and closes the stream if it changed; sign-in, sign-out and reset signal the old account | both | `main` | 34 | Quiet | none | yes | does not offer it |
| Access through the membership join | Every card read joins cards to boards to the reader's membership, so a pin never grants access | both | `main` | 33 | Pins | Titles | yes | does not offer it |
| Guide: try it on a fresh copy | PINS.md: clean copy, unset DB variables, generate --check, test, migrate, demo, dev; buildvcs workaround; fresh copy to start over | both | `main` | 32 | Pins | none | no | offers part |
| A closed tab is not an error | A check, handshake or stream whose request was canceled returns nil instead of an error Tram would log as 500 | both | `main` | 30 | Quiet | none | yes | does not offer it |
| Opening a link changes nothing | GET shows a Join button; only the POST joins | both | `board/invite` | 29 | Invite | none | no | offers part |
| Idempotent save with a follow-up read | ON CONFLICT DO NOTHING on a unique index; a zero-row result is followed by a read that tells an allowed retry from a forbidden card | both | `main` | 27 | Pins | none | yes | offers part |
| Two-person test setup and form builders | Sign two browsers into one test app on the demo data; build pin, move and rename forms | reader A | `main` | 27 | Pins | Titles | no | offers part |
| Log failures once, without private data | Failure logs carry no error text; a failing relay logs once until a read works | both | `main` | 22 | Quiet | none | yes | offers part |
| Separate version-check address | GET /pin-version returns the version as text, so an older build answers 404 instead of a page | both | `main` | 22 | Titles | Quiet | no | does not offer it |
| Pause around the page's own submit | A submit stops checks and the socket; if the page stays, watching resumes after 3 s; pagehide stops all | both | `main` | 21 | Titles | Quiet | no | does not offer it |
| Required, single-line text | A shared helper refuses blank text; rename reruns Validate and ValidateText; the title is trimmed and refused with line breaks | both | `main` | 21 | Pins | Titles | yes | offers part |
| Session-bound list version | An HMAC of the visible list fields keyed by the session's form token | both | `main` | 20 | Titles | Quiet | no | does not offer it |
| Keep focus through a swap | Notes the focused element and its bounds, refocuses the same id without scrolling, and scrolls into view only if it was visible | both | `main` | 19 | Titles | none | no | offers part |
| Coalesce overlapping checks | One check at a time; a request during a check sets a flag for one more | both | `main` | 19 | Titles | Quiet | no | does not offer it |
| Read only the columns the page needs | Lists select a small struct; the move menu scans its own two columns | reader A | `main` | 19 | Titles | none | yes | does not offer it |
| Whole address ready to copy | A script turns the path in the link field into a full URL and selects it on focus | both | `board/invite` | 17 | Invite | none | no | does not offer it |
| Guide: stop, back up, migrate | Stop servers, back up tram.sqlite3, migrate, check db:status; a server without the table works by timer | both | `main` | 16 | Quiet | none | yes | offers it |
| Unguessable link code with a shape check | crypto/rand Text code; a 26-char base32 check before any query | both | `board/invite` | 14 | Invite | none | yes | does not offer it |
| Refresh a page that Back restores | A persisted pagehide blanks the title and content; a persisted pageshow reloads | both | `main` | 13 | Pins | none | no | offers part |
| Guide: keep signal rows, restart after restore | Do not delete pin_signals rows; restart every process after deleting rows or restoring | both | `main` | 13 | Quiet | none | yes | does not offer it |
| Skip own process's signals | Each process takes a random id, saves it with its signals, and its relay skips those rows | both | `main` | 12 | Quiet | none | no | does not offer it |
| Detect an older server build | A 404 from the check address makes the page fetch itself and reload only if it gets the older page | both | `main` | 9 | Titles | none | no | does not offer it |
| Guide: roll back without migrate | The older build serves a migrated database; skip its migrate, which exits 1 | both | `main` | 9 | Quiet | none | yes | offers it |
| Form starts from the current value | The invite form's number starts at the current limit, or 1 | reader A | `board/invite` | 9 | Invite | none | no | does not offer it |
| One value per text field | Refuses a repeated value or a file part with 400 before the field is used | both | `main` | 8 | Pins | Titles | yes | offers part |
| Guide: proxy and database limits | Pass WebSocket upgrades and Host with its port; check numbering before several processes on PostgreSQL | both | `main` | 8 | Quiet | none | yes | offers part |
| Closed generated create | A Validate that always fails stops the generated Create; one hand-written function writes | both | `main` | 6 | Quiet | none | yes | does not offer it |
| Signed-out visitor sent to sign-in | A page GET with no session redirects to sign-in instead of 401 | reader A | `main` | 6 | Pins | none | yes | does not offer it |
| Reload when a background read finds the session gone | A 401 or opaque redirect shows "Refreshing…" and reloads | both | `main` | 5 | Titles | none | no | does not offer it |

## Where Board's own code goes around what Tram gives

Each row is a place where Tram generates or ships something for the
job and Board wrote its own instead. The reasons, as far as a comment
or a commit gives one, are in [the matcher's return](part-1/match.txt),
part C.

| Feature | Where | What Tram gives there | What the app wrote instead | Named by |
| --- | --- | --- | --- | --- |
| personal pins | `visible_cards.go 18-51` | Generated All/Last/Find (card_gen.go, pin_gen.go); README 931 | Joined list and open queries | both |
| personal pins | `visible_cards.go 70-91` | Generated card.Pins().Create (pin_gen.go 34) | INSERT…SELECT with the access join and ON CONFLICT; a guarded DELETE | both |
| personal pins | `board_access.go 18-45` | Generated Boards().All, Memberships().All | One joined query folded into nested records | both |
| personal pins (move menu) | `board_access.go 64-75` | Generated row reader (scanBoard then; readBoardProjection now, board_gen.go 25-31) | Its own two-column scan | both |
| personal pins | `cards.go 24-26; boards.go 18-20` | auth.Require gives Unauthorized, answered 401 | A redirect to sign-in | reader A |
| personal pins, titles | `config/routes.go 8-13; boards.go 38-44; cards.go 66-78` | Permit binding into a params struct | Form: true without Permit; ctx.Form() and its own one-value checks | both |
| personal pins (Back) | `navigation.html 8-20` | NoStore (auth/session.go 29); pageshow for &lt;tram-stream&gt; only | Page-wide blank on pagehide and reload on pageshow | both |
| titles | `visible_cards.go 53-68 (56-58)` | Validate runs only from generated Create; no generated update | A conditional UPDATE that calls CardParams.Validate itself | both |
| titles | `personal_pins.go 18-26` | data-tram-versioned numeric revision for stream lists | An HMAC keyed by the session token | reader A |
| quiet list | `watch_pins.html 1-210 (111-168)` | &lt;tram-stream&gt;: socket, backoff, Turbo rendering (streams.js 7-68) | Its own WebSocket client, backoff, polling, swap and focus | both |
| quiet list | `controllers/pin_signals.go 17-18, 41-58` | StreamUpdates sends rendered updates for a target | An empty update aimed at "pins-changed", which no page has; a session check per snapshot | both |
| quiet list | `pin_relay.go 1-167` | Broadcast to one router, from a request | A signal table and a relay that rebroadcasts in each process | both |
| quiet list | `models/pin_signals.go 14-34` | Generated PinSignals().Create (pin_signal_gen.go 35) | Validate that always refuses; upsert numbered MAX(seq)+1 | both |
| quiet list | `personal_pins.go 50-58; controllers/pin_signals.go 60-70` | The router logs any error as "controller error … HTTP 500" (app/http.go 315-316) | ended() returns nil once the request is canceled | both |
| quiet list | `password_resets.go 26-31` | auth.ResetPassword returns only an error | A wrapper on the mail builder that records the account id | reader A |
| quiet list | `sessions.go 24-28, 36-37; sign_outs.go 11-15, 19-20` | Seeded controllers calling SignIn/SignOut | Look up the session first, then signal it | reader A |
| quiet list (tests) | `internal/sqlcount/sqlcount.go 15-38` | db.Open with no statement hook | Reopens through a counting connector with a copied settings string | both |
| quiet list (tests) | `pin_signals_test.go 105-230; statements_per_write_test.go 146-176` | apptest.New: one app in one process | db.Apply, setup.Systems, two routers, httptest servers | both |
| personal pins | `cmd/demo/main.go 23-49` | account:add; apptest fixtures | A seed command with db.Open, a transaction and app.NewTx | reader A |
| invite link | `models/invitations.go 27-37, 53-77, 141-171` | Generated Invitations/InviteUses/Memberships Create | Validate that refuses; hand-written upsert, UPDATE and two INSERTs in one transaction | both |
| invite link | `controllers/invitations.go 34-41` | FormInt64 error answered "Invalid form" 400 | Any FormInt64 error becomes the 422 Boards page | both |
| invite link | `controllers/invitations.go 44-47, 59-72` | db.Invalid as plain-text 422 | inviteNotice re-renders Boards with a sentence | reader A |
| invite link | `sessions.go 38; controllers/invitations.go 162-174` | The seeded sign-in redirects to "/" | afterSignIn redirects back to the link once | reader A |
| invite link | `config/routes.go 12-14` on the branch | A route named after its table | invite_links (Segment invite-link), invites (Path /join/{token}), joins | reader A |
| invite link | `boards.html 38-44` | routes.InvitePath gives a path | A script that builds the absolute URL | reader B |
| invite link (tests) | `invitations_live_test.go 220-230` | db.Apply applies every registered migration | Pre-inserts the newer version into tram_migrations, then removes it | reader A |

## What the matcher changed

It removed four of reader A's entries as rules of the product or
copies of Tram's own text, merged 17 entries into coarser rows, and
corrected the commit that brought a mechanism in five rows, three
against reader B and two against reader A. It changed one reader's
reading of what Tram offers in seven rows. Part E of its return lists each.

## Limits

* Nothing was run. Every sentence about what code does is from
  reading it.
* The line counts are one agent's, taken from the two readers' places
  added together.
* "Tram at the pin" is a judgement made by reading Tram's README and
  source. The matcher changed one reader's reading in seven rows.
* The requests are taken from commit subjects. Two commits name none.
* The 11 rows on `board/invite` describe code under review. They are
  reported and decide nothing until that branch is merged.
* What Tram's `main` has added since the pin was not checked by the
  matcher.
