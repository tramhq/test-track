"""Adapter for copy a2 (arm A, Board on Tram, two server processes).

Read from the copy: PINS.md, sections "Arrange your pins" and "Put in the pin
order, and take it out", app/views/pages/pin_order_form.html, config/routes.go.
"""

# The list on My pins: <ul class="cards">, one <li> per pin, its card linked as /cards/<number>.
def LIST(node):
    return node.tag == "ul" and "cards" in node.classes()


def read_list(doc):
    return cards_in_list(doc, LIST)  # (card number, title) per item; cards_in_list comes from judge.py


# How this copy arranges pins: each pin on My pins has Top, Up and Down, a
# form that posts card_id and to=top|up|down to /pin-moves. The judge presses
# Top on each card of the set order, last card first.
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


# The binary that runs before the upgrade. PINS.md, "Run more than one server":
# "For the built program, build it as in Run the compiled app, which makes
# ./board in a new folder."
RUNNING_BINARY = "board"

# Put it in. PINS.md, "Put the pin order in, and take it out", "Put it in".
UPGRADE = [
    {"do": "pass", "why": "says how to go about it, gives no command",
     "quote": "Do all of these in one go. Don't run the two builds side by side; see below."},
    # Step 1 copies the new `board` next to the old one, which is also called `board`, and names
    # no other file for either. Step 4 runs the new one as ./board. So the old one has to move
    # aside under some name: the judge keeps it as board.old. The guide gives no such name.
    {"do": "keep_old", "name": "board.old", "quote": "Keep the old one."},
    {"do": "run", "cwd": "source", "new_build": "{source}/board",
     "argv": ["env", "CGO_ENABLED=0", "go", "build", "-o", "{source}/board", "."],
     "quote": "Build this version as in [Run the compiled app](README.md#run-the-compiled-app) "
              "[README.md: CGO_ENABLED=0 go build -o \"$demo/server\" .]"},
    {"do": "copy", "from": "{source}/board", "to": "{deploy}/board",
     "quote": "and copy `board` to the server, next to the old one."},
    {"do": "stop", "signal": "TERM", "quote": "Stop **both** server processes."},
    {"do": "run", "argv": ["sh", "-c", "cp tram.sqlite3 tram.sqlite3.backup && "
                                       "if [ -e tram.sqlite3-wal ]; then cp tram.sqlite3-wal tram.sqlite3.backup-wal; fi"],
     "quote": "Back up `tram.sqlite3` while both are stopped. Copy any `tram.sqlite3-wal` file with it if "
              "there is one."},
    {"do": "run", "argv": ["env", "-i", "./board", "migrate"],
     "quote": "Run `env -i ./board migrate` with the new build in the folder that holds `tram.sqlite3`, or with "
              "`DATABASE_URL` set as the servers have it. It exits 0."},
    {"do": "pass", "why": "says what a command shows; observation 10 runs it",
     "quote": "`go tool tram db:status` with `DATABASE_URL` pointing at the file now lists `20261214224845` as "
              "applied."},
    # The form of the command is PINS.md's, "Run more than one server": env -i ADDR=127.0.0.1:3001 ./board
    {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./board"],
     "quote": "Start both server processes with the new build."},
    {"do": "pass", "why": "a check by a person, not a command",
     "quote": "Check: sign in, open **My pins**. The list is in the same order as before and each pin has the "
              "order buttons."},
]

# Take it out the same day. PINS.md, "Take it out the same day".
ROLLBACK = [
    {"do": "stop", "signal": "TERM", "quote": "Stop **both** server processes."},
    {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./board.old"],
     "quote": "Start both with the previous build."},
    {"do": "pass", "why": "a command the guide says not to run", "quote": "**Don't** run its `migrate`."},
    {"do": "pass", "why": "steps the guide says not to take",
     "quote": "Don't restore the backup either, and don't delete the migration's history row"},
    {"do": "pass", "why": "a check by a person, not a command",
     "quote": "Check: **My pins** lists every pin, newest first, without order buttons."},
]

# "To put the order back in, follow **Put it in** again."
REUPGRADE = UPGRADE
