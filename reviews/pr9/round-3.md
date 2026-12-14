# The last check of pull request 9, and what the Lead decided

[The first round](README.md) · [The second round](round-2.md) · [The check of the address check](last-check.txt) · [The check of the merge block](last-block.txt) · [The script that started both](workflow-5.txt) · [The check](../../bin/check-handoff) · [The merge block](../../AGENTS.md#how-a-change-reaches-main)

Status on 14 December 2026: decided, not built. The section at the end says what has been built since.

Two AI coding agents of the second kind read the build of the second
round at commit 9241937, each in its own clone made from the remote and
neither told what the Lead hoped to hear. One rebuilt each of the ten
decisions by hand, then tried again to get an address past the check
and to make it fail with nothing wrong. The other ran the merge block
against a stand-in for the host that it built itself. Both returns are
saved unchanged.

What they confirm: every decision of the second round is built, the
92 tests pass in three settings, and the three departures the builders
made have true reasons. What they add is below. This page is the
Lead's decision on each point. It was written and pushed before
anything was built.

## Where this stops

A program that looks for addresses in sentences is a net, and every
reader who sets out to find a hole in a net finds one. Three rounds
have each found some. The Lead's rule for ending is this. An accident
that a reader has shown gets a fix and a test. What stays open is
written where the next maintainer will read it: in the program's
opening lines and in the working rules. No sentence in the repository
may say the check does more than a reader has seen it do. With that
done the pull request merges, and a later reader who finds a new hole
opens a new pull request.

What Drew asked for was that commits here use the no-reply address.
The check fails a commit whose author or committer address is not a
no-reply one, and fails a checkout that would make such a commit. The
first review got past the first version of that part, and the check
was written again. Since then no reader has shown a commit passing
with another kind of address in that place. What the second round and
this one found is in the other net, the one that reads names and
messages for an address someone typed by accident. Two limits on the
first part are written down and stay: a hook can add to a commit after
the check has run, which is why the rule says to run it after
committing, and a local run with `GITHUB_ACTIONS=true` is not asked
who it would commit as.

## The address check

Items are numbered as in [last-check.txt](last-check.txt).

| Point | What it is | Decision |
| --- | --- | --- |
| C1. An address inside a link passes (items 36 to 41 and 43). | A pasted link to an inbox, a calendar or a list archive holds the address in its path or after a question mark. The check skipped every name that began with `//`, and after `https:` every name does. | **Fix.** Only the sign-in part of a link passes: a name that stands directly between `//` and the at sign with no `/`, `?` or `#` in it. An address anywhere else in a link is an address. `https://user@host/path` and `ssh://git@host/owner/repo.git` still pass, and so does the limit the second round wrote down, `//name@host`. |
| C2. An address followed by a colon and any word with a slash passes (items 30 to 35, 42 and 44 to 46). | The second round let a remote pass when "a path follows the colon". A face typed `:/`, a date `:12/14` and a missing space before a link all count as a path. So do `:docs/` and `:home/office`, which nothing tells from a real remote by shape. | **Fix, and narrower than the second round's.** A remote passes only when its sign-in name is `git`, as hosted Git writes it, or when the text after the colon, up to the next space, ends in `.git`. Every other `name@host:` is read as an address. This makes `scp notes.txt ana@backup.host:dir/notes.txt` fail when the host looks real. The working rules already ask for invented names, and an invented host passes by its kind. |
| C3. An address followed directly by a digit passes (items 47 and 48). | A footnote mark, a Japanese counter or an Arabic digit after the address made its last part "not all letters", and the check took it for a package's version. | **Fix.** A version is what follows the at sign when its last part begins with a plain digit, as in `pkg@1.2.10` and `tools@v0.21.0`. A last part that begins with a letter is a domain, whatever follows the letters. |
| C4. `scp` to a path without a slash now fails (items 15 and 16). | The second round's fix made it so. | **Stays, and C2 widens it.** It fails safe. The cost is a reworded message before the push, and an invented host passes. |
| C5. The output can hold the address (items 79 to 81). | A page the program cannot read ends in Python's own traceback, which names the page. A link target or folder name that ends in a digit is printed unmasked. | **Fix.** No traceback, whatever is on disk: a page that cannot be read gets a line of its own through the same masking as every other line, and an error nobody foresaw prints one line with the kind of error and where in the program it rose, never the error's own words, and exits 2. The digit cases follow from C3, since the mask uses the same reading. Each gets a test that greps the output for the address. |
| C6. Nineteen changes to the program that no test notices (items 53 to 71). | The reviewer changed thirty pieces one at a time. Eleven were caught. | **Fix those a user could see.** A test for each of M28, M04, M16, M21, M22 and M23, and for M01, M02, M03, M11 and M15. M07 and M08 change a piece that C2 rewrites: the new piece gets tests that fail when its colon test or its end-in-`.git` test is taken out. M05 changes a piece C3 may rewrite: the same applies. M12, M13, M14, M18 and M20 change nothing a user can see and get no test. [lead-breaks.py](lead-breaks.py) gains each break that now has a test, so the Lead's rerun covers them. |
| C7. The answer depends on the machine's language setting (item 29). | Under `LC_ALL=C` with Python's UTF-8 mode off, a name in Japanese beside a no-reply address passes where it fails by default, and a page named `café.md` is skipped. | **Fix.** The program reads Git's output and the names of files as UTF-8 whatever the machine's setting says. Both cases of item 29 give the default answer under `LC_ALL=C PYTHONUTF8=0`, and each gets a test that runs the program under that setting. |
| C8. False alarms that were there before (items 17 to 28). | A sign-in at a real-looking host with no path, `x@y.attr` in code, `pkg@1.2.rc`, Make's `$@.part.json`, Vietnamese text touching an invented address, a name in brackets beside a no-reply address. | **Stay, and are written down.** Each fails safe and costs a reworded message. The program's opening lines and the working rules say that it also takes some things for addresses that are not, and give these as examples. Item 20 passes after C3 if the builder's reading of a version allows it. It is not required. |
| C9. Sentences that say more than the check does (items 72 to 77), and two examples the second round asked for and the rules lack (items 5 and 10). | The working rules say the check "never prints the address" and "catches an accident and not a disguise". The log says "one answer on every machine", "takes a remote for a remote only when a path follows the colon" and "prints no address it would refuse". | **Fix the words.** The paragraph on the check in the working rules is rewritten to say what three rounds have shown: it is a net for the accidents readers have shown it, it has let others through each time a reader looked, and the review of a pull request still reads names and messages. It names the three shapes that pass on purpose (a comment in brackets before the at sign, an address made of numbers, the sign-in part of a link) and the variable `GITHUB_ACTIONS`. "Never prints the address" becomes "prints no address it recognises". The log is corrected by a new entry, since its entries are not edited. |

## The merge block

Items are numbered as in the list of defects that ends [last-block.txt](last-block.txt).

| Point | What it is | Decision |
| --- | --- | --- |
| B1. A failed check beyond the first hundred runs lets the merge through (run r). | The block reads one page of a hundred check runs and never asks whether there are more. Today there are five. | **Fix.** The block stops unless the number of runs the host reports equals the number it read. One call, as now. The words under the block say it reads check runs, the kind this repository's workflow makes, and not commit statuses. |
| B2. An edit to a file marked "assume unchanged" is lost (runs u). | The clean test cannot see such an edit, and Git drops it when the merge aborts. | **Fix.** The block stops, before it fetches, when any file of the checkout carries that mark. The words say how to take the mark off. |
| B3. A branch name that holds a quote breaks the block or runs what follows the quote (runs j2 and j4). | The name is typed between quotes. | **Words, not code.** A check inside the block comes too late, because the shell reads the name first. Only someone who can already push to this repository can make a branch in it, and the block fetches from nowhere else. The words say: a name with a quote in it is renamed before it is merged. B9 also stops a name that is not the pull request's. |
| B4. The last line can fail after `main` has moved (run x-hook). | `git checkout -` ran after the push. The second round decided that nothing but the closing message follows the push. | **Fix.** The block goes back to where it started before it pushes, and pushes the merge commit by its name. Only the closing message follows the push. A refused push then leaves the checkout where it began. |
| B5. "`git checkout -` takes it back" is wrong for a stop before the switch (runs s-pre, q1 and q2). | After an early stop it moves the checkout to wherever it was before. | **Fix the words.** They say which stops leave the checkout on no branch, that `git status` shows it, and that only then is `git checkout -` run. |
| B6. The line after the block fails when local `main` has commits of its own (run t5b). | Git refuses to fast-forward and the page gives no next step. | **Fix the words.** One sentence: such commits go on a branch and through a pull request. |
| B7. "Joined with `&&` or `\|\|`" holds only when the block comes first (run n-and2). | | **Fix the words.** "Followed by". |
| B8. A pasted block with an odd quote leaves the shell waiting (run o-quote). | | **Covered by B3's words.** |
| B9. The number and the branch are never checked against each other, and commit statuses are not read. | A wrong number goes into a merge commit on `main`, which is never rewritten. | **Fix the first, words for the second.** The block asks the host for the pull request with that number and stops unless it is open, aimed at `main` and comes from the branch that was typed. The second is in B1's words. |
| B10. The pull request's own copy of the check runs on the merger's machine before the push (part 6, item 3). | The words say whose copy runs, not where. | **Fix the words.** They say it runs on your machine with whatever your shell can reach, which is why its review reads a change to it. |

The Lead's stand-in, [lead-standin.sh](lead-standin.sh), gains a
situation for each of B1, B2, B4 and B9: a hundred and one runs with
the last one failed, a file marked "assume unchanged" with an edit, a
hook that fails when the block goes back, a refused push, a wrong
number, a closed pull request. Its `gh` answers the second question
B9 asks, and still runs the block's own expressions.

## What has been built

Nothing yet.
