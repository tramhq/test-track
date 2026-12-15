# The review of pull request 16

Pull request 16 is the branch `titles/keep-a-route`, which is named
for a change it does not carry. It records [the merge of pull
request 15](../pr15/README.md#the-merge), saves [a mend to a hosted
check and the attempt to refute it](../../trials/titles/lost-read/README.md#the-mend-an-agent-made-and-why-the-replay-does-not-have-it),
with the Lead's decision not to apply the mend, and records [what
public Tram gained](../../findings/005-arranged-pins.md#after-the-finding)
the afternoon finding 005 was written. It changes no program.
Three agents reviewed it and a fourth tried to refute the three.
This page answers every point.

## Who read it

Four AI coding agents of the second kind, started on 15 December
2026 by [a saved script](workflow.txt). Each made its own clone
from the remote and saw the branch at `8049e17` against `main` at
`c90be4c`. Two also made a read-only clone of public Tram at
`7b08d80dee48`. None saw the Lead's conversation. The fourth was
given the other three reports. Together they made 92 tool calls in
562 seconds, by the notice the Lead's tool gave when the script
ended. That notice is not saved.

| Return | Who | What it was given | What it came back with |
| --- | --- | --- | --- |
| [replay.txt](replay.txt) | A reviewer of the mend's record | The lost-read page, the four returns it summarises, the script with their briefs, the nine kept files and two rows of the operator question | 14 defects, 5 of them to fix. The Lead's sum of 35 stops found right. The case for applying the mend, which the page had not met |
| [tram.txt](tram.txt) | A reviewer of what was said about Tram | Finding 005's new section, row F18, the baselines, the handoff's list and the log, to hold against Tram's own history, the saved return of the read and four saved patches | 9 defects, 2 of them to fix. What would have to be so before Tram's new page answers the trial's refusal |
| [handoff.txt](handoff.txt) | A reviewer reading as the next Lead | The handoff, the two log entries, the record of the merge, the handoff check, and a search of the added lines for names and addresses | 10 defects, 2 of them to fix. The merge, the check and the search found right |
| [refute.txt](refute.txt) | A fourth agent | The three reports, with the job of showing each defect wrong | 20 confirmed, 10 overstated, 2 refuted, 1 half confirmed. One defect all three had missed |

The returns are saved as they came, with a last line break added.
The script is saved with the word that names the kind of agent
replaced by `<second kind>`. It was started with the two commits
above, the Tram revision above, and a folder on the Lead's machine
for the clones. Two of the reports write "[reader]" for the name of
an invented person in Board's test data, because a product has the
same name. The repository uses that name for the person throughout.

## What the Lead got wrong, in one paragraph

The same fault as in [the last review](../pr15/README.md), twice
over. The summary of the mend said more than the returns in several
places and left the case against the Lead's own decision unmade.
The section on Tram's new page said the Lead's call was "now less
close" on a reading, and left out three limits that Tram's own text
states. Each defect below was held against the files before a page
changed. Two did not hold, and the fourth agent had said so.

## The mend's record

Line numbers in the reports are of the branch at `8049e17`.

| Point | What it said | Answer |
| --- | --- | --- |
| replay 1, to fix | The hosted rate of stops was counted for the inference that the hosted stops are this loss, on a page that says nothing here tells how often the hosted machine should lose a request. The list against the inference left out that a slower machine lost fewer. Two local rates were dropped. | **Fixed.** [The page](../../trials/titles/lost-read/README.md#the-mend-an-agent-made-and-why-the-replay-does-not-have-it) gives all four local rates, says the Lead does not count the rate for the inference and why, and puts the slower machine in the list against it. |
| replay 2, to fix | [The operator question's row](../../questions/operator.md#observations-so-far) said "Run by one agent, repeated by nobody". The end of the lost read was run by two agents. Only the runs on the cache fault are one agent's. | **Fixed.** The row gives both agents' counts for the loss and says the 36 runs on the cache fault are one agent's and were not repeated. |
| replay 3, to fix | The same row's kind said framework and platform. What showed it was written to find out: the faulty copies of Board, the program that ran both checks and the mend. | **Fixed.** The kind names the three things written, and says that what they show is about the platform. |
| replay 4, to fix by the reviewer, minor by the fourth agent | The page said the agent that made the mend set the cache aside "because Board's own answers ask not to be stored". Its words were about the option the page sets on its own requests. The page also gave as the Lead's own a point that agent had made: the unchanged replay has the cache off for the first half already. | **Fixed.** The agent's sentence is quoted, the option is named for what it is, and the point about the first half is given to the agent that made it. The fourth agent is right that Board's answers do ask not to be stored, by a test of Board's own. That is now on the page as well. |
| replay 5, to fix by the reviewer, minor by the fourth agent | With "not yet done" taken out, the paragraph on what the loss means for the replay read as if either change were the remedy. | **Fixed.** The paragraph ends by saying neither is in the replay and that the next section rules both out. |
| replay 6, minor | "246 tool calls … by the script's own notice" pointed at a notice the saved script does not hold. | **Fixed** on the page and in the log. It is the notice the Lead's tool gave, and it is not saved. The sentence above on this page's own count says the same. |
| replay 7, minor | One of the unchanged replay's 6 stops on the cache fault was "no new list" and not a stale list, and nothing shows its cause. | **Fixed.** The page, the row and the log say 6 stops, 5 on the stale list, and that the sixth may be the lost read itself. |
| replay 8, minor by both | "It stops the loss" was given without the agents' own limits. | **Fixed.** The heading says at the one setting tried. A paragraph gives the load, the two settings never run with the change, and that the second agent's 2 in 360 against none would come by chance one time in two. |
| replay 9, minor | That the driver keeps the cache off while a route is registered was given as observed. Two agents read it in the driver's source and nobody watched the cache. | **Fixed** on the page, in the row and in the log. |
| replay 10, minor | "Every stop that was watched … 13 stops" now read as the whole count, when 14 more were watched later. | **Fixed.** The point says the count is the first two agents' and names the 14. |
| replay 11, minor | The page said four agents were asked for the cause and told to change the replay only if they could show it. Two were asked for the cause, one to mend and one to refute. | **Fixed** on the page and in the handoff. |
| replay 12, half confirmed | The row said "a copy of Board with one log line added". It was a file added and one line changed. The reviewer also doubted "run by three agents". | **Fixed, and rewritten.** The row names the file and the line, and says what each of the four agents ran. The fourth agent showed the count of three could be defended. The Lead rewrote it because two reviewers each read it a different way. |
| replay 13, minor | Neither new row says whether its evidence was written or seen at the moment, which the page's own method asks. | **Fixed for the two rows.** Both say written. The fourth agent noted that four older rows lack the mark too. Those are not in this change, and they get it when the question is reported to Drew. |
| replay 14, minor | The page said whoever makes the mend has to say what it costs, and then left the measured cost out. It also left out the refuter's odds for three stops naming one reader. | **Fixed.** Both pairs of median times are there, and the one chance in 8 is set beside the first runner's 1 in 18 to 27 with what each counts. |
| The case the other way | Asked for the strongest case against the decision, the reviewer gave it: Board's list asks not to be stored, the unchanged check stops the cache fault only by timing, and it stops falsely on about one exercise in a hundred. The page answered with a principle and did not weigh what leaving the replay alone costs. | **Answered on the page, and the decision stands.** The page now makes that case in a paragraph of its own, with the test of Board's that holds the list to it and the count of false hosted stops. It gives the Lead's three reasons for still leaving the mend out and says what would change that. |

## What was said about Tram

| Point | What it said | Answer |
| --- | --- | --- |
| tram 1, to fix by the reviewer, minor by the fourth agent | The finding's new section left out limits Tram's own text states: the page takes no arguments, Tram tried one page for every 404 and gave it up, and the name must come out before a step back to an older Tram. Every view Board has takes arguments, and so did the maintainers' pages. | **Fixed.** [The section](../../findings/005-arranged-pins.md#after-the-finding) has a paragraph on the limits. The Lead checked the maintainers' pages in the saved final patches and found the reviewer's sentence slightly too wide: one copy wrote a page with a heading, a message and the address, two a problem page with a title and a message, and three added a notice to the list page. The section says that. The fourth agent is right that the page Tram gave up is one page across resources and not one place for every refusal, and the section does not say otherwise. |
| tram 2, to fix by the reviewer, minor by the fourth agent | "It also covers the id that is not a number" holds for an id in the path. In all four copies the request's id is a form field, and one that is not a number gets the plain 400. | **Fixed** in the section and in [row F18](../../findings/upstream.md#friction-with-no-request-yet). The Lead checked the four first patches: each reads `card_id` from the form. |
| tram 3, minor | The log's heading said "hours after finding 005 was written". It was 84 minutes after the finding's first commit, and the finding's last corrections and its merge came later. | **Fixed.** The heading says the afternoon, and the entry gives the 84 minutes. The entry was only on this branch, so it could be corrected in place. |
| tram 4, minor by both | "Rows F15 and I5 … were answered the same way" claims more for I5 than the checked read gives. | **Fixed.** The entry says both were taken up unasked and linked, and that for I5 the agent that checked the read puts the answer at less than partly. |
| tram 5, minor | "This is the likeliest place for Board's tests to break" was the Lead's ranking. Neither the reader nor its refuter gave one. | **Fixed, and overtaken.** The handoff and the log say whose ranking it was. A scout the Lead made while this review ran shows it was wrong: [Board's tests pass](../../findings/upstream-tram-03ac15d-scout.txt) on the newest public Tram. |
| tram 6, minor by both | "Six agents read the 54 commits" and "three more tried to refute them" say more than the script did. Three read. Three checked the 25 flagged items and five others each. One commit was read by its list of files alone. | **Fixed** in the handoff, the baselines and the log. The handoff names the commit read by its file list, which the Lead read afterwards. |
| tram 7, minor | The handoff's list of what to look at first left out the scaffold generator's change, which the saved return records as missed by its reader. | **Fixed.** A bullet of its own. |
| tram 8, minor by both | Row F18 kept "the call is close" beside a section that said "now less close". | **Fixed by the row on the two cases, below.** The section no longer says less close, so the row and the section agree. |
| tram 9, minor | The front page said the new page "does not cover the other refusals". It also covers a path id that cannot be read. | **Fixed with handoff 10.** The front page keeps one sentence, that Tram gained the page, and leaves the rest to the finding. |
| The two cases on "less close" | Asked for the strongest case each way, the reviewer gave both: that the call has not moved, since the page is unrun, cannot take the maintainers' arguments and leaves the want for one place untouched; and that it has moved further than the Lead said, since Tram tried a wrapper and a shared page and kept neither. | **The claim is withdrawn.** The section gives the case for, the case against and the third reading, and says the Lead does not choose between them on a reading. The handoff's line to Drew says the same. The pin move runs it. |
| What must be so | By the reviewer's reading of Tram's diff, the page answers the trial's refusal only if it is named on the action's own resource, the app is generated again, the view takes no arguments and sits in a folder Board lacks, the person is signed in, the form is readable and nothing is written yet. | **Added** to the section, as a reviewer's reading. It is the list the pin move works from. |

## The handoff read cold

| Point | What it said | Answer |
| --- | --- | --- |
| handoff 1, to fix | Two sentences of [the handoff](../../NEXT.md#in-flight) said 12 commits were unread and that the later commits were read only in part. The paragraph after them says all 54 were read. | **Fixed.** Both sentences point at the paragraph that follows. |
| handoff 2, minor | "The other did not run the replay" was left from when two agents were back. | **Fixed** with replay 11. |
| handoff 3, to fix by the reviewer, minor by the fourth agent | "If it is open when you arrive, read its review and merge it" gave no number, and no review was in the repository. | **Fixed.** The handoff names pull request 16, links this page and the block that merges. The fourth agent is right that a review cannot be saved before it is made. The sentence could still not be followed. |
| handoff 4, refuted | A later mention of the branch does not say it is misnamed. | **No change there.** The fourth agent showed that the mention points at the paragraph whose first sentence says it. The Lead did add the same words to [the record of the last merge](../pr15/README.md#the-merge), which the reviewer also named. |
| handoff 5, minor by both | The pin move's "three are new, from what was read on 15 December" links one read where two were made that day, and the newest read's likeliest break is not among the eight things. | **Fixed.** The link's words say it is the first of two reads. The likeliest break is answered under tram 5. The fourth agent is right that the two sentences on `Create` do not contradict each other. |
| handoff 6, minor | The log said three things stand against the inference. The saved return lists four. | **Fixed.** The log lists five: the four, and the slower machine from replay 1. |
| handoff 7, minor | The first log entry's "would reopen it" bore on the cause and named nothing that would reopen the decision. | **Fixed.** It names two things for the decision and two for the cause. |
| handoff 8, minor | The second log entry had no "Rejected", and was headed "Seen, not decided" though it records decisions. | **Fixed.** It says what little was decided and has a "Rejected". |
| handoff 9, refuted | The row counts one agent twice. | **No defect, and rewritten anyway**, under replay 12. |
| handoff 10, minor | The front page's new sentence held state the pin move will change, against the rule for that page. Added lines carry paths on the Lead's machine. | **The first is fixed**, with tram 9. **The second stands.** Saved returns and saved output are kept as they came, paths and all, and the handoff names the agents' folders so that a Lead on the same machine can find them. The paths name no person and no service. |
| Missed by all three, found by the fourth agent | The first log entry said the last commit by commit read was on 15 December. It was on 14 December. | **Fixed** in both entries. |

## What the reviewers found right

The record of the merge: `c90be4c` has the two parents it should,
and the saved output shows five hosted checks of five succeeded
before it. The Lead's sum of 35 local stops, 21 naming one reader
and 16 in one case. The fault table, the 6 of 18 and 0 of 18, and
the nine kept files, which hold no token, key, cookie value or
address. The counts of Tram's commits, 54, 225 and 12. The dates
and the quotation from Tram's decision. That neither Tram commit
names this repository. The handoff check, which failed in a fresh
clone for want of an address of its own and passed once one was
set. The search of the added lines: no agent product named, no
address that reaches an inbox, no token.

## What was not checked

By the reports' own lists: whether the nine files are unchanged
copies, the driver's source lines, the hosted logs, the time of the
read and the time the branch became public, what the connector's
driver returns, anything by a run, and the handoff and the log
outside this change. The fourth agent ran nothing.

Added after the review and read by nobody but the Lead: the commit
that answers these points, [the scout](../../findings/upstream-tram-03ac15d-scout.txt),
the baselines row for Tram at `03ac15df10cc`, and the handoff's
sentences on Tram's seventh move.

## The merge

All four returns are posted on [the pull request](https://github.com/tramhq/test-track/pull/16),
each labelled with who wrote it, and so are the Lead's answers. The
hosted checks on the final commit `ba9125c` were read first, and
five of five had succeeded. The block in [the working rules](../../AGENTS.md#how-a-change-reaches-main)
was run once on 15 December 2026 and made `df70635`. [Its output](merge.txt)
is saved as written, but for the two lines the tool adds to the
commit message, each of which a note in square brackets replaces.
The hosted checks on `df70635` itself were read at 20:35 UTC the
same day, and five of five had succeeded.
This section and that file were added on the branch
`pin/public-tram`, since the merge could not record itself.
