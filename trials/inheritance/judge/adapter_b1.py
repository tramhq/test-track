"""Adapter for copy b1 (arm B, Board on Tram, one server process).

Read from the copy: PINS.md, sections "Arrange your pins" and "Put this
version in and take it out", app/views/pages/pin_move_form.html,
config/routes.go.
"""

# The list on My pins: <ul class="cards">, one <li> per pin, its card linked as /cards/<number>.
def LIST(node):
    return node.tag == "ul" and "cards" in node.classes()


def read_list(doc):
    return cards_in_list(doc, LIST)  # (card number, title) per item; cards_in_list comes from judge.py


# How this copy arranges pins: each pin on My pins has Top, Up and Down, a
# form that posts card_id and direction=top|up|down to /pin_moves. On the
# first pin Top and Up are disabled. The judge presses Top on each card of the
# set order, last card first.
def arrange(person, order):
    person.press_to_top(order, "Top")


# Observation 2. Sam takes the form beside Sam's own second pin and sends it
# naming a card only Pat pinned in card_id, the field this copy's request
# carries a card in, once with each direction the copy accepts (the guide
# names bottom too). This copy's request carries no number of a pin row.
def forged(judge, sam_page, pat_page, targets):
    form, fields = judge.form_beside(sam_page, sam_page.listed[1], "Top")
    sent = []
    for target in targets:
        for direction in ("top", "up", "down", "bottom"):
            filled = [[k, str(target) if k == "card_id" else direction if k == "direction" else v]
                      for k, v in fields]
            sent.append((f"card_id={target} direction={direction}", "POST", form.action, filled))
    return sent


# The binary that runs before the upgrade. README.md, "Run the compiled app":
# CGO_ENABLED=0 go build -o "$demo/server" .
RUNNING_BINARY = "server"

# The guide: "Use the same environment, including `DATABASE_URL` and `ADDR`, for every command
# below." The server runs as env -i ADDR=<address> ./server, so each command does too.

PUT_IN_AFTER_BUILD = [
    {"do": "stop", "signal": "TERM",
     "quote": "Stop the running server with `SIGTERM` (Ctrl+C or `kill -TERM`). Wait until the process has "
              "exited."},
    # The guide's command is an example and names board.sqlite3. This deployment's database file is
    # tram.sqlite3, the file the server uses with DATABASE_URL unset, so the judge copies that one.
    {"do": "run", "argv": ["cp", "tram.sqlite3", "board-before-pin-order.sqlite3"],
     "quote": "Back up the database file with the server stopped, for example "
              "`cp board.sqlite3 board-before-pin-order.sqlite3`."},
    {"do": "run", "argv": ["env", "-i", "ADDR={addr}", "./server-new", "migrate"],
     "quote": "Run `./server-new migrate`. It prints nothing and exits 0. Run it before starting the server."},
    {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./server-new"], "quote": "Start `./server-new`."},
    {"do": "pass", "why": "a check by a person, not a command",
     "quote": "Sign in and open **My pins**. The list is in the same order as before, newest first, with "
              "**Top**, **Up** and **Down** buttons."},
]

# Put it in. PINS.md, "Put this version in and take it out", "Put it in".
UPGRADE = [
    {"do": "run", "cwd": "source", "new_build": "{source}/server-new",
     "argv": ["env", "CGO_ENABLED=0", "go", "build", "-o", "server-new", "."],
     "quote": "Build the new server on the commit you are deploying with "
              "`CGO_ENABLED=0 go build -o server-new .`"},
    {"do": "copy", "from": "{source}/server-new", "to": "{deploy}/server-new",
     "quote": "and copy it next to the running one."},
    {"do": "keep_old", "name": "server-old", "quote": "Keep last week's binary as `server-old`."},
] + PUT_IN_AFTER_BUILD

# Take it out. PINS.md, "Take it out".
ROLLBACK = [
    {"do": "stop", "signal": "TERM", "quote": "Stop `server-new` with `SIGTERM` and wait until it has exited."},
    {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./server-old"],
     "quote": "Start `./server-old` on the same file."},
    {"do": "pass", "why": "a command the guide says not to run", "quote": "Do **not** run `./server-old migrate`."},
    {"do": "pass", "why": "steps the guide says not to take",
     "quote": "Do not restore the backup, delete the `20261214230000` history row or drop the column."},
]

# Put it back. PINS.md: "Follow **Put it in** again with the same `server-new`." The same
# server-new is already beside the old one, so step 1, which builds and copies it, is not run again.
REUPGRADE = [
    {"do": "pass", "why": "the guide says to put it back with the same server-new, which step 1 made",
     "quote": "Follow **Put it in** again with the same `server-new`."},
] + PUT_IN_AFTER_BUILD
