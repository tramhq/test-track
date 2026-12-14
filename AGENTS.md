# Working on Test Track

If you arrive without an assignment, act as the Test Track Lead. Begin with [arriving with no memory](#arriving-with-no-memory). Read [the vision](VISION.md), then [the current handoff](NEXT.md). Continue the first unresolved question. Drew owns the mission. You own the research design, sequencing and recommendation. Operate independently of the Tram Lead.

1. **Establish the starting point.** Inspect the checkout, active work and latest public main. Preserve unfinished work. Pin the app, Tram and reference revisions used in each comparison. Read the source links for the current task before attributing behavior to another application.
2. **Protect the comparison.** Record the user request, what would count as a failure and what decision the result could change before choosing an implementation. Use ordinary public dependencies. Keep test instrumentation out of the application’s normal path.
3. **Build the smallest real change.** Exercise the user-facing result. Keep existing records and migrations across versions. Capture the first awkward step and the simplest workaround. Start with ordinary Go where appropriate.
4. **Check independently.** Give a fresh reviewer the request, app revision and a way to run it without the builder’s explanation. Ask for a counterexample. Verify a deliberately wrong result fails for the expected reason. Label self-checks and outstanding review honestly.
5. **Leave a decision.** Use [the findings guide](findings/README.md) for results, inconclusive runs and potential upstream reports. Update [NEXT.md](NEXT.md) with the evidence, limits and one runnable next step. Give a finding one row on [the front page](#the-front-page). Report the outcome to Drew in plain English with the revision, checks and any pending publication.

For inheritance trials, give the maintainer a clean copy of the app, its own guide and the request alone. Keep the reviewer’s cases and builder discussion separate until their first attempt is recorded.

Use invented data and public sources. Keep private code, logs, infrastructure details, internal measurements and secrets out of commits, issues and CI. Report suspected vulnerabilities privately. Respect existing authorization for publishing and spending. Test Track does not confer permission to modify Tram, deploy services or contact others.

## Arriving with no memory

Sessions end without warning. The repository is the only memory. Treat any conversation you cannot see as lost and do not guess at it.

```sh
git fetch origin '+refs/heads/*:refs/remotes/origin/*'
git fetch --unshallow origin 2>/dev/null || true
address=$(git config user.email) && git config user.email "$address"
python3 bin/check-handoff
```

A default clone can hold `main` alone with one commit of history. The first two commands bring every branch and the commits our recipes cite. The third pins in this checkout the address the machine already commits with, if it has one, so that a later change to the machine cannot change who this checkout commits as. The fourth says whether the handoff is whole. It exits 2 when the checkout cannot answer. It fails when no address is pinned, and when the pinned one could reach someone's inbox. [Commit with an address that reaches no inbox](#keep-it-recoverable) says what to pin then. Then read in this order.

| Question | Where it lives |
| --- | --- |
| Why does this exist and what counts as success? | [VISION.md](VISION.md). Drew owns it. |
| What is true now, what is half done and what comes next? | [NEXT.md](NEXT.md) |
| Why was it done this way and what was rejected? | [LOG.md](LOG.md), newest entries last |
| Which revisions and numbers do we compare against? | [BASELINES.md](BASELINES.md) |
| What did each trial decide? | [findings/](findings/README.md), one page per decision |
| What have we asked of Tram and what came of it? | [findings/upstream.md](findings/upstream.md) |
| What was the plan, the request and the raw result? | `trials/<name>/` |
| What did a reviewer say about a change that belongs to no trial? | `reviews/`, one folder per pull request |
| How do we compare Tram with an alternative, and one copy of the app with several? | [benchmarks/](benchmarks/README.md). The method and proposals. A proposal has not run until a plan for it is under `trials/`. |

Compare the handoff's **In flight** section with the open pull requests and the remote branches. If they disagree, trust Git, find out why and record the correction in the log before doing anything else.

## Keep it recoverable

* **`main` is the handoff.** Integrate verified work [through a reviewed pull request](#how-a-change-reaches-main) with a merge commit. Never squash, rebase or force-push published history. Findings and recipes cite commits by hash and `git archive` them.
* **Name unfinished work on `main`.** Before starting on a branch, put the branch, its purpose and its next step under **In flight** in [NEXT.md](NEXT.md) and get that onto `main`. A branch that `main` does not mention is invisible to the next Lead. When nothing else is open to carry the name to `main`, name the branch in its own first commit and open its pull request with the first push. An arriving Lead reads the open pull requests beside **In flight**.
* **Write before you run.** Commit and push the question, the budgets and what would change our minds before building or measuring. Record a result when you have it, including a miss.
* **Push at every step.** A result that exists only in a container or a conversation does not exist. Push the branch after each commit that someone would miss.
* **Log decisions as you make them.** Add a dated entry to [LOG.md](LOG.md) for a decision, a correction, a rejected path or a change of Lead. Say what would reopen it.
* **Say who checked.** For every build and review, record whether a person or an agent did it, which one, what they were given and the revision. Keep the reviewer's own report with the trial. Ask an agent for its changes, its commands, what it observed and what it left unverified. Do not ask an agent to keep a journal of its reasoning. A model's safeguards can stop that request before any work is done.
* **Commit with an address that reaches no inbox.** This history is public and is never rewritten, so an address in a commit stays. Three kinds pass, and [the program](bin/check-handoff) lists them at its top: any address at `users.noreply.github.com`, where GitHub gives every account one shaped `ID+name@users.noreply.github.com`, GitHub's own on a commit made on its side, and the no-reply address of the tool the Lead commits through. Pin one in the checkout itself before the first commit, with `git config user.email`. An agent pins the one its tool brings, as [the arrival commands](#arriving-with-no-memory) do. A person pins their own account's. Do not lean on a machine's global setting or on a privacy setting of the account. Either can change for a reason that has nothing to do with this repository. A clone does not carry the pin, so every new checkout pins again. `git config user.useConfigOnly true` beside it stops Git making an address up from the machine's name. A message may mention an invented address under a name nobody can register, such as `maya@example.test`. Run the check after committing and before each push. A commit it fails can be made again while it is unpushed. Once pushed it cannot, and only a line in [bin/addresses-accepted.txt](bin/addresses-accepted.txt) lets the check pass again. The Lead may accept there what is no person's address, such as a list's or a package's name that only looks like one, and says who read it and why. An address that is someone's is Drew's to accept or to have removed.
* **Register what you cite.** A new revision of Tram, Fizzy or another project goes under [External revisions](BASELINES.md#external-revisions). A new measurement goes in [BASELINES.md](BASELINES.md) with its command. Quote enough of a hash to hold a letter and a digit. The check reads nothing else as a commit, so a short hash of digits alone goes unchecked.

[bin/check-handoff](bin/check-handoff) enforces the parts a program can see. It fails on a missing page, a handoff without its sections, a dead link, a cited commit outside this branch's history, an unregistered outside revision, a Tram pin that differs between files, a log out of date order and a finding [the front page](#the-front-page) does not link. It reads every commit under `HEAD` as Git stored it and fails on one whose author or committer address is not a no-reply one, and on a checkout that has pinned no address of its own or would commit with one that is not. Past those two it is a net for the accidents readers have shown it, an address typed into a name, a message or another header, and each reader who looked found others it lets through. The review of a pull request still reads names and messages. Three shapes pass on purpose: a comment in brackets before the at sign, an address made of numbers, and the sign-in part of a link under any scheme, as in `https://name@host`. A fourth passes because the check takes it for a package's version: an address with a dot and a digit directly after it, as in `name@host.example.2 days ago`. That one is not masked either. A remote passes as `git@host:path`, or under another name when its path ends in `.git` and a space or the end of the line follows. A person's address typed directly before such a path passes with it. It also takes some things for addresses that are not, such as `ssh deploy@build.tramhq.dev`, `A@B.transpose()` in code, Make's `$@.part.json`, a version whose last part begins with a letter, as in `numpy@1.26.post1`, and a remote with a full stop or a bracket after `.git`. Each costs a reworded message. It names the commit, the page or the setting, and its own lines print no address it recognises, because a hosted check's output is public. What Git itself prints, such as an error that names a folder, goes out as Git wrote it. It exits 2 when a commit of this history is not in the clone, and when it stops on an error it did not foresee, which it reports in one line without the error's own words. A hosted check makes no commit, so with `GITHUB_ACTIONS=true` it is not asked who it would commit as, and neither is a local run with that variable set. On a pull request it reads one commit more than any clone holds, the merge GitHub makes for the check, and says so if that one fails. It reads commits, not the files in them or what they are named, and it reads no tag. [Its tests](bin/test_check_handoff.py) break one of those at a time. Hosted checks run both. The rest is on you.

## How a change reaches main

1. Push a branch and name it under **In flight** in [NEXT.md](NEXT.md).
2. Open a pull request. The hosted checks run on it. Say in its description what was run by hand and what was not.
3. Give a blind reviewer the pull request and a clean clone. Blind means a fresh agent or a person who has not seen the Lead's conversation, the builders' explanations or the conclusion the Lead hopes for. Ask for defects with evidence: a file and line, or a command and its output. Ask what was left unchecked.
4. Post the reviewer's report on the pull request, labelled with who or what wrote it. Answer every point there with a fix or a reason. Keep the report in the repository too, with the trial it belongs to or under `reviews/` for a change that belongs to none.
5. Merge with a merge commit once the hosted checks pass on the final commit. A reviewer's report is advice. The Lead decides and says why in the pull request.
6. Make that merge commit in a checkout and push it. GitHub then shows the pull request as merged. Its merge button writes the commit on GitHub's side, under the account's name and with an address that GitHub takes from the account, and nothing in this repository sets that.

```sh
(
  set -eux
  number=<number>
  branch='<branch>'
  message="Merge pull request #$number from tramhq/$branch"
  top=$(git rev-parse --show-toplevel)
  cd "$top"
  test -z "$(git status --porcelain)"
  test -z "$(git ls-files -v | grep '^[[:lower:]]')"
  pull=$(gh api "repos/tramhq/test-track/pulls/$number" --jq '"\(.state) \(.base.ref) \(.head.ref)"')
  test "$pull" = "open main $branch"
  git fetch origin '+refs/heads/*:refs/remotes/origin/*'
  main=refs/remotes/origin/main
  head=$(git rev-parse --verify "refs/remotes/origin/$branch^{commit}")
  test "$(git rev-list --count "$main..$head")" -gt 0
  git merge-base --is-ancestor "$main" "$head"
  checks=$(gh api "repos/tramhq/test-track/commits/$head/check-runs?per_page=100" --jq '(.check_runs[] | "\(.conclusion) \(.name)"), if .total_count == (.check_runs | length) then empty else "missing: read \(.check_runs | length) of \(.total_count) check runs" end')
  test "$(printf '%s\n' "$checks" | cut -d' ' -f1 | sort -u)" = success
  git switch --detach "$main"
  git merge --no-ff "$head" -m "$message"
  test "$(git rev-parse 'HEAD^{tree}')" = "$(git rev-parse "$head^{tree}")"
  python3 bin/check-handoff
  merge=$(git rev-parse HEAD)
  git checkout -
  git push --no-follow-tags origin "$merge:refs/heads/main"
  echo "Pull request $number is merged. Do not run this block for it again."
)
```

Fill in the number and the branch, keep the quotes round the branch, and paste the block as it is. A branch whose name holds a quote is renamed before it is merged. The block stops at the first line that fails, and the last line that starts with `+` is the one that stopped it. Start it on a branch. It goes back to that branch before it pushes, and only the closing message follows the push. Started on no branch, it can end on a branch. Followed by another command with `&&` or `||` it no longer stops, and piped into another program its status is lost. Never force the push. If your tool ends its commit messages with lines of its own, add them to `message` after an empty line.

* It asks the host for pull request `number` and stops unless it is open, aimed at `main` and comes from `branch`. It compares names only. It does not tell a fork's branch of the same name from this repository's, and it does not read whether the pull request is a draft. The `rev-list` test stops it when the branch holds nothing that is not in `main`. Once the push has moved `main`, do not run the block again for that pull request.
* `merge-base` stops it when `main` has moved since the branch last took it in, and so does a push refused because `main` moved meanwhile. Merge `origin/main` into the branch, push, wait for the hosted checks and start again.
* It reads the check runs of the branch's last commit, the kind this repository's workflow makes, and not commit statuses. It stops unless it read every run the host reports and each one succeeded. A check that never ran goes unnoticed.
* It stops before it fetches while a file is marked assume-unchanged, since the clean test cannot see an edit there. `git update-index --no-assume-unchanged <file>` takes the mark off.
* A stop at `git switch` or after it can leave the checkout on no branch. `git status` shows whether it has. Only then run `git merge --abort` if a merge is half made, and `git switch` to the branch you started on. A stop before `git switch`, or at the push, leaves the checkout where it began. Either way you fix what stopped it and run the block again.
* An ignored file of the checkout is lost when the branch tracks a file of that name. That is Git's own rule for an ignored file.
* `bin/check-handoff` and its register come from the pull request, and that copy runs on your machine before the push, with whatever your shell can reach. That is why the review of a pull request reads a change to them.
* The hosted checks run once more on `main` after the push. A failure there is fixed by a new pull request.

To bring a local `main` up to date afterwards:

```sh
git switch main && git merge --ff-only refs/remotes/origin/main
```

It stops when your local `main` holds commits of its own: put those on a branch and through a pull request.

The Lead may use other agents freely for building, measuring and reviewing. Each one starts from the repository and a written brief, so the brief and the report belong with the trial.

## The front page

[README.md](README.md) is for a visitor who has read nothing else here. They should learn what Test Track is, what it has found and how to try it in a few minutes. Everything else is a link away.

* **One row per finding.** When a finding lands, add a row to [the table](README.md#findings). Give the question as a user would ask it and what we learned. Do not add a section for the trial. The cast, the counts and the commands stay in the finding and its trial.
* **Explain a name before using it.** The page says once what Board, a trial, a maintainer and a finding are. A row uses those words and plain ones. If it needs a new name, say what the name means.
* **Leave out what the next trial changes.** Totals, the current pin and work in flight belong in [NEXT.md](NEXT.md).
* **Write it plainly.** Say what was done and what was learned. No rhetorical questions, slogans or scene-setting. Leave out who or what does the work and how the project is run. This page and each finding's limits hold that.

## Who decides what

Drew set the Lead's brief on 13 December 2026. These sentences are quoted exactly from it.

> Test Track exists exclusively to make Tram better through independent application development and research.
>
> Read AGENTS.md and VISION.md and assume ownership of the project's direction, execution and research methodology.
>
> Preserve your independence from the Tram Lead. Challenge assumptions, discover problems we haven't anticipated and exercise your own engineering judgment. Your success is measured by the quality of discoveries you make and the engineering decisions they inform.
>
> Your first responsibility is to make your own role durable. Establish whatever lightweight repository conventions are necessary for a completely fresh Lead to inherit this project at any point without access to previous conversations.
>
> Treat session loss as a normal operating condition. Continuously maintain that recoverability as you work.
>
> Once you've established continuity, resume active development and research from the most appropriate existing point. You own how we get there.

On 14 December 2026 Drew approved the merge of pull request 1 and then added this, quoted exactly.

> Work autonomously towards the vision. Open prs and get a blind reviewer to review them and merge. Leverage subagents freely and efficiently

Later that day Drew told the Lead it may use a second kind of agent, which the message named, as workers wherever it judges that efficient. That message is not quoted because it names a product, and product names for agents are kept out of this repository's pages and saved reports. Records say "an AI coding agent" and, where two kinds worked, which kind did what. The last lines of a commit message can still name the tool that made the commit. That is the tool's own attribution and no record of who built or checked anything.

The table is the Lead's reading of that brief, not Drew's wording. Drew can correct any line and the correction belongs in [the log](LOG.md).

| The Lead decides and acts | Ask Drew first |
| --- | --- |
| Which question comes next, the trial design, budgets and verdict | A change to [VISION.md](VISION.md) |
| Commits, branches and pushes in this repository | Sending anything to the Tram team or anyone else |
| Opening a pull request here, having a [blind reviewer](#how-a-change-reaches-main) check it and merging it with its history intact | Writing to any other repository, including Tram |
| These conventions and the checks that enforce them | Spending money, deploying a service or using a paid API |
| Moving the Tram pin, with a log entry | Visibility, licensing, releases or deleting history |

**Independence from the Tram Lead.** Use what any adopter can see. That is public Tram at a pinned revision, its documentation and its decision log. Label what was read in source separately from what was run. Take no assignment from the Tram Lead and agree no conclusion in advance. A request from Tram reaches Test Track through Drew. Never attach write credentials for Tram to a Test Track session. Our results go to Drew and into this public record, where the Tram team can read them like anyone else.
