# The review of pull request 11, the invite link in Board

[The code review before it](../code/README.md) · [The trial](../../README.md) · [Board's guide](../../../../board/PINS.md) · [Handoff](../../../../NEXT.md)

Pull request 11 puts the invite link into Board with the fourteen
fixes [its code review](../code/README.md) asked for. Three agents
reviewed the result before the merge. None found a way to gain access,
lose data or pass the link's limit. They found one default that lets
in more people than a manager means, three pages that say something
false to the person reading them, two guards with no test, and a
dozen sentences of the guide that claim a little too much. This page
has what the Lead decided for each point, written before any of it
was built, and then what was done.

## Who reviewed and what each was given

Three AI coding agents of one kind, started by the Lead on
14 December 2026 from an empty folder, each in a fresh clone from the
remote at `b0c3d04`. [The script](workflow.txt) has the three briefs.
It was started twice. The machine restarted during the first start
and nothing came back. The second start differs in one sentence,
which tells each agent to remove a folder the first may have left.

| Return | Who | Did |
| --- | --- | --- |
| [read.txt](read.txt) | Blind: told not to open the builders' accounts or the earlier reviews | Read the new code against `c53c960`, ran it on SQLite and on a PostgreSQL of its own, and took pieces out to see whether a test fails |
| [run.txt](run.txt) | Blind in the same way | Ran two server processes on one file with a browser, 85 races for the limit, 50 for two managers, the upgrade from two earlier builds, and the guide one sentence at a time |
| [hold.txt](hold.txt) | Given the decisions and the builder's account on purpose | Held the build against each of the fourteen decisions, took 18 fixes and 13 other pieces out, and checked the builder's five claims about Tram at the pin and on Tram's public `main` |

## What the Lead decided

Decided on 14 December 2026, before any of it was built.

1. **Replace starts from the places still open.** The form that
   replaces a link started from the link's whole number. A manager
   whose link leaked after two of three people joined, and who
   pressed Replace as offered, let three more people in. The number
   now starts at the places still open, and at 1 when none is. This
   changes decision 1 of the code review, which said the current
   number.
2. **The page for a link that does not work is true for everyone who
   sees it.** A person who joined through a link and was removed is
   refused by it and was told the link may have been replaced or be
   full, and that the board is on their Boards page. Neither was true
   for them. The page stays one page with no board's name, so it tells
   a stranger nothing. Its words now cover all three cases: replaced,
   full, or used before by this person.
3. **The sentence for an out-of-date page is true after a double
   press.** Pressing Create twice answered the second press with
   "changed while this page was open. Nothing was saved", when the
   first press had saved a link and it was the manager's own. The
   sentence now says the link had changed by the time this was sent,
   that this press saved nothing, and that the link shown is the one
   that works.
4. **An out-of-date page keeps the number the manager typed.** The
   409 page showed the other manager's number, and a second press
   saved that and not what was typed. A refused number is not shown
   again, because the sentence beside the field gives the rule.
5. **A code typed in lower case works.** The code is 26 capital
   letters and digits. A person retyping one from paper or a mail
   program that lowers addresses got the page for a link that does
   not work. The code is put into capitals where it comes in.
6. **The two guards named for PostgreSQL get tests.** The guide and
   a comment say the limit rests, on PostgreSQL, on the count's own
   check inside the UPDATE and on the unique index over a link's
   uses. Both readers removed each and every test still passed,
   because on SQLite the read inside the transaction gets there
   first. Each gets a test that runs on SQLite and fails without it.
7. **Each other piece no test sees gets a test or goes.** The third
   reviewer found eleven and the first found two of the same. The
   builder decides which for each and says so. Nothing a person with
   a browser can see may change.
8. **The guide is corrected where it says more than the app does.**
   Every such place is marked **Guide** under [Each point](#each-point).
9. **The handoff gains what the code review's decision 9 promised.**
   The open question on switching a link off was never added, and
   open question 11 is still listed as open though decision 12
   answered it. The Lead fixes both.

Four things stay as they are.

* **The two migrations stay two.** The first came with the link as
  the trial left it and the second with the fixes. No copy of `main`
  ever ran between them. They stay apart because the fixes were built
  as an upgrade on purpose: it gave Board one upgrade with saved rows
  to carry, and what that cost is evidence for Drew's question on
  inheriting a feature. The guide now says who can be in that state.
* **A build ahead of its database still answers 500.** Decision 4 of
  the code review stands. The guide gains what the log shows, which
  is one line that names no table.
* **A refused number is answered at the address the form was sent
  to.** A reload asks before it sends again.
* **A number with a space beside it is refused.** No browser sends
  one from the form.

## Each point

### The blind reader, [read.txt](read.txt)

| Its point | Answer |
| --- | --- |
| 1. On PostgreSQL one person pressing Join many times at once gets error pages, and the guide does not say so. The count stays right. | **Guide.** Board's tests run on SQLite only and the PostgreSQL paragraph is from reading. It now says what this reader saw: the count holds and the person can be shown an error. |
| 2. The count's own check has no test. Nor has one clause of the save and one of the Boards query. | **Decisions 6 and 7.** |
| 3. "Two breaks of the code review stay unseen" suggests the tests see everything else. | **Guide.** The paragraph says what no test sees once this round is built. |
| 4. The return to a link can be left for whoever signs in next in that browser, and another site can set it. | **Guide.** In both cases the person lands on the link's page and nothing happens until they press Join. Whoever holds a link can already see the board's name. The guide says it. |
| 5. Pressing Create twice answers 409 and "Nothing was saved". | **Decision 3.** |
| 6. "Without `invite_uses`, opening a link and Join answer 500" is wrong for a signed-out visitor, who is sent to sign in first. | **Guide.** |
| 7. The two migrations and the upgrade section cover a build that was never released. A link's uses stay after it is replaced. A link refers to its board with no rule for a board being deleted. | **The migrations stay, the guide says who can be there.** Old uses are dead rows that nothing reads. Board cannot delete a board. |
| 8. Where the code goes beyond the request: a Join button, the return through sign-in, refusing a removed person, the out-of-date check, a limit of 100, the signal on joining, the script, the anchors. | **No change.** Each is a decision of [the trial](../../README.md) or of [the code review](../code/README.md#what-the-lead-decided), with its reason there. |
| 9. A refused number is not shown again. | **No change for 422, decision 4 for 409.** |
| 10. Every write and what holds it. | Read with thanks. It matches the guide. |
| 11. Some asserts restate what was true before, and the test of the limit across processes passes with either guard removed. | **Decision 6** for the guards. The older asserts stay. They cost nothing. |
| 12. The access checks held. | No answer needed. |

### The blind runner, [run.txt](run.txt)

| Its point | Answer |
| --- | --- |
| 1. Replace starts from the whole number. | **Decision 1.** |
| 2. A build started before its migration answers "Internal Server Error", and the log does not say why. | **No softening, and the guide says what the log shows.** The line is Tram's and leaves the cause out on purpose. That goes to [the ledger](../../../../findings/upstream.md) as friction. |
| 3. The first build of this branch, run beside the new one, has no check for an out-of-date page, and the guide names only the other rule it breaks. | **Guide.** |
| 4. The 409 and 422 pages drop what was typed, and a reload sends the form again. | **Decision 4.** |
| 5. A signed-out visit leaves the return for the next person. | As the reader's point 4. |
| 6. "Lists each newcomer" lists every member who is not a manager. "The count says how many people the link let in" is not so after an upgrade from the first build. | **Guide,** both. |
| 7. A lower-case code is refused. " 3" is refused while "+3" and "03" pass. | **Decision 5** for the code. The number stays. |
| 8. The guide gives no command for two processes, and says `./board migrate` where the README builds another name. | **Guide,** both. |

### The reviewer who held the decisions, [hold.txt](hold.txt)

| Its point | Answer |
| --- | --- |
| Decisions 1, 3 to 8, 10, 11, 13 and 14: built as decided. | No answer needed. |
| Decision 2 and 12: built, and the page tells a removed person two false things. | **Decision 2 here.** |
| Decision 9: the guide half is built, the handoff half is not. | **Decision 9 here.** |
| All 18 of the builder's fixes fail a test when taken out. | Good. |
| 12 of 13 other pieces fail no test when taken out. Two are the PostgreSQL guards. | **Decisions 6 and 7.** |
| The upgrade test writes a version row by hand, which Tram's guide says never to do to a real database. | **Stays.** Tram cannot apply migrations up to a chosen one, so a test of an upgrade has no other road to the earlier state. It is evidence for Drew's question. |
| The upgrade section covers a state only this branch's first commit could leave. | As the reader's point 7. |

## What the builder said Tram made awkward, checked

The builder of the fourteen fixes named five things. The third
reviewer read each in Tram's source at the pin `7ecde694adb9` and on
Tram's public `main`, which is now 133 commits past the pin. All five
are the same in both.

| Claim | Verdict |
| --- | --- |
| The router Tram generates reads a form before the action runs, so a body it cannot read is answered with a plain "Invalid form" that the app cannot replace. | Holds. A body that is too large gets 413, which the claim left out. |
| `FormInt64` gives one error the app cannot name for a repeated field, an upload, a blank and a word. | Holds. The app can still read the field as text. |
| A visitor with no session is refused before the form's token is looked at. | Holds. Tram refuses a post from another site by other means. |
| Migrations cannot be applied up to a chosen one, and a migration cannot run SQL or move data. | Holds for a migration step. **Overstated for an upgrade:** the migrate command also runs installers the app owns, and one of those can run any SQL. It runs every time and is tied to no version. |
| A transaction reserves the writer on SQLite only. On PostgreSQL it takes no lock. | Holds. |

The runner added one the builder had not: when a controller fails,
Tram logs the route and "HTTP 500" and leaves the cause out. The Lead
read that at the pin. Tram's own test for it uses an error that reads
"private database details", so it is a choice. The cost is that an
operator who starts a build before its migration cannot tell from the
log what is wrong.

## What has been built

Status on 14 December 2026: decisions 1 to 8 are built and checked.
The two tests and four guide corrections that came out of the check are
built too. Nobody but the Lead has checked that last small build.
Decision 9 was the Lead's own and is in the handoff and the ledger.

An AI coding agent of the second kind built decisions 1 to 8 from this
page. A second, in a clone of its own, applied the patch, ran every
command, took each change out to see a test fail, and ran the app as
two processes and in headless Chrome. [The builder's return](fix.txt),
[the checker's return](fix-check.txt) and [the script with both briefs](fix-workflow.txt)
are saved. The Lead applied the patch unchanged.

| Decision | The checker's verdict |
| --- | --- |
| 1. Replace starts from the places still open | Built as decided. Seen on both processes at 0, 2 and 3 of 3 joined. |
| 2. One page for a link that does not work | Built as decided. A stranger, a full link, a person removed and a replaced link all get the same 404 and no board's name. |
| 3. The sentence on the 409 page | Built with one clause more, "while it has places left", because the link shown can be full. "Then try again" is gone, because a second press would replace the link the first made. The Lead accepts both. |
| 4. The 409 page keeps the number sent | Built as decided. Seen over HTTP and in headless Chrome. A 422 does not show the refused number. |
| 5. A code in lower or mixed case works | Built as decided, at all four places a code comes in. Only the letters a to z change. |
| 6. Tests for the two guards in the write | Built as decided. The write step is now a function of its own that two tests call without the read. Each guard fails its test when taken out. Nothing was run on PostgreSQL. |
| 7. Each untested piece gets a test or goes | Built as decided. Four pieces went: two checks that Tram's own code makes dead, one condition a unique index already holds, one check of values that come from the session. The checker sent six requests to the build before and after and got the same answers. Eight pieces got a test. |
| 8. The guide | Built, with sentences that say more than the app in three places. They are below. |

**What the Lead ran.** On this branch with the patch applied, from
`board/`: `go tool tram generate --check`, `go vet ./...` and
`gofmt -l .` printed nothing, and `go tool tram test` passed in all
three packages.

**The checker's points, and the Lead's answers.** It found no serious
fault.

| Point | Answer |
| --- | --- |
| 1. Three changes no test notices: the 0 passed to other boards' forms on a 409, the rule that only a to z become capitals, and the branch that answers "not joined" when the write finds no row after the read passed. | **A test for the first two.** The third cannot be reached on SQLite, where the read always decides, and Board's tests run on SQLite only. The guide's paragraph on what the tests do not see gains a sentence for it. |
| 2. The guide says only someone who ran one named commit can have a database between the two migrations. Another commit builds the same program, and a migrate that stops between the two leaves the same state. | **Fix the sentence**, without naming a commit. |
| 3. The guide's steps for the built program end at a database with no boards, and Board has no page that makes one. | **Say so** where the reader hits it, with what works instead. |
| 4. "A second press of the button" gives the 409: in headless Chrome a quick double click sent one request. | **Fix the sentence.** It happens when the same form is sent again. |
| 5. The 409 sentence says "the link shown here" when a hand-made form names a link on a board that has none, and none is shown. | **Stays.** Only a form made by hand reaches it. |
| 6. Line numbers in the builder's return count from a comment. | Nothing to do. |

**The last small build.** A third agent of the second kind built the
answers to points 1 to 4 on top of the checked patch.
[Its return](more.txt) and [the script with its brief](more-workflow.txt)
are saved. The Lead applied its patch unchanged.

| Point | What was built |
| --- | --- |
| 1, the 0 for other boards' forms | `TestConflictKeepsTheNumberSentAtThatBoardsFormOnly`. After a 409 for one board, that board's field holds the number sent and the other two boards' fields hold their own. |
| 1, only a to z become capitals | `TestCodeWithLettersThatLookLikeSOrIDoesNotWork`. A code with a long s or a dotless i in place of S or I gets the 404, on opening and on joining, and nobody joins. |
| 1, the branch no test reaches | One sentence in the guide's paragraph on what the tests do not see. |
| 2, the database between the two migrations | The guide now says it comes from a build of this branch from before the second migration, or from a migrate that stopped between the two. It names no commit. |
| 3, the built program with no boards | The guide now says a fresh database has no boards and Board has no page that makes one, and what to start from instead. |
| 4, the second press | The guide now says the 409 comes when the same form is sent again, and gives two ways that happens. It claims nothing about a double click. |

**What the Lead ran on the last small build.** From `board/` with the
patch applied: `go tool tram generate --check`, `go vet ./...` and
`gofmt -l .` printed nothing, and `go tool tram test` passed in all
three packages. Then, in two throwaway copies of `board/`:

- The 0 in `app/views/pages/boards.html` changed to the number sent,
  and the views generated again. The first new test failed, with "the
  field of Site visit does not start at 2" and the same for Print
  studio.
- `InviteTokenInCapitals` changed to `strings.ToUpper`. The second new
  test failed with "want HTTP 404, got 200".
  `TestCodeInLowerCaseWorks` still passed.

The Lead read the four guide sentences against the code and did not
run them. Board's routes hold no route that makes a board. Tram's guide
in `board/README.md` says development accounts and deployed accounts
are separate, which is why an account added to the built program sees
none of the demo boards.

**The quiet run and the older replays, by the Lead on the final
code.** Late on 14 December 2026, with `main` taken in. [The quiet run](../../../quiet/README.md#run-it)
ended "Inside every budget run": 1 list read in a quiet minute
against a budget of 2, 9 of 9 edits through the other process shown
within 6 s and the slowest after 1.96 s, 8 of 8 crossed pairs with
every reader current, and 18 of 18 saves timed against the relay
shown, the slowest after 2.07 s. The pins replay and the titles
replay each ended with status 0. Two agents were at work on the same
machine during the quiet run, on other tasks, so it was not a quiet
machine. Load can only make a budget harder to meet.

**What point 3 leaves open.** Nobody can start the built program on a
fresh database and reach a board without writing SQL by hand. No user
asked for a page that makes a board, so none is built here. A public
demonstration of Board would need one.

**Not run by anyone.** PostgreSQL in any form. A browser other than
headless Chrome. A migrate interrupted between the two versions. The
same page sent from a second tab, in a browser.
