# A pin saves a preference. Access still comes from the board.

**Keep this rule in the app.** Board checks membership of the card’s
current board on every read and within each pin write. We chose to keep
hidden pins until access returns. This costs one stored row per pin and
needs no cleanup job. I recommend adding a Back example to Tram’s guide
where a teammate revokes access while the reader stays signed in. I see
no case for a new authorization or pin API.

## What changed the decision

On Board `5a639c1` with public Tram `48de5321250d` and on Fizzy
`64df0b6fdd34`, all nine fresh lists matched. Move Signal from Commons
to Studio and Mira loses it. Remove Jules from Studio and Jules loses it
too. Both keep their other card. Lee’s list stays empty.

**Move Signal back without repinning.** All three people could open it.
Board restored both pins, including across restarts. In the Rails integration
test, varying the timing of two cleanup jobs gave four outcomes. Both
pins survived, only Mira’s, only Jules’s, or neither. Retention needs a
separate product decision and a test for the return journey.

**The strongest counterexample was Back.** On `5322b73`, Mira left My pins,
Lee moved Signal, and Chromium restored Signal without a request despite
`no-store`. Even Jules, who still had access, saw the wrong board. Board
now clears the old content before the browser saves the page and reloads
when the browser restores it.
An independent reviewer confirmed all three list cases on both revisions.
Disabling scripts brought the stale pages back in Chromium. Firefox and
WebKit requested fresh pages even on the old build. An already-open tab
on `5a639c1` still needs a refresh. [The next trial](002-delayed-titles.md)
starts there.

## First friction and replay

The first question was how to make a pair of columns unique. The
`AddUniqueIndex` Go docs answered it. Generation then rejected `Form: true`
on `pins` because the table already existed. Naming the form `personal_pins`
with `Segment: "pins"` kept the URL. The controller takes the owner only
from the signed-in session.

[Run the comparison](../trials/pins/README.md) · [Revisions, controls, costs and limits](../trials/pins/observations.md)
