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
