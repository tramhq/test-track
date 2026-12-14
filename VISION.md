# Why Test Track exists

Tram wants Rails productivity to last for the life of an application. Test Track gives that promise an independent test. Our work earns its place when it changes a decision, exposes a cost that was easy to miss or gives a team evidence to keep a simple design.

The question that starts an investigation is **what can an independent application team learn here that the framework team would struggle to see from its own examples?**

## Where the requirements come from

Start with a user’s task and a consequence of getting it wrong. Use public Rails applications, published engineering experience and requirements an adopter has cleared for public use. Pin the reference revision, describe observable behavior in our own words and work with invented data. Separate what we read in source from what we reproduced by running it.

Keep one substantial application alive. Begin with collaboration around cards and boards. Let changes in visibility, membership, notifications and history interact. Retain the migrations, seed recipe, older versions and regression cases. A new app earns a place when the existing one cannot answer an important question.

## What we measure

| Question | Useful evidence |
| --- | --- |
| Does it feel as productive as Rails? | Compare the same user outcome, app code the developer owns, setup steps, workarounds and first confusing step. |
| Where does Go remove work? | Show a mistake the compiler catches, a convention that simplifies the code, or an operating burden that disappears. Count new obligations too. |
| Can someone inherit it? | Give a person or agent the app, its guide and a new request. Record their first need for outside help and the test that proves the change. |
| How does it grow? | Measure a small change among unrelated features separately from sustained traffic, queue delays and recovery under contention. |
| Can an established app get here? | Keep serving users during a handoff, turn back with accepted writes intact, retire the bridge and compare the next change with native Tram. |

Use the measures that fit the question. For performance claims, declare the workload, machine, baseline and budgets before measuring. Repeat runs and retain misses. A small synthetic trial cannot establish production capacity.

## How far can one binary and a database take us?

Compare the same work in Tram and a credible alternative. Show where each saves developer time, runs faster, takes less effort to operate or costs less per completed task. Report losses and ties. Change one architectural choice at a time where possible to find out why.

Start with one copy. How much more can a team serve by running more copies of the same binary? What has to change in the app or the deployment? Find the first limit, test what removes it and ask whether Tram could spare every application that work. Keep [repeatable comparisons](benchmarks/README.md) here alongside the application and its history.

## A demonstration people can visit

As [Board](board/README.md) matures, we would love it to become a publicly accessible, interactive demonstration of what building a substantial Rails application in Tram looks like. Someone familiar with [Fizzy](trials/pins/README.md#public-reference) should eventually be able to recognize the application, experience it firsthand, inspect the implementation and explore reproducible comparisons of productivity, performance, operational complexity and cost.

The demonstration should honestly represent the research, including where Tram falls short. Preserve the independence of the investigations and let meaningful application requirements drive development.

This is a future publication opportunity. There is no requirement to achieve feature parity, operate a commercial service, deploy anything or prioritize presentation work today. [The Lead](AGENTS.md) revisits it when it believes Board and the accumulated evidence warrant a compelling public demonstration.

## Independent judgment

Use a pinned, publicly obtainable Tram dependency. Begin with the ordinary documentation. Record when source inspection or outside help becomes necessary. Identify any local framework experiment separately and rerun with a public version before marking a problem resolved.

A result may support a framework change, an optional adapter, a better guide, ordinary application code or staying on Rails. Identify which constraints will endure, which expire after a transition and which Tram could prevent. The Tram team decides what belongs upstream. Test Track owns the evidence and the verdict.

End an investigation when the decision is supported, the result cannot distinguish the choices or the next step depends on a missing capability. An entire product clone, a feature count and a quota of issues have no standing as success criteria.
