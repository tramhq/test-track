# A delayed notice should ask the page to read again

**Keep private list updates in Board for now.** Send a change notice with
no title. Read the list under the current login and board memberships.
Tram's [public stream example](https://github.com/tramhq/tram/blob/48de5321250d36b72c17d9c306bd8b9286251962/README.md#watch-replies-arrive)
could link to a private case like [Board's check](../board/app/controllers/personal_pins.go).
Show two signed-in readers and change one membership while the update
waits. The existing API suffices without a worker for this app.

## The result a screenshot missed

Lee and Jules pin Signal. Change its title twice while their first
notifications wait. With both memberships intact they both see the
latest title. Remove Jules before releasing the notifications and Lee
gets the latest title while Jules keeps only Tide.

**A deliberately broken sender produced the same two correct pages.**
It put the earlier title in the notice for everyone who could read the
card when the edit was made. Inspecting the actual responses caught
the difference. A separate Tram test job saw two saved pins and only
one current reader when it ran.

The [Rails comparison](../trials/titles/observations.md#what-fizzy-sent)
also selected current readers at execution. One edit sent two identical
replacements per reader on the starting fixture. With a system watch
already present it sent one. Two waiting edits sent three copies of the
last title. Count the actual messages and check the page independently.

## The price of this choice

The maintainer's first version reloaded a tab on change. It lost keyboard
focus, replaced the page on a 503 and stopped checking after a canceled
Unpin. Board now replaces the list in place, retries and confirms the
returned version. An old server on rollback needs a distinct URL for the
change check. Existing records and both migrations survive either direction.

A 64-byte reply still read the full text of every pin. For 32 cards with
64 KiB bodies, selecting only list fields reduced median Go heap allocation
per list from 2,111,973 to 11,296 bytes. In [three one-minute runs](../trials/titles/observations.md#two-server-processes)
the visible tab made 19 checks every time. Each check still reads the
list. A change takes two more requests.

**The guarantee is eventual.** If HTML and its confirmation both left
the server before a move, that earlier title can appear briefly after
the move. A later edit made without access did not appear. Offline tabs
can stay stale. Scripts are required for automatic updates.

Board `5a639c1` → `509c8fb` · Tram `48de5321250d` · Fizzy `64df0b6fdd34`

[Run the comparison](../trials/titles/README.md) · [Evidence and limits](../trials/titles/observations.md) · [Next decision](../NEXT.md)
