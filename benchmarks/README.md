# How much work can the same application do?

Start with a decision. A component test can explain the cost of a query
or a job. A user action tells us whether that cost matters. A sustained
mix of actions tells us who waits when another customer gets busy.
Keep the conclusions separate.

For a comparison with Rails or another option, give each its ordinary
tools and the same task, data, access rules, durability and recovery
requirements. Count the code a maintainer must change, the first place
they need help and the services they have to deploy, monitor and restore.
Test Track chooses the comparison and publishes the result either way.

## Start with My pins

After the [browser setup](../trials/pins/README.md#run-board), run this
from the repository root.

```sh
.local/browser/bin/python -m trials.quiet.measure --only single --only fresh --only away --only signed-out
```

This [existing check](../trials/quiet/README.md#run-it) uses local SQLite
and direct ports. It checks freshness on one process and two, reconnects
and sign-out. [Board supplies the relay](../findings/003-quiet-list.md).
Keep its code, table and database reads in the cost of the result.

Those are four of the quiet trial's cases. The command leaves out the
count of a quiet minute's database work and the saves timed to land at
the relay's slowest moment. Run the whole check for those.

**Proposed trial.** Nothing below has run, and it is not a plan until
one is committed under `trials/`. It needs three things this repository
does not have: the browser cases on PostgreSQL, a load balancer and
HTTPS. The measuring program reads SQLite files today. Separate
machines or a paid service need [Drew's yes](../AGENTS.md#who-decides-what)
first.

Start with one copy on PostgreSQL behind an HTTPS
load balancer. Add a second without sticky sessions. Verify that the
reader's WebSocket stays on A while B saves a rename. Look for the signal
on that socket and check the open list against a fresh read within the
[quiet trial's budget](../trials/quiet/README.md#decide-what-a-pass-means).
[Polling or reconnecting](../board/app/views/pages/watch_pins.html) can
hide a lost signal. A copy that tells only its own readers must fail here.

One rename at a time will not find the fault Board's guide warns of on
PostgreSQL, a signal that commits late and is skipped. Include saves
through both copies at the same moment and saves timed just after the
relay has read, as the quiet check's `crossed` and `phase` cases do.

Then stop A and reconnect through B. Repeat with access revoked before
another rename. Check the list and every response and frame for the
forbidden title. Add a third copy and repeat. Record the steps and code
changes needed to add and replace a copy. Distinguish processes on one
host from separate machines.

## When does another copy help?

Before running, commit a plan under `trials/` with the question, workload,
machine, baseline, budgets and what would change the decision. Keep the app build, resources
per copy, data and database resources fixed. At each replica count, raise
the offered load until a budget breaks. Find the highest sustained rate
of correct completions within the p99 latency and error budgets with no
growing backlog. Repeat each step and keep the misses. Report quiet
customers separately. Lost writes, a breach of tenant isolation or an
open list that misses another copy's change past the quiet trial's
budget rule out a capacity claim. Check all three at every replica
count. A copy that tells only its own readers does less work and would
otherwise look faster.

[The vision](../VISION.md#what-we-measure) says a small synthetic trial
cannot establish production capacity. A result here says where the
first limit showed on the machine named. It becomes a claim about
capacity only when the workload and the machine are the ones the claim
is about.

Divide that rate by the single-copy rate and the number of copies to
measure scaling efficiency. Compare cost per completion at the same load,
including the database and supporting services. Publish resource use when
prices are unknown. Repeat the first miss after changing one suspected
limit. Could a simpler default recover the same capacity?

Keep the pinned revisions, setup, commands, raw runs and misses with the trial.
Record [baselines](../BASELINES.md) and a [finding](../findings/README.md)
that someone else can reproduce.
