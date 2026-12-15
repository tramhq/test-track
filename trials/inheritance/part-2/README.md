# Part 2: what was read from the six copies before any was judged

[The plan](../README.md#part-2-one-more-change-three-times) · [Part 1's list](../machinery.md) · [The log](../../../LOG.md)

Status on 15 December 2026: the review points are mapped. The count
of what each maintainer used is running. No copy has been judged,
and nothing on this page is a verdict.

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
why. The plan's observation 12 has each person open the list afresh,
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
