# The blind review of pull request 14

[The trial](../../README.md) · [The finding](../../../../findings/005-arranged-pins.md) · [The pull request](https://github.com/tramhq/test-track/pull/14) · [The review of the plan](../README.md) · [The check of the rebuild](../rebuild/README.md)

Pull request 14 brings the whole inheritance trial and finding 005
to `main`. Six reviewers each read one part of it. Each was an AI
coding agent that had seen nothing of the work, made its own clone
from the public repository at the pull request's commit `048b3bd`
and was asked for defects with evidence. Three more agents then tried
to refute the reports, two reports each. This page says what each
found and what was done about every point.

The reviewer who was asked to run the finding again worked first and
alone, because the run it makes refuses to start on a busy machine.
**The other five reports and the three checks are not back as this
is written.** Their sections are added when they are.

## Run it again

[The report](rerun.txt), as it came back. The reviewer was given the
finding's section "Run it again" and [the rebuild page](../../rebuild.md)
and nothing else. The trial's own folder had been moved out of the
way, so the reviewer made `/home/user/inherit-judge` itself, as the
page says.

**What it did.** The script in a second. The check of the trees: 26
of 26 the same. The gems in 16 seconds. The Go modules from the
machine's full cache, and again from an empty cache of its own in 7
seconds. Then two short runs by the program of commit `27f59a6`, one
of the final b1 in 8 seconds and one of the final c2 in 378.

**What it found.** For both copies the lines `program:`, `inputs:`
and `copy:` are the same as the saved run's, and so is every verdict
the short run makes: observations 1, 12 and 13 pass, as they did.
Only the lines for the time and the load differ. These are the first
runs made from a folder built from the repository alone, and the
run of c2 is the first on gems that the page's block installed.
[The two runs' small files](rerun-runs/) are saved beside the report:
`verdicts.txt`, `summary.tsv` and `running-time.txt` for each.

No step failed. The reviewer raised five points, all of them about
what the two pages leave a reader to guess.

| # | The point | Done |
| --- | --- | --- |
| 1 | The page calls the short run "observation 1 alone". The program makes observations 12 and 13 straight after it, so the new file has three verdicts. | The page says so now. |
| 2 | The page says Ruby 3.3.6 carries Bundler 2.5.22. On the trial's machine `bundle -v` prints 4.0.18, which hands over to the lock file's 2.5.22. Run as root, Bundler opens with a warning. | Both are on the page under what must be installed. |
| 3 | The finding's block ran the script from the default branch, where it is not yet. The page's block checked out the branch, which may not last. | Both blocks now check out the branch only when the script is not in the checkout, and the page says that `main` holds it from the merge. |
| 4 | The page gives 46 seconds for b1 and no time for arm C, whose short run took 378 seconds and prints nothing for minutes. | The page gives both times and says why arm C is slow. |
| 5 | The run refused once at a load of 0.79, which the reviewer's own download of the Go modules had made. The page did not say to wait. | The page says the blocks raise the load and what to wait for. |

The reviewer also read what the page had left unrecorded: the
browser Python on the trial's machine is Python 3.13.18, and
`/usr/bin/google-chrome` there is a small script that starts the
Chromium a Playwright install brings. Both are on the page now.

**What this does not show.** Both runs are short. No whole run, no
first attempt and no faulty build was judged from the rebuilt
folder. Neither short run starts a browser, so the browser's set-up
is untried by them. The program built b1 from the machine's own Go
module cache and not from the one the reviewer filled from empty.
The machine's Bundler cache existed before the gems were installed.
Nobody has followed the page as a user other than root, or on a
machine where `/home/user` has to be made first.
