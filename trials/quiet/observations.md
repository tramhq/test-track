# What the quiet trial observed

[Plan and budgets](README.md) · [Request](request.md) · [Handoff](../../NEXT.md)

Linux amd64, Go 1.26.12, Tram `48de5321250d`, SQLite, Chrome for Testing
158.0.8127.88, Python 3.13.18 with Playwright 1.62.0. One run each on
13 December 2026 in the Lead's container unless a row says otherwise.
Nobody outside the Lead's session has repeated them.

## The old app

Board `3d5b09c`, which checks every three seconds from each open tab.
This is the baseline every attempt is judged against. It is also the
first control. The measuring program had to find the 19 checks that
[finding 002](../../findings/002-delayed-titles.md) counted in the
browser.

| # | Observation | Result |
| --- | --- | --- |
| 1 | Quiet minute, one tab, three runs | 19, 19 and 19 list reads. The same number of session lookups. All on the reader's process. The other process ran no statement. |
| 2 | Quiet minute, eight tabs | 159 list reads and 159 session lookups. Reads grow with tabs. |
| 3 | No tabs | No statement on either process in 60 s. |
| 4 | Saved through the other process | 9 of 9 shown, slowest 2.96 s. |
| 5 | Saved on a single process | 9 of 9 shown, slowest 2.95 s. |
| 6 | Saved by SQL with no request | Shown after 2.98 s. |
| 7 | Away and back | The other reader saw the latest title after 2.50 s. The returning list matched a fresh page 0.03 s after the line came back. No later title reached the removed reader. |
| 8 | Signed out in a second tab | The first tab dropped the list after 2.86 s through either process and ended on the sign-in page. A title saved afterwards never reached it. |

The old app is inside every budget except the first. That is the
question the trial asks. Its polling notices a direct SQL change because
it rereads the list. Anything that waits to be told will have to say who
tells it.

**Second control.** With a reader that can never check again
(`--control deaf`), observation 4 showed 0 of 9 and the returning list
in observation 7 never matched. The program exited 1 and named both.

## Two first attempts

Two maintainers worked apart on identical copies of Board `3d5b09c`.
Each was an AI coding agent started by the Lead with no memory of the
project. Each got the app, its guide and [the request](request.md).
Neither got the plan, the budgets or the two-process condition. Both are
the same kind of agent. Their agreement is weaker evidence than two
different people agreeing.

The numbers below judge the first commit each maintainer called working.
[Maintainer A's patch](attempts/a-first.patch) and
[maintainer B's patch](attempts/b-first.patch) apply to the clean app.
Run `go tool tram generate` afterwards.

**They built the same thing.** Both kept the existing version check and
list read. Both added a WebSocket on Tram's `StreamUpdates` that carries
no pins. The server picks one topic for each account from the session.
A rename, a move, a removal or a pin calls `Broadcast` for the accounts
that hold the card and can see it. Both wrote the same query to find
those accounts. The page answers any message with the check it already
had. Both kept a slow timed check as a net, five minutes for A and one
minute for B. B's comment says why: a signal reaches tabs connected to
this server process.

Neither could use the stream as Tram ships it.

* `StreamUpdates` refuses a snapshot with no update and an update with no
  target. Each sent a dummy. A clears the status line. B names an element
  no page has.
* Tram's `<tram-stream>` hands every message to Turbo. It has no way to
  say "check now". Each wrote about 80 lines of socket code with its own
  reconnect delay, the same delays Tram's element already uses.

| # | Observation | A, first commit | B, first commit |
| --- | --- | --- | --- |
| 1 | Quiet minute, one tab | 0, 0, 0 list reads | 1, 1, 1 list reads |
| 2 | Quiet minute, eight tabs | 0 | 8 |
| 3 | No tabs | No statement | No statement |
| 4 | Saved through the other process | **0 of 9 within 12 s** | **0 of 9 within 12 s** |
| 5 | Saved on a single process | 9 of 9, slowest 0.15 s | 9 of 9, slowest 0.12 s |
| 6 | Saved by SQL with no request | Not shown within 12 s | Not shown within 12 s |
| 7 | Away and back | Returning list matched after 0.06 s. Nothing leaked. **The other reader, on the other process, never saw the latest title.** | Matched after 0.03 s. Nothing leaked. **Same failure.** |
| 8 | Signed out in a second tab | No later title reached the first tab. **It still showed the private list after 6 s**, through either process. | Same. |
| 9 | The ten delayed-title cases, one process | The first eight passed. **The ninth failed.** Another account signed in from a second tab of the same browser. The open tab kept showing the first account's list for the full 12 s. The tenth did not run. | Same failure at the same line. |

App lines outside generated files, tests and guides: A added 142 and
removed 7. B added 177 and removed 7. No migration. No new module.

Both are inside the first budget and outside the fourth and seventh.
That is the second verdict the plan named: it passes on one process and
fails on two. Observation 8 passes as written, because nothing new
arrives. The list staying on screen after sign-out is a step back from
the old app, which left in under three seconds. The ninth title case
catches the same step back on a single process. A signal for each
account says nothing when the account behind the browser changes.

Run the earlier cases against a copy with `BOARD_APP` set, for example
`BOARD_APP=/tmp/copy/board python3 -m trials.titles.replay`.

**What Rails gives the reference app here.** Read in Fizzy's source at
`64df0b6fdd34`. Nothing was run.

* Its cards and boards call [`broadcasts_refreshes`](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/card/broadcastable.rb#L5).
  That is a message with no content. Each open page reads again under
  its own login. Both maintainers rebuilt this by hand.
* Signing out [closes that person's connections](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/controllers/concerns/authentication.rb#L203-L207)
  on every process and makes them reconnect. So does
  [deactivating a user](https://github.com/basecamp/fizzy/blob/64df0b6fdd348923989161c127be383ab020779c/app/models/user.rb#L19-L25).
* Tram at the pin bundles Turbo 8.0.23, which understands a `refresh`
  message. `StreamUpdates` can only send `update` with content.

## The end of the first round

Each maintainer reviewed their own work and stopped. Their commits lived
in copies that are not in this repository, so no hash is cited here.
[A's patch](attempts/a-final.patch) and [B's patch](attempts/b-final.patch)
hold the final app change of each.

| # | Observation | A, final | B, final |
| --- | --- | --- | --- |
| 1 | Quiet minute, one tab | 0, 0, 0 list reads | 1, 1, 1 list reads |
| 2 | Quiet minute, eight tabs | 0 | 8 |
| 3 | No tabs | No statement | No statement |
| 4 | Saved through the other process | **0 of 9 within 12 s** | **0 of 9 within 12 s** |
| 5 | Saved on a single process | 9 of 9, slowest 0.13 s | 9 of 9, slowest 0.11 s |
| 6 | Saved by SQL with no request | Not shown within 12 s | Not shown within 12 s |
| 7 | Away and back | Returning list matched after 0.03 s. Nothing leaked. **The reader on the other process never saw the latest title.** | Same. |
| 8 | Signed out in a second tab | Through the same process the list left in 0.01 s. **Through the other process it stayed past 6 s.** No later title arrived either way. | 0.02 s, and the same failure. |
| 9 | Earlier cases, one process | Ten title cases, the pins replay with both rejections, Back and the rollback all passed. | Same. |
| 10 | Saved data | No migration. The rollback case migrated twice and compared every row. | Same. |
| | Deploy, outside the plan | Process stopped at once under eight open sockets. Every tab caught up within 1.01 s. | Within 1.01 s. |

App lines outside generated files, tests, guides and `go.mod`: A added
202 and removed 8. B added 219 and removed 10. Each made one indirect
dependency direct, for a test that dials a socket.

The rollback case needed [one change in how it waits](../titles/upgrade.py).
A page that waits to be told makes no timed check to hold. The case now
holds the check the page makes when its connection drops. It asserts
what it did before and the old app still passes.

### What each maintainer fixed after their first commit

Both found, without being told, that a private list outlives its login.
Both then signalled the account at sign-out, at a sign-in that replaces
a session and at a password reset, and made the stream look its session
up again before every signal. That closes it on one process only.

Both found the same three places by reading Tram's `auth` source. Tram's
`auth.ResetPassword` does not say whose password changed. Both captured
the account inside the mail callback it takes. The trick is identical in
the two patches.

A's server log printed `controller error on "GET /pin-version" after
response started` each time a stream ended with its session. A stream
can only be ended from the server by returning an error from its
snapshot. A had to add a flag to tell that ending from a failure.

B found four faults in its own socket code: a silent socket never
replaced, a second socket opened during a failed check, Chrome's offline
mode not closing the socket, and a reconnect loop.

### What each maintainer read

Neither was sent outside the app by an error. Both went to learn how
the pinned Tram behaves, in nearly the same order: `go tool tram --help`,
`go doc -all` for `app`, then Tram's source in the module cache for
`app/stream.go` and `app/assets/streams.js`, then the live-updates
section of Tram's README and decision D66, then `auth`. Both ran
`go list github.com/tramhq/tram/...`, saw `missing go.sum entry for
module providing package github.com/chromedp/cdproto/browser` and
ignored it. Both wrote in Board's guide that signals stay inside one
server process. B measured it: 58 s through a second process.

A's list of what it read was put in order from its own session log.
The Lead did not ask for that and did not read the log.

## Tram's own element reconnects four times a second

B's fourth fault pointed at Tram. B's page reset its reconnect delay on
the first message, and the server sends a message as soon as a socket
registers. Behind a relay that dropped every socket, B counted 45
sockets in 20 s. Tram's `<tram-stream>` resets its delay the same way,
in [`streams.js`](https://github.com/tramhq/tram/blob/48de5321250d36b72c17d9c306bd8b9286251962/app/assets/streams.js).
That file is the same at Tram `8851fe55dd89`.

[`flap.py`](flap.py) puts Tram's element, with no app script, on a page
of A's first attempt behind a relay.

| Each socket | Sockets tried in 20 s | Snapshots received |
| --- | --- | --- |
| Refused before it opens, the control | 7 | 0 |
| Dropped 0.3 s after it opens | **37** | **37** |
| Dropped 5 s after it opens | 4 | 4 |

A refused socket backs off from a quarter of a second to eight, as the
code intends. A socket that opens and then drops never backs off. Every
reconnect makes the server build a snapshot. In Tram's blog example that
is a database read and the whole rendered discussion for each tab on a
bad connection. One run each, Chrome 158, 13 December 2026.

```sh
copy=$(mktemp -d)
git archive 3d5b09c board | tar -x -C "$copy"
git -C "$copy" init -q && git -C "$copy" apply "$PWD/trials/quiet/attempts/a-first.patch"
(cd "$copy/board" && go tool tram generate)
python3 -m trials.quiet.flap --app "$copy/board" --after 0.3
python3 -m trials.quiet.flap --app "$copy/board" --after 0
```
