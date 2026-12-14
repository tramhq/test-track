# The cost of inheriting a feature

[Drew's brief](brief.md) · [Handoff](../../NEXT.md) · [Log](../../LOG.md) · [Board's guide](../../board/PINS.md) · [Asked of Tram](../../findings/upstream.md)

**Status on 14 December 2026: received, not planned.** Drew sent the
Lead [one question](brief.md) and left the timing, the feature, the
method and the verdict to the Lead. Nothing here has run. This page is
the Lead's first reading, so that a Lead who arrives without the
conversation knows the question exists and where it stands.

## The question

> As a feature grows beyond its first implementation, where does Tram
> keep saving work, and where does the application team start
> maintaining the same machinery it expected the framework to provide?

Drew also asks that the invitation, upgrade and backup work keep
moving. So this is planned beside [the three steps in the handoff](../../NEXT.md#next-step)
and does not replace them.

## What the brief asks for, as the Lead reads it

1. **A change a user would want**, to a feature Board already has,
   where the earlier version made a promise to a user and records
   exist that must be kept.
2. **What must stay true**, written before anything is built: after
   the change, during an upgrade, and after a rollback.
3. **Another maintainer** gets the app, its guide, the request and
   the user requirements. The review cases and any solution the Lead
   prefers stay out of the brief.
4. **Watch what the maintainer uses, adapts, bypasses or disables** in
   Tram. Sort the Go and SQL they write into the app's own logic and
   work a framework could have done for them.
5. **A deliberately faulty implementation**, with which check catches
   it, when, and at what cost.
6. **A comparison only if it could change the recommendation**: the
   smallest useful part, repeated with a credible alternative that
   uses its ordinary tools under the same obligations to the user.
7. **Counts**: corrections, reviewer effort and what the next
   maintainer inherits. What a person saw is kept apart from what an
   agent ran.
8. **One recommendation**, with what would change the Lead's mind,
   reproducible from public materials and invented data, on a pinned
   public Tram, and independent of Tram's roadmap.

## Where it meets work already here

* **Board's history is three features deep.** Personal pins, delayed
  titles and the quiet list were each built by one maintainer and
  then changed by another. [The findings](../../findings/README.md)
  hold what each cost. They were not counted the way this brief asks,
  so they are a place to look and not yet an answer.
* **The invite link is growing past its first version now.** Its code
  review ended in fourteen decisions on the branch `board/invite`:
  a second table, a form that must say what its page showed, and no
  command that takes a migration back. That work cannot be the trial
  itself, because its builder is given the Lead's decisions, which
  this brief keeps out of a maintainer's hands. It is evidence all the
  same of what an app team writes for itself once a feature grows.
* **Rollback has no trial here yet.** The code review found that Tram
  has no command to undo a migration, and that a build from before a
  migration refuses to migrate a newer database. The brief names
  rollback, so the plan has to say what a rollback is on Tram.
* **[The method for comparisons](../../benchmarks/README.md)** already
  says how an alternative is given its ordinary tools. Point 6 uses it.

## Next step

Write the plan here before anything runs: the feature and its promise,
what must stay true, the maintainer's brief, the faulty build, the
counts and what would change the verdict. Have it reviewed blind, as
[the invitation trial's plan](../invite/README.md) was. It starts once
the invite link has landed, or sooner if a Lead judges the two can run
side by side.
