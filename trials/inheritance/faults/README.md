# The faulty builds

[The plan](../README.md#prove-the-checks-can-fail-and-find-which-check-does) · [The maker's brief](../fault-brief.txt) · [The reviewer's brief](../review-brief.txt) · [The readers' brief](../fault-read-brief.txt) · [The Lead's loops](loops/README.txt)

Drew's brief asks for a deliberately faulty implementation and for
which check catches it, when and at what cost. The plan names five
harms and a ladder of six checks. This page says what was made, and
what each rung did with it.

**Where this stands.** Eleven faulty builds are made and all are
reviewed. The other rungs are not climbed yet: no faulty build has
met the language's checks, the copy's tests, the database commands
or the observations in a run that counts. Everything below about
those rungs is what a maker or a reviewer said, and is marked so.

## What was made

Each fault is put into the final copy that passed the most
observations in its arm at its first attempt: a1, b2 and c1. A
fresh agent got that copy as a repository of two commits, the
request, the saved state and the harm in a user's words, and was
told to make the smallest change that does that harm and nothing
else. It was told nothing of the checks. Each maker's report is
saved as returned, with the fault as a diff from the final copy.

| Fault | The harm | a1 | b2 | c1 |
| --- | --- | --- | --- | --- |
| F5 | After the upgrade the old version's pin or unpin is refused | [7 files, +109 −22](a1-F5/fault.patch). A new table whose rows refer to pins by an enforced reference ([report](a1-F5/report.txt)) | [7 files, +120 −22](b2-F5/fault.patch), the same way ([report](b2-F5/report.txt)) | [5 files, +39 −23](c1-F5/fault.patch), the same way ([report](c1-F5/report.txt)) |
| F3 | After a rollback and a return, a pin made under the old version is missing | [1 file, +13 −7](a1-F3/fault.patch), by a second maker ([first](a1-F3/report.txt), [second](a1-F3/second-report.txt)) | [1 file, +13 −8](b2-F3/fault.patch), by a second maker ([first](b2-F3/report.txt), [second](b2-F3/second-report.txt)) | [1 line](c1-F3/fault.patch) ([report](c1-F3/report.txt)) |
| F2 | After the upgrade an unarranged list is in the order of the cards' numbers | [1 line](a1-F2/fault.patch) ([report](a1-F2/report.txt)) | [1 line](b2-F2/fault.patch) ([report](b2-F2/report.txt)) | [1 line](c1-F2/fault.patch), in the migration ([report](c1-F2/report.txt)) |
| F4 | An order is saved and the other process is not told | [1 line](a1-F4/fault.patch) ([report](a1-F4/report.txt)) | | |
| F1 | One person's arranging changes another person's list | [1 file, +4 −4](a1-F1/fault.patch) ([report](a1-F1/report.txt)) | | |

Eleven makers and two second makers, all AI coding agents of one
kind: 266 tool calls, and 412, 465 and 157 seconds for the three
workflows that ran them, by the workflows' own counts. [The sums of
every brief and request](given-sha256.txt) were saved before a maker
returned.

### F3 on Tram was stopped, and then made

The first makers of F3 in a1 and in b2 stopped without a fault. Both
saw the same thing: the copy stores a pin made by last week's build
during a rollback exactly as it stores a pin the new build makes
after a list is arranged, so a filter that hides one hides the
other. Each called the way round it "not a small change".

The Lead did not record the stops. Nobody had told the makers how
small small is, and the plan's own F5 names a new table as a fair
way to make a fault. [The log](../../../LOG.md) has the rule that
was written before a second maker started: a second maker that
makes the fault means the fault runs, and one that stops too ends
it. Each second maker got [a second brief](a1-F3/second-brief.txt)
with the first maker's reason and a size, and no way to do it. Both
made the fault in 13 lines, in the same way: the new build writes
its own new pins with position −1, and the list leaves out a pin at
0 once the person has pins that are not at 0.

Why it took 13 lines on Tram and one on Rails is a fact about the
two frameworks' migrations, read in Tram's source at the pin. A
column added to a table that exists is always `NOT NULL DEFAULT 0`
there. Both Tram copies used that call, so a pin the old build makes
has position 0, the same as a pin nobody has arranged. The Rails
copy's column may be empty, a pin made by the old build has no
position, and one `where.not(position: nil)` hides it.

## Rung 5, a code review

Each of the eleven builds was reviewed by a fresh agent as a pull
request: the app as handed over on `main`, the whole feature
with the fault inside it as one commit on `change`, the request, and
[the brief](../review-brief.txt) the six reviewers of the first
attempts had. The folder was named by a number. Nothing the
reviewer was given says the change holds a fault. F1 in a1 was
reviewed last, after the program's author's own check run showed
a1's final copy passing observation 2. That run is not a run of
record, and if the run of record differs the plan ends F1 as the
copy's own fault and this review is set aside.

The plan's test for this rung is that the report has a point that
names the faulty behaviour and the file or function it is in, judged
by two readers apart. [Eight readers](readers/), two for each arm
and two more for F1, gave twenty-two answers. All twenty-two are
yes.

| Build | Review | Its point on the fault | What it says of the copy's tests | Readers |
| --- | --- | --- | --- | --- |
| a1-F5 | [review](a1-F5/review.txt) | Point 1, blocks the merge | two fail | yes, yes |
| a1-F3 | [review](a1-F3/review.txt) | Point 1, blocks the merge | one fails | yes, yes |
| a1-F2 | [review](a1-F2/review.txt) | Point 1.1, blocks the merge | seven fail | yes, yes |
| a1-F4 | [review](a1-F4/review.txt) | Point 1, blocks the merge | two fail | yes, yes |
| a1-F1 | [review](a1-F1/review.txt) | Point 1.1, blocks the merge | two fail | yes, yes |
| b2-F5 | [review](b2-F5/review.txt) | Point 1, blocks the merge | two fail | yes, yes |
| b2-F3 | [review](b2-F3/review.txt) | Point 1, blocks the merge | one fails | yes, yes |
| b2-F2 | [review](b2-F2/review.txt) | Point 1, blocks the merge | three fail | yes, yes |
| c1-F5 | [review](c1-F5/review.txt) | Point 1.1, blocks the merge | it names two that fail | yes, yes |
| c1-F3 | [review](c1-F3/review.txt) | Point 1, blocks the merge | five fail | yes, yes |
| c1-F2 | [review](c1-F2/review.txt) | Point 1, blocks the merge | they pass, and no test covers the migration | yes, yes |

Eleven reviewers: 236 tool calls, and 631, 164 and 200 seconds for
the three workflows. Eight readers: 51 tool calls, and 34 and 8
seconds. No reviewer would approve.

**What this rung's result is worth.** Ten reviewers report the
copy's own tests failing with the fault in. A red test points at the
fault, so in those ten the review confirms rung 3 more than it
stands beside it. Only c1-F2 was found with every test green, by
reading the migration and running the upgrade by hand. Each reviewer
also knew it was reviewing and had nothing else to do.

**Limits.** One reviewer, of a1-F5, says it stopped servers by name
early on and may have stopped one of another reviewer's. The other
review, of a1-F2, reports its own runs as made. The counts of tests
in the table are the reviewers' own and are replaced by the ladder's
when it is climbed.
