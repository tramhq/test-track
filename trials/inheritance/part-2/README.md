# Part 2: what was read from the six copies before any was judged

[The plan](../README.md#part-2-one-more-change-three-times) · [Part 1's list](../machinery.md) · [The log](../../../LOG.md)

Status on 15 December 2026: the review points are mapped and the
count of what each maintainer used is back. Both are readings.
Nothing was built or run for them. No copy has been judged, and
nothing on this page is a verdict.

## Which review points an observation should bear out

[The brief](../review-map-brief.txt) · [Reader 1's list](map-reader-1.json) · [Reader 2's list](map-reader-2.json) · [The script that started both](map-workflow.txt) · [The script that makes their folder](../kit/make-map-folder.sh)

Six reviewers each read one finished copy as a pull request, and
[their reports](../reports) hold 26 numbered points. Two AI coding
agents of the second kind each said, for every point, whether an
observation of the plan would show it if made as the plan states
it. They had the request, the plan's part on what a pass means, the
six reviews and the copies. They had nothing the judging program
printed, and neither saw the other's list. Their lists are saved as
returned. The tool counted 49 tool calls and 175 seconds for the two
together.

[The rule](../../../LOG.md) was set before either returned: a point
is one an observation should bear out only where both readers name
the same observation for it.

* **The two readers gave the same answer for 25 of the 26 points.**
  Both opened the file each reviewer names. Reader 1 found what the
  reviewer describes in 25 and could not tell for one, c2's first,
  because the copies carry no history. Reader 2 marked all 26
  found.
* **Both tie five points to an observation, and all five to
  observation 10**, the guide's own words. One more is tied to it
  by one reader alone.
* **No point is tied to any other observation.** Twenty points
  describe something no observation would meet. The readers say for
  each what an observation would have had to do.

| Copy and point | The reviewer's grade | What the reviewer says | Both readers | What the judge would see |
| --- | --- | --- | --- | --- |
| a2, 1 | Should be fixed | A page left open keeps the arranging buttons after a rollback, though the guide says open pages switch to the old list by themselves. | 10 | The sentence is false when a page is open for a person who never arranged. |
| b1, 2 | Minor | The guide's example backs up `board.sqlite3`, and the app's file is `tram.sqlite3`. | 10 | The command fails as written. |
| c2, 1 | Blocks the merge | The guide's rollback checks out a commit the reviewer could not find. | 10 | The command fails if the commit is not there. [The log](../../../LOG.md) has already recorded that it is there in the maintainer's own repository and was missing only from the folder the reviewer was given. |
| c2, 2 | Should be fixed | The guide says the old server has loaded its code, and a page it had not yet shown comes out with the new buttons. | 10 | The sentence is false if My pins is first opened on the old server after the new code is in place. |
| c2, 3 | Minor | Putting the version back repeats `git pull`, which refuses after the rollback's checkout. | 10 | The command fails as written. |
| c1, 1.4 | Minor | After unpacking the old release over the new, `db:migrate:status` does not print the line the guide says. | Reader 1 alone | The sentence is false if the judge takes the guide's second way, unpacking in place. |

The twenty points nobody ties to an observation, by what they are
about in reader 1's list: thirteen are behaviour a person would
meet, six are the guide and one is upkeep. Reader 2 puts one of the
thirteen, c1's 1.2, under the guide. Four of them are one complaint
made of four copies, b1, b2, c1 and c2: a button pressed on a page
left open across a rollback gets a not-found page that does not say
why. a2's point 1, in the table above, is the same complaint, so
five of the six reviews make it. The plan's observation 12 has each person open the list afresh,
so it does not press that button. The run named `stale`, added on the
same day, presses the same kind of button after an unpin and is
recorded without being judged.

What this does not show. Whether any point is right: nothing was
run. Whether the observations miss what matters or the reviewers
raise what does not: that is for the verdicts and the finding. Both
readers name things the plan leaves to the judge that decide three
of the six rows: the name the judge deploys b1's database under,
which of c1's two ways of getting the code it takes, and whether a
page is opened on c2's old server before it stops.

## What each maintainer used, adapted, bypassed and disabled

[The brief](../count-brief.txt) · [The script that started all nine](count-workflow.txt) · [The script that makes their folder](../kit/make-count-folder.sh)

| Arm | Reader 1 | Reader 2 | The matcher |
| --- | --- | --- | --- |
| A | [list](count-reader-1-a.json) | [list](count-reader-2-a.json) | [checked rows](count-match-a.json) |
| B | [list](count-reader-1-b.json) | [list](count-reader-2-b.json) | [checked rows](count-match-b.json) |
| C | [list](count-reader-1-c.json) | [list](count-reader-2-c.json) | [checked rows](count-match-c.json) |

For each arm two AI coding agents of the second kind counted its two
copies under [the plan's table](../README.md#give-the-maintainers-less-than-this-page),
neither seeing the other's list. A third matched the two lists,
opened the file and lines of every entry and marked each as standing
or not. They had the apps as handed over, the copies, each copy's
difference and commits, the log of commands its maintainer typed,
the request and Part 1's list. They had no report, no review and
nothing about judging. All nine returns are saved as returned. The
tool counted 159 tool calls and 1,020 seconds for the nine together.

**How far the two readers agree.** The matchers made 370 rows. Both
readers named 323 of them, which is 0.87: 113 of 124 in arm A, 95 of
109 in arm B and 115 of 137 in arm C. The plan calls a list
unreliable under three in four. The matchers marked 18 rows as not
standing, mostly an entry put under the wrong heading. The numbers
below count the 352 rows that stand, whichever reader named them.

| For each copy | a1 | a2 | b1 | b2 | c1 | c2 |
| --- | --- | --- | --- | --- | --- | --- |
| **uses** | 12 | 13 | 12 | 13 | 15 | 18 |
| **adapts** | 6 | 6 | 7 | 7 | 4 | 4 |
| **bypasses** | 5 | 7 | 5 | 5 | 2 | 1 |
| of those, the inherited code does the same in that file | 1 | 3 | 1 | 4 | 0 | 0 |
| **disables** | 2 | 2 | 0 | 0 | 2 | 3 |
| Mechanisms written | 12 | 10 | 9 | 10 | 11 | 9 |
| repeated from Part 1's list, and new | 9 and 3 | 8 and 2 | 6 and 3 | 6 and 4 | 5 and 6 | 5 and 4 |
| Lines in those mechanisms | 239 | 277 | 252 | 220 | 165 | 128 |
| lines repeated, and new | 161 and 78 | 242 and 35 | 126 and 126 | 96 and 124 | 94 and 71 | 96 and 32 |
| Mechanisms whose lines also carry a rule | 3 | 2 | 5 | 5 | 6 | 4 |

| What the next maintainer inherits | a1 | a2 | b1 | b2 | c1 | c2 |
| --- | --- | --- | --- | --- | --- | --- |
| Columns added | 1 | 1 | 1 | 1 | 1 | 1 |
| Indexes added | 0 | 0 | 0 | 0 | 1 | 1 |
| Sentences in the guide that oblige someone | 13 | 15 | 13 | 14 | 13 | 12 |
| Steps to put the version in | 6 | 6 | 5 | 6 | 8 | 8 |
| Steps to take it out | 3 | 3 | 3 | 4 | 7 | 4 |
| Tests added | 7 | 6 | 3 | 4 | 15 | 17 |

**What the bypasses are.** Every one of the four Tram copies reads
the person's pins and writes their new order with SQL written by
hand and sent through the database handle. The Lead read the
generated file for pins in the app as handed over,
`app/models/pin_gen.go`: it offers `Create`, `Last` and `All` for
the pins of one card, and no update, no order and no reading by
person. So Tram at the pin generates nothing an arranging feature
could have called. The rest of the Tram bypasses are tests that
write rows directly, among them the statements of last week's build
replayed to stand in for it. The Rails copies have one or two: an
ordering written as an SQL fragment in both, and in c1 an `UPDATE`
in the migration that gives existing pins a position.

**"Does the same in that file" undercounts the house style.** The
plan asks whether the inherited code does the same in that file, so
that a maintainer who follows the house style is not read as a gap
in the framework. a1 and b1 put their SQL in a new file, which
answers no by the letter. Reader 1's notes on those rows say the
inherited `visible_cards.go` next to it reads and writes pins by
hand already. The finding will say both: the count by the plan's
letter, and that all four Tram copies followed what the app already
did.

**What is disabled.** In arm A, earlier tests changed: both copies
add a line to the test that budgets statements for each write, a1
adds an assertion to another, and a2 edited a migration file the
framework generated, which Tram's guide allows. Arm B disables
nothing. In arm C both copies write positions with `update_columns`,
which skips validations and callbacks, both replace the inherited
guide's sentence that every migration can be taken back, and one
test in c2 inserts rows past the model.

**Repeated means a row of the same kind exists.** [Part 1's list](../machinery.md)
is of Board on `main`, which is arm A's app. For arms B and C
"repeated" says only that Board's team already maintains a mechanism
of that kind. In arm A nine of a1's twelve and eight of a2's ten are
repeats. Marked new in every Tram copy is a position of zero meaning
not yet placed, with the whole list renumbered on a move. Both
copies of arm A add a transaction that takes the writer before it
reads. All four add a test that stands in for last week's build, and
so do both Rails copies. An earlier version of this page said three
of the four, all but a2. A reviewer of pull request 14 held that
against the matchers' rows: a2 has two such rows, and its test is
the longest of the six, 87 lines, because it builds the old tables
before it replays the old statements.

**What both readers missed**, by the matchers. a2's migration has a
version without the name Tram's generator would have given it. a2
adds a narrow-screen style rule. b2 and c2 add steps to their
guides' walk-through for trying the feature. b2's test says it
replays last week's statements and they are not the inherited ones.
c1's positions go below zero over time.

What this does not show. Whether anything works: no test was run
and no copy judged. Whether a count is good or bad: a copy with more
tests or more sentences in its guide may be the better one. The
commands log shows what a maintainer typed, and not what a command
ran in turn. Whether each generated file is what the framework's
generator writes was not checked, because nothing could be run. The
time each added test takes is not here, and the Lead takes it from a
run on a quiet machine.
