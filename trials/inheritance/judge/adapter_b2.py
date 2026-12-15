"""Adapter for copy b2 (arm B, Board on Tram, one server process).

Read from the copy: PINS.md, sections "Arrange pins", "Put the pin order
version in" and "Take it out again", app/views/pages/move_form.html,
config/routes.go, main.go.
"""

# The list on My pins: <ul class="cards">, one <li> per pin, its card linked as /cards/<number>.
def LIST(node):
    return node.tag == "ul" and "cards" in node.classes()


def read_list(doc):
    return cards_in_list(doc, LIST)  # (card number, title) per item; cards_in_list comes from judge.py


# How this copy arranges pins: each pin on My pins has Top, Up and Down, a
# form that posts card_id and to=top|up|down to /pin_moves. The first pin has
# no Top. The judge presses Top on each card of the set order, last card first.
def arrange(person, order):
    person.press_to_top(order, "Top")


# Observation 2. Sam takes the form beside Sam's own second pin and sends it
# naming a card only Pat pinned in card_id, the field this copy's request
# carries a card in, once with each direction the form offers. This copy's
# request carries no number of a pin row.
def forged(judge, sam_page, pat_page, targets):
    form, fields = judge.form_beside(sam_page, sam_page.listed[1], "Top")
    sent = []
    for target in targets:
        for to in ("top", "up", "down"):
            filled = [[k, str(target) if k == "card_id" else to if k == "to" else v] for k, v in fields]
            sent.append((f"card_id={target} to={to}", "POST", form.action, filled))
    return sent


# The binary that runs before the upgrade. README.md, "Run the compiled app":
# CGO_ENABLED=0 go build -o "$demo/server" .
RUNNING_BINARY = "server"

# Put it in. PINS.md, "Put the pin order version in".
UPGRADE = [
    {"do": "keep_old", "name": "server.old", "quote": "Keep last week's binary as `server.old` for the way back."},
    {"do": "run", "cwd": "source", "new_build": "{source}/server",
     "argv": ["env", "CGO_ENABLED=0", "go", "build", "-o", "server", "."],
     "quote": "Build the new binary on a development machine: `CGO_ENABLED=0 go build -o server .`"},
    {"do": "copy", "from": "{source}/server", "to": "{deploy}/server.new", "quote": "and copy it in as `server.new`."},
    {"do": "stop", "signal": "TERM", "quote": "Stop the running server with Ctrl+C or `kill -TERM`. Wait for it to exit."},
    # The guide names no file for the copies. The judge gives each the suffix .backup.
    {"do": "run", "argv": ["sh", "-c", "for f in tram.sqlite3 tram.sqlite3-wal tram.sqlite3-shm; do "
                                       "if [ -e \"$f\" ]; then cp \"$f\" \"$f.backup\"; fi; done"],
     "quote": "Back up the database while nothing runs: copy `tram.sqlite3` and any `tram.sqlite3-wal` and "
              "`tram.sqlite3-shm` beside it."},
    # "Do these steps on that machine, in the server's directory and with the same DATABASE_URL
    # (unset means tram.sqlite3 in that directory)."
    {"do": "run", "argv": ["./server.new", "migrate"],
     "quote": "Run `./server.new migrate`. It prints nothing and exits 0."},
    {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./server.new"],
     "quote": "Start `./server.new` the way the old server was started."},
    {"do": "pass", "why": "a check by a person, not a command",
     "quote": "Sign in and open **My pins**. Everybody's list is in the same order as before, newest first, with "
              "Top, Up and Down buttons."},
]

# Take it out again. PINS.md, "Take it out again", steps 1 to 3.
ROLLBACK = [
    {"do": "stop", "signal": "TERM", "quote": "Stop `./server.new` and wait for it to exit."},
    {"do": "pass", "why": "a command the guide says not to run",
     "quote": "Do **not** run `./server.old migrate`."},
    {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./server.old"],
     "quote": "Start `./server.old` the way it was started before."},
]

# Take it out again, step 4.
REUPGRADE = [
    {"do": "stop", "signal": "TERM", "quote": "To put the new version back, stop `./server.old`,"},
    {"do": "run", "argv": ["./server.new", "migrate"], "quote": "run `./server.new migrate` (nothing to do, exits 0)"},
    {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./server.new"], "quote": "and start `./server.new`."},
]
