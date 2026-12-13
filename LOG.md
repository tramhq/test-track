# Lead's log

Append-only, oldest first. Add one dated entry for each decision, handoff
or correction. Say what was decided, why, what was rejected and what
would reopen it. [NEXT.md](NEXT.md) holds the current state. This file
holds how we got there. Fix an earlier entry by adding a new one.

## 2026-12-13 · A new Lead inherits from the repository alone

**Who.** A fresh Lead session. The previous Lead's session was lost and
none of its conversation was available. Everything here came from this
repository, PR #1 and public Tram.

**What the repository showed.**

* `main` at `9c0b02c` held only the starting setup. Its handoff still
  described the first session with an open verdict. All research was on
  `trial/personal-pins` at `3cee869`, 34 commits ahead, as open PR #1.
  Its three hosted checks passed on that head. GitHub recorded no review,
  no comment and no issue.
* A default clone of this repository fetched `main` alone. Read without
  outside help, that handoff says to start the pins trial from nothing.
  Drew's pointer to PR #1 prevented a rerun of finished work. This is
  the first inheritance failure of Test Track itself.
* The branch handoff names one open question, the quiet list, with a
  runnable start and reviewer budgets.
* Nothing recorded what the Lead may publish or merge, why earlier
  choices were made, which questions were set aside or whether either
  recommendation for Tram's guide had reached Tram. The first handoff
  listed four later directions. The second handoff dropped them.
* Tram moved 16 merges past our pin within the same day. The pin is
  `48de5321250d`. Public `main` was `8851fe55dd89` when read.

**Read in Tram's source, not yet run.** Tram's decision D66 says private
streams and delivery across processes need separate evidence. At the pin,
`Context.Broadcast` signals subscribers held in one router's memory and
is a method on a request's context. Fizzy sends its pin updates from a
job. Whether a Tram job or a second process can reach an open page is
what the quiet trial can measure.

**Decided.** Verify `3cee869` from a clean checkout before integrating
it. Then make `main` carry the real state, add the conventions a fresh
Lead needs and a check that fails when they rot. Resume with the quiet
list. It is the right next question. It is where Tram's own log asks for
outside evidence.

**Would reopen this.** A verification failure at `3cee869` that the
hosted checks missed.
