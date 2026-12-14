# The last check of pull request 9, and what the Lead decided

[The first round](README.md) · [The second round](round-2.md) · [The check of the address check](last-check.txt) · [The check of the merge block](last-block.txt) · [The script that started both](workflow-5.txt) · [The check](../../bin/check-handoff) · [The merge block](../../AGENTS.md#how-a-change-reaches-main)

Status on 14 December 2026: decided and then built. The section at the end says what was built and what its checks found.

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

Status late on 14 December 2026: both sets of decisions are built and
on the branch, and a second agent has checked each build. Neither
checker found a decision unbuilt or anything it rated above low. Each
of their points has an answer below. Nothing further is built before
the merge.

Two AI coding agents of the second kind built from this page, one the
address check and one the merge block, each in a clone of its own at
the commit that holds this page's decisions. [The script](workflow-6.txt)
has their briefs and the briefs of the two agents who check them.
The Lead applied both patches unchanged in one commit.

| Return | Who | Did |
| --- | --- | --- |
| [build-check-3.txt](build-check-3.txt) | The builder of the address check | Built C1 to C3 and C5 to C9, added 31 tests, and took each new piece out to see its test fail |
| [build-block-3.txt](build-block-3.txt) | The builder of the merge block | Built B1, B2, B4 and B9, reworded the rest, and added a case to the stand-in for each |
| [verify-block-3.txt](verify-block-3.txt) | A fresh agent, given the block's patch and the builder's account as a claim to test | Applied the patch in a clone, ran the Lead's stand-in twice, built a stand-in of its own and ran the block in 37 situations under two shells |
| [verify-check-3.txt](verify-check-3.txt) | A fresh agent, given the check's patch and the builder's account as a claim to test | Applied the patch in a clone, rebuilt the reviewer's items by hand against the old program and the new, took each fix out a piece at a time, and tried again for new ways past and for an address in the output |

### The merge block

The checker found every decision built. It marked two as claiming
more in words than the block does, B4 and B5, and nothing as serious.
In none of its runs was work lost, a commit pushed that had not been
checked, or `main` moved while the block reported a failure.

| The checker's point | Answer |
| --- | --- |
| 1. "It goes back to where it started" is false when the block is started on no branch at the commit `origin/main` names. It then ends on a branch. | **Words.** The page now says to start it on a branch, and that started on no branch it can end on one. The Lead starts it on `main`. |
| 2. "Any other stop leaves the checkout where it began" is false for a hook that fails at `git switch`, and with Git's record of where `HEAD` has been turned off the advice to run `git checkout -` fails. | **Words.** A stop at `git switch` or after it can leave the checkout on no branch, `git status` shows whether it has, and the way back is `git merge --abort` if a merge is half made and then `git switch` to the branch you started on. The Lead tried that way back in a scratch repository with a merge half made: both commands ended with status 0 and the checkout was on its branch. |
| 3. The Lead's stand-in shows nothing when it is run from a fresh clone today, because `main` has moved past what the branch held. | **Words in the script's opening lines.** It is run in a checkout whose `origin/main` is an ancestor of `HEAD`. The branch has since taken `main` in, and the Lead's run below is from such a checkout. |
| 4. The question to the host compares the branch's name only. A fork's pull request with a branch of the same name, or a draft, would pass. | **Words.** The page says so. Every pull request here comes from a branch of this repository. |
| 5. When a hook stops the block at `git checkout -`, the checkout is already back, and running `git checkout -` again leaves it on no branch. | **Covered by the answer to 2.** The page no longer tells anyone to run `git checkout -`. |
| 6. "And so does a refused push" is followed by advice that fits only a push refused because `main` moved. | **Words.** The sentence now says that. |
| 7. A file marked skip-worktree is not caught. No edit was lost in either run. | **Stays.** |

Three things the builder could not ask GitHub, the Lead asked on
14 December 2026 with `gh`. Pull request 11 answered `open main
board/invite` and pull request 12 `closed main vision/demonstration`.
A number GitHub does not know ended with status 1. The block's
expression for check runs, given a page of two, printed `missing:
read 2 of 5 check runs`.

### The address check

Where the builder went beside this page or past it, and the Lead's
answer to each.

| What the builder did | Answer |
| --- | --- |
| Inside a link, an address's name also starts after `&` and `=`. C1 did not ask for that. | **Kept.** The mask then covers the address alone, a no-reply address after `to=` passes, and an inbox address there fails. `test_mask_inside_a_link_covers_the_address_alone` holds it. |
| The program writes its output as UTF-8 whatever the machine's setting. C7 asked only for reading. | **Kept.** Without it a name in another script stops the check under the C setting with status 2, and a break in the Lead's script shows that. |
| M05 has no test. C6 gave it one only if C3 rewrote its piece, and C3 did not. | **Stays without one.** The change M05 makes turns the check stricter. The one case the reviewer named for it, item 48's digit, now fails either way. |
| The break "`.git` only" left [lead-breaks.py](lead-breaks.py). | **Accepted.** On the rewritten line it is the same change as the entry that takes the name `git` out. The Lead compared the two lines. |
| Item 20, `pkg@1.2.rc`, still fails. | **Stays**, as C8 allowed. |

The checker computed the same sum for the patch as the builder gave.
It found C1 to C8 built as decided. Every item of the last check that
passed now fails, the eleven inputs that must still pass do, and each
fix taken out makes a named test fail, with two exceptions that are
point 5 below. On C9 it found one sentence that said more than the
program does. It found no way past the check that this build opened.
The Lead ran sixteen of its examples and three of the working rules'
own through the program's functions and got the same answer for each.

| The checker's point | Answer |
| --- | --- |
| 1. "Prints no address it recognises" is false. Git's own error about a folder whose name holds an address goes straight to the screen, and the run then passes. It did so before this round too. | **Words.** The rule of this round is that no sentence says more than the check does. Both places now say that the program's own lines print no address it recognises and that what Git itself prints goes out as Git wrote it. The program is not changed: on a hosted runner, where the output is public, no folder is named after a person. |
| 2. A remote under another name that ends in `.git` and is followed by a full stop, a bracket, a backtick, a comma or a slash now fails. It passed before. | **Words.** It fails safe and costs a reworded message. Both places now say the path must be followed by a space or the end of the line, and name this among the things taken for addresses that are not. |
| 3. `numpy@1.26.post1`, `pkg@1.0.dev3` and `h@self.w2` now fail, and "an attribute with a long name" does not describe the last. | **Words.** Each fails safe. The opening lines now say an attribute of two characters or more, and both places name a version whose last part begins with a letter. |
| 4. An address with a dot and a digit directly after it passes, in a message, a name or a setting, and is printed unmasked. Eleven cases. It was so before, and C3's rule keeps it. | **Words.** No real address ends in a part that begins with a digit, so the rule cannot miss an address that stands alone. It misses one that text runs into without a space. Both places now name this as a fourth shape that passes and is not masked. |
| 5. Two pieces of C7 have no test: the file-name conversion at a link's destination and at the line that says whether a link stays inside. Under the C setting the first then stops the check with status 2 and the second garbles a name. | **Stays.** Neither lets an address through, the first fails loudly, and both show only under one language setting. A later change to those two lines is not caught by a test, and that is written here. |
| 6. Any name passes before a colon and a path that ends in `.git`, a person's address before a link to a repository among them. | **As C2 decided, and now in words.** Both places say that an address typed directly before such a path passes with it. |
| 7. A tracked folder the account cannot read stops the check with one line and status 2. C5 reads as if each page in it got a line of its own. | **Stays.** It stops loudly and prints no address. C5's sentence is about a page that cannot be read. A folder that cannot be read is this note. |
| 8. A reader of the output that closes early, as `head` does, turns status 1 into 2 with the line about a fault of the check. | **Stays.** The Lead runs the check as a command of its own and never at the head of a pipe, for the older reason [the log](../../LOG.md) gives: a pipe hides its status. |
| 9. `mailto://`, `webcal://` and `ftp://` before a person's address pass as the sign-in shape. | **Words.** Both places now say "under any scheme". An address after `mailto:` with no slashes fails, as the Lead saw. |
| 10. Four things that were there before: a root given as `.` makes 54 false lines, a named pipe as a link's target hangs the check, a page whose name is not UTF-8 is skipped, and the mask eats the `#` of a heading. | **Words for the first, the rest stay.** The usage line now asks for an absolute path and the opening lines say what a relative one does. The Lead ran it with `.` and saw the 54 lines, every one about a link to a heading of the same page. The arrival commands give no root. The other three are written here and nowhere else. |

The Lead changed words only: one paragraph of the working rules and
the opening lines of the program. No line of the program that runs
was changed after its check, and the 123 tests pass in the three
settings on the result.

### What the Lead ran

On the branch with both patches applied.

| Command | Result |
| --- | --- |
| `python3 -m unittest discover -s bin` | 123 tests, OK |
| `LC_ALL=C PYTHONUTF8=0 python3 -m unittest discover -s bin` | 123 tests, OK |
| `unshare --uts sh -c 'hostname box.example.test && python3 -m unittest discover -s bin'` | 123 tests, OK |
| `python3 bin/check-handoff` | PASS, 173 commits read |
| `bash reviews/pr9/lead-standin.sh` | Status 0. With commit names and counts set aside, its 186 lines are the same as [the builder's saved run](lead-standin-3.txt). |
| `python3 reviews/pr9/lead-breaks.py bin/check-handoff` | [114 breaks, none survived and none had nothing to change](lead-breaks-3.txt). The builder's run ended with the same line. |
| `bash reviews/pr9/lead-replay.sh` | [Every case of all three rounds](lead-replay-3.txt). Items 30 to 48 of the last check passed before and fail now. Items 79 to 81 no longer print the address. No output holds it. A first run from a work folder that another account cannot reach could not try item 81, so the saved run is from one it can. |
