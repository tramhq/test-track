# The review of pull request 9

[The rule](../../AGENTS.md#keep-it-recoverable) · [How a change reaches main](../../AGENTS.md#how-a-change-reaches-main) · [The check](../../bin/check-handoff) · [Its tests](../../bin/test_check_handoff.py) · [Handoff](../../NEXT.md)

Pull request 9 is the rule that commits here carry an address that
reaches no inbox, the check that holds it and the way a merge is now
made. Two agents reviewed its first version and defeated it in ten
ways. The Lead rewrote the address check and the merge commands
because of what they found. Every point of both returns has an answer
below. The returns and the answers are also in comments on pull
request 9.

A second round followed on the rewritten check and block. Its two
returns and the Lead's decision on each point are on
[its own page](round-2.md).

A last check followed on what the second round built. Its two returns
and the Lead's decision on each point are on [a third page](round-3.md).

## Who reviewed and what each was given

Two AI coding agents, started by the Lead on 14 December 2026 from an
empty folder, each with a brief and a fresh clone from the remote at
`4aa40ad`. [The script that started them](workflow.txt) has both
briefs.

| Return | Who | Did |
| --- | --- | --- |
| [report.txt](report.txt) | A blind reviewer of the first kind | Checked the change's sentences, ran the arrival and merge commands against a stand-in for GitHub, and broke the check 38 ways to see which breaks the tests catch |
| [attempts.txt](attempts.txt) | An agent of the second kind | Tried to get an address past the check, and to make it fail with nothing wrong, in about a hundred ways |

Neither marked a point as blocking. The Lead treated the reviewer's
point 1 and the other agent's defeats 1 to 5 as blocking, because
each ends with something on `main` that cannot be taken back.

## What changed

The first version asked `git log` for each commit's addresses and
trailers and matched them against a pattern. The agents showed that
the question itself could be bent, by bytes in a message, by local
settings and by letters that only look like ours. The second version
asks less of Git.

1. **It reads each commit as Git stored it.** Every commit under
   `HEAD` comes whole from the object store, with replacement turned
   off, and the program follows the `parent` lines itself. No setting
   that changes what `git log` prints takes part. A commit that is
   named and missing ends the check with exit 2.
2. **It reads the whole commit.** The author line, the committer
   line, any other header and the whole message. A name can hold an
   address and so can a line Git does not call a trailer.
3. **It sorts what it finds into three kinds.** A no-reply address,
   an invented one under a name nobody can register, and any other.
   The author and committer lines may hold a no-reply address only. A
   message may also hold an invented one. Letters outside plain ASCII
   never count as one of ours.
4. **A checkout must pin its own address.** A checkout that takes its
   address from the machine fails, even when the machine's is a
   no-reply one today. [The arrival commands](../../AGENTS.md#arriving-with-no-memory)
   pin it.
5. **It asks Git who it would commit as.** The first version worked
   that out from the settings and got the order wrong. The second
   asks `git var` and reads the answer the way it reads a commit.
6. **The merge is one block that stops.** It is made on no branch,
   starts with a fetch, and stops at the first line that fails. A
   stop leaves nothing to undo.
7. **A pushed commit that fails can be accepted in one place.**
   [bin/addresses-accepted.txt](../../bin/addresses-accepted.txt)
   lists commits someone has read, and the rule says who may add a
   line. It is empty.

## What the Lead ran

The Lead wrote and ran these three, so they are self-checks. Each
script takes a checkout and an empty folder and writes nothing
outside that folder.

| Script | Output | What it shows |
| --- | --- | --- |
| [lead-replay.sh](lead-replay.sh) | [lead-replay.txt](lead-replay.txt) | 49 of the reviewers' cases run against the second version, with what the first version did beside each |
| [lead-breaks.py](lead-breaks.py) | [lead-breaks.txt](lead-breaks.txt) | 53 one-line breaks of the second version's address checks. The tests catch all 53 |
| [lead-standin.sh](lead-standin.sh) | [lead-standin.txt](lead-standin.txt) | The merge block from the working rules, taken from the page as written, in ten situations against a stand-in for GitHub |

The table is the first round. The second round extended all three
scripts, and [its page](round-2.md#what-has-been-built) links what
they printed afterwards.

The break script's first run was against 45 breaks and 8 survived.
Each of the 8 got a test, or the line it broke was removed. The
stand-in caught a fault in the Lead's own second draft of the merge
block: joined to the next command with `&&`, it pushed with a check
still running. Case J keeps that on record.

## What the hosted check found

The hosted check failed on the second version, at `3a917e1` and again
at `d39f357`, and the Lead read it only the second time. One test
takes the checkout's address away and expects one problem.
GitHub's runner has a full machine name, so Git there makes an
address up from it, and the check reported that as a second problem.
The Lead's machine has a one-word name. Git refuses to commit there,
so the test passed. Every self-check above ran on that machine.

`9b17197` gives one answer on both. What a pin would cure is part of
the one message about the missing pin, which says where Git would
take the address from as things stand. A test stands in for a machine
that makes an address up, and the 71 tests also pass on this machine
under a full name. Reading the messages for it showed two more
faults, both fixed there:

* A name that holds an address was reported with advice to change
  the address setting. It is now a problem of its own and names where
  the name comes from. This is defeat 4 below, which the first
  rewrite closed with the wrong advice.
* A setting given in the environment for every Git command comes
  before the checkout's own, and the advice ignored that. A checkout
  is now pinned when its own settings hold an address, whatever else
  is set, and what Git would write is judged apart.

## The reviewer's points

The numbers and the weights are the reviewer's.

| Point | Weight | Answer |
| --- | --- | --- |
| 1 | UNCLEAR, a wrong action on `main` | Right. The seven commands could leave two merges on `main` and had no way back. They are gone. [The block](../../AGENTS.md#how-a-change-reaches-main) makes the merge on no branch after a fetch. Stand-in case F runs it twice and gets one merge. Case B moves `main` first: the block stops, and after `main` is merged into the branch it makes one merge. |
| 2 | NOTE | Right, and it was the centre of the request. A checkout with no address of its own passed whenever the machine supplied a no-reply one. Now it fails and says which settings it would have leaned on. Replay P21 and I22. Tests `test_checkout_with_no_address_of_its_own` and `test_checkout_that_leans_on_the_machine`. |
| 3 | NOTE | Right. The block runs under `set -e`. It stops when a hosted check has not succeeded (cases D and D2), when the checkout has uncommitted changes (E) and when the checkout has pinned no address (I). The comparison with GitHub's own merge is gone. The block asks instead that `main` is inside the branch, and then confirms that the merge has exactly the files the hosted checks ran on. |
| 4 | WRONG ANSWER | Right. The check now names where Git takes the address from and gives the advice for that place. For a variable it says no setting comes before it. Replay P17 and P18 follow the printed advice and end in a pass. |
| 5 | WRONG ANSWER | Right. The whole message is read, so a line written as a trailer counts whether or not Git reads it as one. Replay T13, T7 and T20, which are the reviewer's P02, P04 and P03. Tests `test_address_with_its_name_in_quotes` and `test_line_written_as_a_trailer_that_git_does_not_read_as_one`. |
| 6 | WRONG ANSWER | Right. The old guard counted the same cut history twice. The program now follows parents itself and exits 2 at the first one the clone lacks. Replay P11. Test `test_history_cut_short_cannot_answer`. |
| 7 | WRONG ANSWER | Right. An at sign now counts only with a name before it and a dotted site after it whose last part is letters. A version, an action's tag, a scoped package, a link and a full stop after an address pass. Replay P05, P07, P08, T11, T17, T19 and T18. One shape still fails, and should: a handle on another server, `name@server`, is written exactly as an address is. Replay P08+. P08 itself passes because its sites are invented ones. |
| 8 | NOTE | Right. Each break it lists has a test now, or the code it broke is gone: a look-alike in the setting (`test_checkout_pinned_to_an_address_that_only_looks_like_one`), `committer.email` unread (`test_setting_for_the_committer_alone`), two trailers of different kinds (`test_second_trailer_beside_a_good_one`), a merged side branch (`test_commit_on_a_merged_side_branch`), a mailmap (`test_mailmap_does_not_hide_a_commit`), no commit yet (`test_checkout_with_no_commit_yet`). The order Git reads settings in is no longer written into the program, so the two breaks of that order have nothing to break. [lead-breaks.py](lead-breaks.py) is the same exercise on the second version. |
| 9 | FALSE in part | Right. The sentence is gone with the comparison it explained. Its case G, a Lead whose own `main` holds unpushed commits, no longer touches the merge: the block merges from `origin/main`, pushes the right merge, and its last line stops with the checkout marked two commits ahead. Its case D, a branch that gains a commit after the Lead's fetch, cannot be closed by a program on the Lead's side. The block names the branch's last commit once and asks about the checks on that one, merges that one and compares with that one. A commit pushed later is not merged. |
| 10 | UNCLEAR | Right. The command that printed two addresses and left the choice open is gone. The rule says an agent pins the address its tool brings, and the third arrival command does it. A person pins their own account's. `git config user.useConfigOnly true` is in the rule. |
| 11 | UNCLEAR | Right. The working rules now name the three kinds. A message from the check says what to do next and sends the reader to the rules only for who may accept a commit. |
| 12 | UNCLEAR | Right. When the failing commit is the merge GitHub made for a hosted check, the message says so, says no clone holds it, and says not to use GitHub's button. The working rules say it too. Replay 12. Test `test_merge_github_made_for_a_hosted_check`. |
| 13 | FALSE in part | Right. Of the seventeen tests, thirteen broke something and four asserted a pass. [The log](../../LOG.md) is not edited. Its entry on this review corrects the sentence. |
| 14 | NOTE | Right, and the rule was at fault. Putting a branch's name on `main` takes a pull request, which is the thing being named. The rule now says what to do when nothing else is open to carry the name: name the branch in its own first commit and open its pull request with the first push. An arriving Lead already compares the open pull requests with the handoff. |
| 15 | NOTE | True. That commit added the script that started the review and nothing else. |
| 16 | NOTE | Kept. The program has to spell an address to know it, and the same address ends most commits here. The rule on product names covers pages and saved reports, which still hold none. |
| 17 | NOTE, found true | One leak it found is closed. The first version printed the path of the settings file, and a path can hold an address. The second prints the kind of settings, such as `global`, and never a path. |

Three of its unchecked items need a word.

* **"No record of which six" breaks the Lead made by hand.** Right.
  They were not written down and cannot be now. The breaks of the
  second version are a script.
* **A dependency bot's sign-off address**, which the reviewer gave
  from recollection. No such bot is set up here. If one is, its
  commits fail until someone reads its address and either lists it at
  the top of the program or accepts the commits in the register.
* **Whether the two exact no-reply addresses reach no inbox.** Not
  shown by anything here. It is taken from what their owners call
  them.

## The attempts

The numbers are from the list of defeats in [attempts.txt](attempts.txt).
A defeat is an address the check let through. An alarm is a failure
with nothing wrong.

| Defeat or alarm | Answer |
| --- | --- |
| 1 and 2, bytes in a message that end a record early | Closed. A commit is read whole, at the length Git gives for it, so no byte in it can end it. Replay C4 and C3. |
| 3, a letter that only looks like one of ours | Closed, in the setting and in a commit. The kinds are compared as plain lower-case ASCII, and an address with any other letter is none of them. Replay 21. Test `test_letter_that_only_looks_like_one_of_ours`. |
| 4, a name that is an address | Closed. The author and committer lines are read whole. For the checkout, the name Git would write is judged apart from the address, with advice of its own. Replay 13 and 14. |
| 5, a name part in quotes | Closed. Replay T13 and T14. |
| 6, a hook that adds an address to the next commit | Open, and it stays open. A hook is a program the checkout runs. A check made before the commit cannot know what it will add. The commit fails the check once it exists, and the rule says to run the check after committing and before each push. Replay I19. |
| 7, no address set and a machine with a full name | Closed by the pin. A checkout with no address of its own fails whatever the machine is called. Replay I22. |
| 8, headers written by hand | Closed. Every header line is read. Replay 17 and 16. |
| 9, an address in the text of a message | Closed. The first version left message text unread on purpose. The second reads it, and lets an invented address pass there so that a message can still give an example. Replay T6, T7, T9, T16 and T20. |
| 10, local state that hides a commit | Closed. A replaced commit, a graft and two settings no longer change what is read. Replay R4, R7, L1 and L2. |
| 11, a crash on bytes that are not text | Closed. Bytes that are not text are read as unknown letters. An odd byte in a name or a message passes. Replay C14- and L3. Inside an address it now fails as an address, with exit 1 and no crash, for the reason under 3. Replay C14 and C12. |
| 12, a control character alone | Closed. Replay C1. |
| 13, a link or a package with an at sign | Closed. See the reviewer's point 7. |
| 14, failures over a setting Git would not have used | One closed, three changed. An address in brackets passes, since Git strips them. Replay 23. The other three still fail, and each for one true reason: the checkout has pinned no address. Replay I16, I21 and I15. |
| 15, an empty address | Changed. A commit with an empty address passes, because nothing can be sent to it. Replay 20. A checkout pinned to an empty address fails before it commits. Replay I18. |

Four things it recorded as held are worth a line, because the second
version treats them differently.

* **A commit on another branch, a tag's author and a note** are still
  not read. The check reads what is under `HEAD`. Another branch is
  read at its own pull request. This repository has no tags and no
  notes.
* **A no-reply address with a full stop after it** passes now. The
  full stop is not part of the address.
* **A link with a user part**, T18, passes now.
* **A commit with no author line**, 19, passes now. The check reads
  addresses. It does not judge whether Git thinks a commit well
  formed.

## What stayed open

* **A hook can add an address the check sees only afterwards.**
  Defeat 6.
* **Commits that are not under `HEAD`.** A branch nobody has opened a
  pull request for is public and unread.
* **Text that is written like an address and is none.** A handle on
  another server, a list or a package named like one. It fails, and
  the register is how it passes.
* **Any name at `users.noreply.github.com` passes.** The check cannot
  tell whose it is.
* **What GitHub does on its side.** Neither agent nor the Lead could
  open GitHub's documentation from this session. What its merge
  button writes when an account's privacy setting is off was never
  seen, and nobody here will try it. What GitHub shows when a branch
  gains a commit after the block's fetch is from reading the block
  and not from a run.
* **The merge block has run against a stand-in only.** Pull request 9
  is its first real use. The pull request's last comment says how it
  went.
* **Other systems.** Everything ran on Linux with Git 2.43 and Python
  3.13. The hosted checks use what their runner brings.
* **The pin belongs to a checkout.** The Lead cannot set it in anyone
  else's clone. The check says so on the first run there.
