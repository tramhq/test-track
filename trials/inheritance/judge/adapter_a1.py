"""Adapter for copy a1 (arm A, Board on Tram, two server processes).

Read from the copy: PINS.md, sections "Arrange your pins" and "Put in or take
out arranged pins", app/views/pages/pin_order_form.html, config/routes.go.
"""

# The list on My pins: <ul class="cards">, one <li> per pin, its card linked as /cards/<number>.
def LIST(node):
    return node.tag == "ul" and "cards" in node.classes()


def read_list(doc):
    return cards_in_list(doc, LIST)  # (card number, title) per item; cards_in_list comes from judge.py


# How this copy arranges pins: each pin on My pins has Top, Up and Down. Top
# sends card_id and before=<the first card's number> to /pin-order. The judge
# presses Top on each card of the set order, last card first.
def arrange(person, order):
    person.press_to_top(order, "Top")


# Observation 2. Sam takes the form beside Sam's own second pin (it has Top
# and Up) and sends it naming cards only Pat pinned, in each field this
# copy's request carries a card in: card_id, before and after. This copy's
# request carries no number of a pin row.
def forged(judge, sam_page, pat_page, targets):
    form, fields = judge.form_beside(sam_page, sam_page.listed[1], "Top")
    mine = sam_page.listed[0]
    sent = []
    for target in targets:
        for card_id, side, beside in ((target, "before", mine), (mine, "before", target), (target, "after", target)):
            filled = [[k, v] for k, v in fields if k not in ("before", "after")]
            filled = [[k, str(card_id) if k == "card_id" else v] for k, v in filled] + [[side, str(beside)]]
            sent.append((f"card_id={card_id} {side}={beside}", "POST", form.action, filled))
    return sent


# The binary that runs before the upgrade. PINS.md, "Run more than one server":
# "For the built program, build it as in Run the compiled app, which makes
# ./board in a new folder."
RUNNING_BINARY = "board"

# Put the new version in. PINS.md, "Put the new version in".
UPGRADE = [
    # The guide's sentence names the build first and the keeping second. Building first would
    # overwrite ./board, last week's binary, so it is kept before the build writes ./board.
    {"do": "keep_old", "name": "board-previous",
     "quote": "Keep last week's binary next to it, for example as `./board-previous`."},
    {"do": "run", "cwd": "source", "new_build": "{deploy}/board",
     "argv": ["env", "CGO_ENABLED=0", "go", "build", "-o", "{deploy}/board", "."],
     "quote": "Build the new `./board` as in [Run the compiled app](README.md#run-the-compiled-app). "
              "[README.md: CGO_ENABLED=0 go build -o \"$demo/server\" .]"},
    {"do": "stop", "signal": "TERM", "quote": "Stop both server processes."},
    {"do": "run", "argv": ["sh", "-c", "for f in tram.sqlite3 tram.sqlite3-wal tram.sqlite3-shm; do "
                                       "if [ -e \"$f\" ]; then cp \"$f\" \"2026-12-14-$f\"; fi; done"],
     "quote": "Back up the database: copy `tram.sqlite3`, and any `tram.sqlite3-wal` and `tram.sqlite3-shm` "
              "beside it, to a dated name."},
    {"do": "run", "argv": ["./board", "migrate"],
     "quote": "Run `./board migrate` with the new binary. It adds the `place` column and changes no saved row. "
              "It exits with status 0, also when run again."},
    # The address of each process is the trial's port. The form of the command is PINS.md's,
    # "Run more than one server": env -i ADDR=127.0.0.1:3001 ./board
    {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./board"],
     "quote": "Start both processes with the new binary."},
    {"do": "pass", "why": "a check by a person, not a command",
     "quote": "Open **My pins**. The list is in the same order as before and each pin has **Top**, **Up** "
              "and/or **Down**."},
    {"do": "pass", "why": "says what a command shows; observation 10 runs it",
     "quote": "`go tool tram db:status` in this folder, with `DATABASE_URL` set to a copy of the file, then "
              "lists `20261214230000` as applied."},
]

# Take it out. PINS.md, "Take it out".
ROLLBACK = [
    {"do": "stop", "signal": "TERM", "quote": "Stop both server processes."},
    {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./board-previous"],
     "quote": "Start both with last week's binary."},
    {"do": "pass", "why": "a command the guide says not to run",
     "quote": "**Do not run its `migrate`.**"},
    {"do": "pass", "why": "a step the guide says not to take", "quote": "**Do not restore the backup.**"},
]

# Put it back in. PINS.md, "Put it back in": "Follow [Put the new version in] again."
REUPGRADE = UPGRADE
