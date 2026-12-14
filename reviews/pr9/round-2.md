# The second round on pull request 9

[The first round and its answers](README.md) · [The ten ways past the check](defeat.txt) · [The merge block against a stand-in](merge.txt) · [The script that started both](workflow-2.txt) · [The check](../../bin/check-handoff) · [The merge block](../../AGENTS.md#how-a-change-reaches-main)

Status on 14 December 2026: decided, not built. The table at the end says what has been built since.

Two AI coding agents of the second kind went at commit decf83c, each in
its own clone made from the remote. One was asked to get an address
past the rewritten check, or to make it fail with nothing wrong. It
found ten ways. The other ran the merge block from the working rules
against a stand-in remote it built itself. It returned twelve points.
A third agent, of the first kind, was to check the Lead's answers to
the first round. A usage limit stopped it before it returned anything,
so those answers are still checked by nobody but the Lead.

This page is the Lead's decision on each point. It was written and
pushed before anything was built.

## What the check is for

The check catches an accident. A machine's or an account's setting
changes, a tool brings a default, someone pastes an address into a
message. It does not stop a person who disguises an address so that
the check cannot read it. That person has decided to publish it, and
no program that reads text stops them. The review of the pull request
is where a disguise is seen.

That rule sorts the ten ways. An accident gets a fix and a test. A
disguise gets a fix only where the fix is a line or two and makes the
check read a commit more as Git and mail software do. The rest are
written down as limits, in the program's opening lines and in the
working rules.

## The ten ways past the check

Each point is named as in [defeat.txt](defeat.txt).

| Point | What it is | Decision |
| --- | --- | --- |
| D1. An address followed by a colon and more text is skipped as the name of a remote. | An accident could do it: "ask name@host:she knows". | **Fix.** Skip only what is shaped like a remote: the text after the colon, up to the next space, holds a slash or ends in `.git`. |
| D2. A commit stored in UTF-7 holds no at sign in its bytes, and Git shows one. | A disguise. | **Fix.** Read each commit in the encoding its own `encoding` header names, as Git does when it shows the commit. A name Python does not know is read as UTF-8, as now. |
| D3. A line of the register that holds a vertical tab or another odd line end counts as two lines. | Not an accident. The register must mean what it shows. | **Fix.** Split the register on the newline alone. |
| D4. A full-width dot or a soft hyphen ends the reading of a domain, and what follows is never sorted. | A disguise. | **Fix, for the characters listed.** The reading of a domain also takes in U+3002, U+FF0E, U+FF61, U+00AD, U+200B, U+200C, U+200D, U+2060 and U+FEFF. Mail software reads the first three as a dot and drops the rest. A domain that holds one is not plain and is sorted as leading somewhere. No promise for any other character. |
| D5. Other shapes of address pass: a comment in parentheses before the at sign, an address made of numbers with or without brackets, the sign-in part of a link. | Nobody has one of these by accident. | **No change. A stated limit.** |
| D6. The checks of the pages print a file name or a link target as written, and either can hold an address. | An accident could do it. | **Fix.** Every line the program prints goes through one function first. It replaces each address that is not a no-reply or an invented one with the words `an address`. That covers the lines that start INCONCLUSIVE too. |
| D7. The advice does not cure four cases. | Accidents. | **Fix all four.** (a) A value in the worktree's settings: the advice says `git config --worktree`. (b) A name given by the environment's settings: the advice says to take it out of GIT_CONFIG_COUNT or GIT_CONFIG_PARAMETERS, as it does for an address. (c) Several values for one key: every command the advice gives is `git config --replace-all`. (d) A value that comes from a file the checkout's settings include: the advice names that file, read with `--show-origin`, and says to change it there. The last line of every piece of advice says to run the check again. |
| D8. Text in another script, or a typographic quote, that touches a passing address makes the check fail. | An accident, and on a pushed commit it could only be waived. | **Fix.** Two changes. The domain decides: at `users.noreply.github.com` and at an invented domain any name passes, plain or not. A name still has to be exactly `noreply` at the two sites listed by pair. And the reading of a name stops at punctuation and symbols outside ASCII, so a quote or a full-width colon before an address is not part of it. Letters of another script that touch `noreply@` at one of the two paired sites still fail. That is a different address. |
| D9. A page that is not UTF-8 stops the program with a Python error. | An accident. | **Fix.** No error. One problem line that names the page and says to save it as UTF-8. The other checks go on. |
| D10. `GITHUB_ACTIONS=true` in a local run's environment skips the question of who the checkout would commit as. | A disguise, or a very odd machine. | **No change. A stated limit.** The PASS line already says the question was not asked. |

The agent also wrote that the check never reads what the files say or
what they are named. That is by design and the limits now say so.

The limits, to be stated in the program's opening lines and under
"Keep it recoverable" in the working rules: the check reads commits
and not the files in them; it reads no tag; it catches an accident and
not a disguise, with the shapes of D5 and the variable of D10 given as
examples.

## The merge block

Each point is numbered as in [merge.txt](merge.txt).

| Point | Decision |
| --- | --- |
| 1. A local branch or tag named `origin/main` makes the block merge onto an old `main`. | **Fix.** The block names every ref in full: `refs/remotes/origin/main` and `refs/remotes/origin/$branch`. |
| 2. With `push.followTags` set, the push carries tags, and the check reads none. | **Fix.** The push is `git push --no-follow-tags origin HEAD:refs/heads/main`. That the check reads no tag is a stated limit. This repository has none. |
| 3. The test of the hosted checks passes when a check never ran, and reads one page of thirty. | **Fix in part.** It asks for a hundred a page. It keeps each check's conclusion and name in a variable, so the printed trace shows which checks ran, and tests that the only conclusion is success. The words under the block say what it reads: the checks that exist on that commit, and not which ones should. **Not built:** a list of the names expected. It would be a second copy of the workflow file to keep in step. A pull request that changes `.github/workflows/` has that change read by its reviewer. |
| 4. "A stop leaves nothing to undo" is false. | **Fix.** The block starts by moving to the top of the checkout, so a run from a folder inside it works. The words under the block say what a stop can leave and the command for each: a half-made merge (`git merge --abort`), and a checkout on no branch (`git checkout -`). |
| 5. Run again after a stop that came after the push, the page's own advice merges the pull request twice. | **Fix.** Nothing that can fail comes after the push. The block no longer touches the local `main`. After the push it prints one line saying the pull request is merged, then goes back to where the checkout was. A new line near the top stops the block when the branch's last commit is already in `main`. The words under the block say: once the push has moved `main`, do not run it again. A separate line after the block brings a local `main` up to date. |
| 6. The merge overwrites an ignored file when the branch tracks a file of that name. | **No change to the block.** That is Git's own rule for an ignored file. One sentence under the block says so. |
| 7. The branch's name reaches the shell unquoted. | **Fix.** The line to fill in holds the name in single quotes, and the words say to keep them. |
| 8. The check the block runs is the pull request's own version. | **No change.** That cannot be otherwise while the check lives in the repository. One sentence says that a pull request which changes the check or the register changes what this block runs, and that its review reads that change. |
| 9. A branch already in `main` ends in success with no merge made. | **Fixed by the new line of point 5.** |
| 10. Four sentences under the block are false or loose. | **Fix each.** The last line that starts with `+` is the one that stopped it. Joined with `&&` or `\|\|` the block no longer stops, and piped into another program its status is lost. What the first test reads is said as in point 3. What a stop leaves is said as in point 4. |
| 11. Shells. | **Nothing to change.** The block ran the same under sh, bash and dash, and an interactive shell survived a stop. |
| 12. What the Lead's own stand-in script does not cover. | **Fix.** Its `gh` runs the block's own expression with jq over saved answers shaped like the real ones. Cases added: a failed check, one check missing, a local ref named `origin/main`, `push.followTags` with an annotated tag, a run from a folder inside the checkout, a commit that cannot be signed, a second run after a merge, a local `main` with a commit of its own, and the block joined with `\|\|`. |

## What has been built

Everything decided above, by 14 December 2026.

**Who built it.** Two AI coding agents, one for the address check and
one for the merge block, each in a clone of its own. [The first start](workflow-3.txt)
was stopped when the machine restarted. Its agents had committed
work in their clones and returned nothing. [A second pair](workflow-4.txt)
was told to treat that work as a stranger's draft, check it, finish
it and hand back a patch. The Lead applied both patches unchanged.
[The return on the check](build-check.txt) and [the return on the block](build-merge.txt)
are saved as returned.

**What the Lead ran on the result,** in this checkout and in a clone
of it:

| Command | Result |
| --- | --- |
| `python3 -m unittest discover -s bin` | 92 tests pass |
| The same under `LC_ALL=C PYTHONUTF8=0` | 92 pass |
| The same on a machine name with a dot in it, through `unshare --uts` | 92 pass |
| `python3 reviews/pr9/lead-breaks.py bin/check-handoff` | [84 breaks, none survived](lead-breaks-2.txt) |
| `bash reviews/pr9/lead-replay.sh` | [Every case of both rounds](lead-replay-2.txt). D1 to D4 now fail. D6 prints "an address". The advice of D7, followed, ends in a pass. D8's four false alarms pass. D9 gives one problem line. D5 and D10 pass and are limits. No output holds the test's address. |
| `bash reviews/pr9/lead-standin.sh` | [The block in 24 situations](lead-standin-2.txt) against a stand-in for GitHub. Each stop leaves the stand-in's `main` unmoved. |
| `python3 bin/check-handoff` | PASS |

These are self-checks: the builders wrote the tests and the Lead ran
them. One more agent reads both rounds' answers against the build
before the merge.

**Where the build departs from this page.** Each was the builder's
choice and each is accepted.

| Departure | Why it stands |
| --- | --- |
| D2. A commit is read as UTF-8 and also in the encoding it names, not in the named one alone. | Git shows the stored bytes when it cannot convert them. Reading both can only add a failure. |
| D2. The name a checkout would commit under is also read in the encoding its settings give the next commit. | Without it the first step of the reviewer's case, before any commit exists, still passed. |
| D8. A domain is cut where a letter of another script follows the plain letters of its last part, as in an address followed at once by Japanese text. | The two changes decided above left that case failing. The cut is a limit too: an address whose real domain goes on in another script after a plain ending is read as its plain part. That takes a person setting out to hide one. |
| The block's `cd` is two lines, `top=$(git rev-parse --show-toplevel)` and `cd "$top"`. | As one line, a failure inside the brackets did not stop the block. The builder ran it under sh and bash from outside any checkout, and both went on. As an assignment it stops. |

**What went wrong on the way.** The check's builder ran the replay
with a relative folder name. The script lost its place and its Git
commands wrote to the settings of the builder's own clone. The
builder restored them, and the script now makes the folder's path
absolute and stops when a folder is missing. Nothing outside that
clone was touched and the patch holds none of it.

**Not verified.** Git other than 2.43.0. GitHub's side of the block:
a real answer with more than 100 check runs, and whether the push
marks the pull request merged. That the block loses its status in a
pipe is the reviewer's run and not repeated. The block's first real
use is the merge of this pull request.
