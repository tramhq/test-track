# Making the trial's folders again, 15 December 2026

[The rebuild page](../../rebuild.md) · [The script](../../kit/rebuild.sh) · [The tree check](../../kit/check-trees.py) · [The script that started both agents](workflow.txt)

The trial's runs judged folders that were on the Lead's machine and
not in this repository. A finding nobody else can run again is worth
less, so the Lead asked one agent to write a script and a page that
make those folders from the repository alone, and a second to follow
the page as a stranger would.

**Who.** Two fresh AI coding agents of the second kind, one after
the other, started from an empty folder by [this script](workflow.txt).
They made 84 tool calls between them in 714 seconds. Each cloned the
repository from the remote. Each was allowed to read the Lead's
folders, to compare with, and to change nothing in them. Neither ran
the judging program, a server or a test suite.

| File | What it is |
| --- | --- |
| [build.txt](build.txt) | The first agent's return: the patch it made, its comparison of all 26 trees, which commands of the page it ran and what cannot be made again |
| [verify.txt](verify.txt) | The second agent's return: the page followed from a fresh clone, the 26 trees compared again by a hash program of its own, the script read for ways to pass wrongly, and sixteen things to change |

The returns are as they came, with a last line break added, but
for one line of the second. It quoted the pattern it had searched
the two files for, and the pattern wrote out about thirty names of
companies, products and models. This repository keeps such names
out of its saved reports. A reviewer of pull request 14 found the
line, and the Lead put words in square brackets in the pattern's
place. The line as it came is in the branch's earlier commits, which
are not rewritten. The second search, for the names of eight large
companies, is left as it came. None is the name of a product for
agents. The return's next line calls one of the eight a company that
makes AI tools, and another is where this repository lives.

## What stands

* **All 26 trees come out the same**: the three apps handed over,
  six first attempts, six final copies and eleven faulty builds.
  Both agents compared each with the Lead's folder by `diff -r` and
  by file modes, and held each against the sixteen characters its
  saved run prints. The three apps handed over have no saved run, so
  theirs are held against the Lead's folders alone, and [a small
  file](../../kit/handed-hashes.txt) keeps them.
* **The script needs no network** and ran in about a second.
* **The gems and the Go modules** were each made by the page's block
  by both agents.
* **Neither agent made a run of record from a rebuilt folder.** They
  were told not to. The reviewer of pull request 14 later made
  [two short ones](../pr14/README.md#run-it-again).

## The sixteen things to change, and what was done

All sixteen are made, in the commit that added this page.

| # | What the second agent found | Done |
| --- | --- | --- |
| 1 | A patch that is not there was skipped without a word. With a final patch missing, a copy came out equal to its first attempt and the script could end with exit 0. The agent showed it on a commit of its own | The script now stops when a patch is not there |
| 2 | The branch did not hold the script when the agent cloned it | The page says to check the checkout, and that the script reads every patch from one named commit whatever the checkout holds |
| 3 | Four more scripts name the folder of the faulty builds | The page names them |
| 4 | The trial's gem folder held 14 more gems, not 17 | Corrected |
| 5 | "Reads that folder and nothing else" left out the Python, Chrome and the module cache | Reworded |
| 6 | No version of Chrome or of the browser's Python | The page gives the Chromium the saved runs name, and says the Python is not recorded |
| 7 | "A newer `go` command fetches it": an older one did | Reworded |
| 8 | Bundler is not fetched. Ruby carries it. The block writes a cache in the home folder | Reworded |
| 9 | The script needs Git 2.28 or later | The page says so |
| 10 | `OUT/repo` is not the folder the trial's program read, only the part it reads is the same | The page says so |
| 11 | No block installs Chrome | The page says it is installed by hand |
| 12 | Arm B's two patches are applied another way than the page said | The page and the script's comment say how |
| 13 | Nothing said what to do after the script stops part way | The page says to remove the folder |
| 14 | The list of tools named one that is not used and left out three that are | Corrected |
| 15 | `mkdir -p` could make folders outside the one asked for | The script now stops if the parent is missing |
| 16 | "Under a second": it took 1.01 | Reworded |

The Lead made one more change that neither agent asked for. The page
held six hashes that are not commits, and [the check of this
repository](../../../../bin/check-handoff) reads any such word on a
page as a commit. The tree check is now [a file](../../kit/check-trees.py)
the page runs, and the three hashes of the apps handed over are in a
text file beside it. The Lead ran the changed script and the check
afterwards: about a second, and 26 of 26 the same.

## Limits

* **The second agent was not blind to the first.** It followed the
  first agent's page and saw its patch. It made its own clone, its
  own folder and its own hash program.
* **Both compared with the Lead's folders on the Lead's machine.**
  On another machine there is nothing to compare with but the saved
  lines, which is what the tree check uses.
* **The gems are the weak place.** The folder the Rails arm ran on
  was copied from its builder's and held more than the lock file
  asks for. Whether a run of arm C gives the same lines on gems made
  from the lock file is untried.
* **Two agents of one kind, and no person.**
