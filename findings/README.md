# Findings

Keep one short Markdown file per decision here. Start with what a team should do differently. A recommendation to leave Tram unchanged is useful. Keep unverified work on [the handoff](../NEXT.md) until it can support a conclusion or explain a concrete blocker.

## A finding someone else can check

| Include | Enough detail to repeat it |
| --- | --- |
| Decision | What was uncertain, what outcome would change the choice and what do we recommend now? |
| Starting point | App commit, resolved Tram version, reference revision, tools, database and synthetic data recipe. Distinguish source inspection from measured runs. |
| Reproduction | Exact commands and user actions, expected behavior, observed result and a deliberately wrong case the check caught. |
| Cost | Code and workarounds the app owns, first place a newcomer needed outside context, operating costs and what could be deleted. |
| Limits | Independent check and revision, skipped cases, failed attempts, repeats and the smallest remaining uncertainty. |

Link a repeatable check or include the short reproduction. Keep measurements with their workload and environment. Update the finding with a dated verification against the new published version, preserving the original result.

## Challenge a passing result

In the [pins trial](001-personal-pins.md), two users could see the right lists
and still lose saved work. Before building, name two implementations that
could both pass. Pick one more user action that would distinguish them.
Report it separately if the request leaves the outcome open. When a view
can outlive a request, compare what a fresh response says with what the
person actually sees. Record which questions came up only after the run.

In [delayed titles](002-delayed-titles.md), two correct pages concealed
a difference in the messages sent. Hold one step at a time. Delay the
notice, the rendered list and the last confirmation separately. Record
what had already left the server at each change. Inspect both readers'
responses before drawing a conclusion from the final screen. Repeat
with an ordinary user action underway, such as tabbing to a button.

In [the quiet list](003-quiet-list.md), two maintainers finished on one
process and neither version worked on two. Run the app the way it is
deployed from the first attempt. Tell the maintainer how it is deployed,
or record that you did not. When a result looks slow, print what each
server ran before blaming it. One stall there belonged to the measuring
program. Once you have read a design, add a case meant to break it and
report that case apart from the plan.

In [the invite link](004-invite-link.md), a copy passed every count
and could still tell a person it had just let in that the link does
not work. Twenty races showed it one to three times. Hold the step
still and measure it with no timing: answer the join, make the other
change, and only then ask for the next page. Then it showed five times
of five. The program that judged was wrong twice before it was right.
Before trusting a pass, have someone who did not write the program
build a faulty copy it should fail, and count what it lets through.
When a maintainer's own test asserts a behaviour, ask whose path the
test follows. One was right about an address and silent about the
person the app had just sent there.

In [arranged pins](005-arranged-pins.md), the judging program had
been read five times by agents who did not write it, and each of its
controls failed as it must. A faulty build still passed the
observation named for its harm, because the program took "the list as
it was" after the damage was done. Judge every faulty build, and
treat the first one that passes as a fault in the program until it
is shown otherwise. Write down which check you expect to catch each
fault before any is made. As the builds ran, ours was wrong for
three faults of five: F3, F5 and F4.

The same plan ended a fault for breaking any observation but the one
named for it, and one of its observations held every sentence of a
copy's guide against the build. Once a guide stated a promise, a
build that broke the promise broke both. So did a build whose design
changed a table the guide describes. The plan's own words ended nine
faulty builds of eleven, three of them for the tables. The Lead ruled otherwise after
seeing the results and asked two reviewers to rule apart. Both ruled
against the Lead, and their ruling stands. Before a maker starts,
set each way a fault can end against every observation and see that
a fault can survive. A ruling made after a result, by the one who
wants the result, goes to someone else.

The rule for the recommendation was fixed beforehand too, and it
filed the one failure under a heading that did not describe it. The
Lead read what failed, disagreed with the rule and drafted a request
for Tram. A blind review found the request rested on a misreading of
one patch and on more than Board's earlier requests show. The copy
said to have been mended in seven lines at one place had been mended
inside its action, which is the way the other framework documents
too. The Lead rewrote the finding within the hour, and a check of the
rewriting found five more of its sentences wrong, two of them about
the same patch. When a rule gives its answer, read what
failed before reading the heading. When you then disagree with your
own rule, have someone else read the patch you cite before the
request is written down. It is the claim that most needs a second
reader, and it was the one that had none. And have the answers to a
review checked as the first draft was. The second draft is written
fastest, by the one who has just been corrected.

## When a finding belongs upstream

First isolate whether the problem belongs to the app, its documentation, an optional integration or the framework. For a temporary bridge, name the point at which it can safely be removed. For a recurring problem, describe what would prevent it.

Check for an existing discussion. Prepare the smallest example using Tram’s [adoption blocker template](https://github.com/tramhq/tram/blob/48de5321250d36b72c17d9c306bd8b9286251962/.github/ISSUE_TEMPLATE/adoption_blocker.md). Describe the developer’s task, the first failure, the desired outcome and any lasting or transitional constraints. Share only material cleared for public use. Route security concerns through [private reporting](https://github.com/tramhq/tram/blob/48de5321250d36b72c17d9c306bd8b9286251962/SECURITY.md).

Track each request and its outcome in [For Tram](upstream.md). Sending one needs Drew’s yes.

An upstream merge changes what we can test. Close the local blocker after the original application passes on the new pinned dependency without the workaround.
