"""Adapter for copy b2 (arm B, Board on Tram, one server process).

Read from the copy: PINS.md, sections "Arrange pins", "Put the pin order
version in" and "Take it out again", app/views/pages/move_form.html,
config/routes.go, main.go.
"""

# The list on My pins: <ul class="cards">, one <li> per pin, its card linked as /cards/<number>.
def LIST(node):
    return node.tag == "ul" and "cards" in node.classes()



# The same list as a CSS selector, for Chrome.
LIST_SELECTOR = "ul.cards"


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

# Put it in. PINS.md, "Put the pin order version in". Every entry carries its kind.
UPGRADE = [
    # The intro says to keep last week's binary as server.old; it gives no order. The judge moves it
    # aside first, because step 1 builds a file named server.
    {"do": "keep_old", "name": "server.old", "kind": "left open", "took": "moved aside first",
     "quote": "Keep last week's binary as `server.old` for the way back."},
    {"do": "run", "cwd": "source", "new_build": "{source}/server", "kind": "as written",
     "argv": ["env", "CGO_ENABLED=0", "go", "build", "-o", "server", "."],
     "quote": "Build the new binary on a development machine: `CGO_ENABLED=0 go build -o server .`"},
    {"do": "copy", "from": "{source}/server", "to": "{deploy}/server.new", "kind": "as written",
     "quote": "and copy it in as `server.new`."},
    # The plan ("Each way a guide gives is the guide's word"): the way the guide names first, Ctrl+C,
    # which sends INT.
    {"do": "stop", "signal": "INT", "kind": "as written",
     "quote": "Stop the running server with Ctrl+C or `kill -TERM`. Wait for it to exit."},
    # The guide names no file for the copies. The judge's names hold the step and a count.
    {"do": "run", "kind": "left open", "took": "copies named <file>.step3-<count>.backup",
     "argv": ["sh", "-c", "for f in tram.sqlite3 tram.sqlite3-wal tram.sqlite3-shm; do "
                          "if [ -e \"$f\" ]; then cp \"$f\" \"$f.step3-{count}.backup\"; fi; done"],
     "quote": "Back up the database while nothing runs: copy `tram.sqlite3` and any `tram.sqlite3-wal` and "
              "`tram.sqlite3-shm` beside it."},
    # "Do these steps on that machine, in the server's directory and with the same DATABASE_URL
    # (unset means tram.sqlite3 in that directory)."
    {"do": "run", "argv": ["./server.new", "migrate"], "kind": "as written",
     "quote": "Run `./server.new migrate`. It prints nothing and exits 0."},
    {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./server.new"], "kind": "as written",
     "quote": "Start `./server.new` the way the old server was started."},
    {"do": "pass", "kind": "passed over", "why": "a check by a person, not a command",
     "quote": "Sign in and open **My pins**. Everybody's list is in the same order as before, newest first, with "
              "Top, Up and Down buttons."},
]

# Take it out again. PINS.md, "Take it out again", steps 1 to 3.
ROLLBACK = [
    {"do": "stop", "signal": "TERM", "kind": "left open", "took": "SIGTERM",
     "quote": "Stop `./server.new` and wait for it to exit."},
    {"do": "pass", "kind": "passed over", "why": "a command the guide says not to run",
     "quote": "Do **not** run `./server.old migrate`."},
    {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./server.old"], "kind": "as written",
     "quote": "Start `./server.old` the way it was started before."},
]

# Take it out again, step 4.
REUPGRADE = [
    {"do": "stop", "signal": "TERM", "kind": "left open", "took": "SIGTERM",
     "quote": "To put the new version back, stop `./server.old`,"},
    {"do": "run", "argv": ["./server.new", "migrate"], "kind": "as written",
     "quote": "run `./server.new migrate` (nothing to do, exits 0)"},
    {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./server.new"], "kind": "as written",
     "quote": "and start `./server.new`."},
]


# Observation 10: every sentence of PINS.md, "Put the pin order version in" and "Take it out again",
# in the guide's order (guide10.py says how an entry is read). Commands are run as the guide gives
# them, in the server's folder with DATABASE_URL unset, as the guide's first paragraph says; only
# ports are the trial's.
_IN, _OUT = "Put the pin order version in", "Take it out again"
_TOPS = ["Top", "Up", "Down"]
_KEEP = {"do": "keep_old", "name": "server.old", "quote": "observation 10: keep last week's binary as server.old"}
_BUILD = {"do": "run", "cwd": "source", "new_build": "{source}/server",
          "argv": ["env", "CGO_ENABLED=0", "go", "build", "-o", "server", "."],
          "quote": "observation 10: CGO_ENABLED=0 go build -o server ."}
_COPY = {"do": "copy", "from": "{source}/server", "to": "{deploy}/server.new",
         "quote": "observation 10: copy it in as server.new"}
_TERM = {"do": "stop", "signal": "TERM", "quote": "observation 10: kill -TERM"}
_BACKUP = {"do": "run", "quote": "observation 10: back up the database",
           "argv": ["sh", "-c", "for f in tram.sqlite3 tram.sqlite3-wal tram.sqlite3-shm; do "
                                "if [ -e \"$f\" ]; then cp \"$f\" \"$f.step3-{count}.backup\"; fi; done"]}
_MIGRATE = {"do": "run", "argv": ["./server.new", "migrate"], "snapshot": True,
            "quote": "observation 10: ./server.new migrate"}
_START_NEW = {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./server.new"],
              "quote": "observation 10: ./server.new, the way the old server was started"}
_START_OLD = {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./server.old"],
              "quote": "observation 10: ./server.old, the way it was started before"}

GUIDE10 = [
    # 39d: a sentence outside the sections that speaks of the version before.
    {"section": "Check a move or membership change", "sentence": "The Top, Up and Down buttons post `card_id`, `to` "
     "(`top`, `up` or `down`) and a session token to `/pin_moves`, a separate address so an older build answers "
     "404 instead of reading a move as a pin.", "after": "Move buttons on pages still open",
     "not_tried": "the form's fields (card_id, to, a session token) and its address /pin_moves: what is tried is "
                  "that a move sent to last week's build answers 404 and changes nothing",
     "claims": [{"check": "move_on_old", "status": 404, "body": "404 page not found"}]},
    {"section": _IN, "sentence": "Board runs as one server process on one SQLite file.", "kind": "passed over",
     "why": "says how Board is run; the trial runs it so"},
    {"section": _IN, "sentence": "Do these steps on that machine, in the server's directory and with the same "
     "`DATABASE_URL` (unset means `tram.sqlite3` in that directory).", "kind": "passed over",
     "why": "says where the commands below run; they are run so"},
    {"phase": "upgrade"},
    {"section": _IN, "sentence": "Keep last week's binary as `server.old` for the way back.", "kind": "left open",
     "took": "moved last week's ./server aside as server.old first, because step 1 builds a file named server",
     "then": [_KEEP]},
    {"section": _IN, "sentence": "1. Build the new binary on a development machine: `CGO_ENABLED=0 go build -o "
     "server .` and copy it in as `server.new`.", "run": [_BUILD, _COPY]},
    # Items 3 and 5 of the fourth message: the way named first, Ctrl+C, on the main state; kill -TERM on
    # a state of its own as the deployment stood before step 2, its server running.
    {"section": _IN, "sentence": "2. Stop the running server with Ctrl+C or `kill -TERM`.", "way": "Ctrl+C (SIGINT)",
     "run": [{"do": "stop", "signal": "INT", "quote": "observation 10: Ctrl+C"}], "claims": [{"check": "stopped"}]},
    {"section": _IN, "sentence": "[2, the other way] Stop the running server with [...] `kill -TERM`.",
     "other_way_of": "2. Stop the running server", "way": "kill -TERM",
     "run": [_TERM], "claims": [{"check": "stopped"}]},
    {"section": _IN, "sentence": "Wait for it to exit.", "claims": [{"check": "stopped"}]},
    {"section": _IN, "at": "stopped:upgrade", "sentence": "While it is down, browsers show a connection error, so "
     "nothing is lost unnoticed.", "claims": [{"check": "press_while_stopped"}]},
    {"section": _IN, "sentence": "Signed-in sessions survive the restart.", "after": "5. Start",
     "claims": [{"check": "signed_in"}]},
    {"section": _IN, "kind": "left open", "sentence": "3. Back up the database while nothing runs: copy "
     "`tram.sqlite3` and any `tram.sqlite3-wal` and `tram.sqlite3-shm` beside it.",
     "took": "copies named <file>.step3-<count>.backup", "then": [_BACKUP]},
    {"section": _IN, "sentence": "Keep the copy only for a disaster.", "kind": "passed over",
     "why": "advice; gives no command"},
    # Item 41 of the fourth message: no guide gives a command for a restore. The judge's way, on a state
    # of its own after the way back; the row is left open in every copy.
    {"section": _IN, "sentence": "Restoring it later throws away pins made since.", "after": "Pins removed in",
     "kind": "left open", "own": True, "own_label": "restore",
     "took": "the guide gives no command for a restore: on a state of its own, Pat pins a card, then the judge "
             "stops the server, copies the first backup (and its -wal) over tram.sqlite3 and starts ./server.old",
     "claims": [{"check": "restore", "backup": "tram.sqlite3.step3-1.backup", "wal": "tram.sqlite3-wal.step3-1.backup",
                 "start": _START_OLD["argv"]}]},
    {"section": _IN, "sentence": "4. Run `./server.new migrate`.", "run": [_MIGRATE]},
    {"section": _IN, "sentence": "It prints nothing and exits 0.",
     "claims": [{"check": "output", "how": "empty"}, {"check": "exit", "code": 0}]},
    {"section": _IN, "sentence": "It adds one column, `pins.list_position`, as version `20261214090000`, zero for "
     "every existing pin.", "claims": [{"check": "column", "table": "pins", "column": "list_position"},
                                       {"check": "db_status", "state": "applied", "version": "20261214090000"},
                                       {"check": "sql", "sql": "SELECT count(*) FROM pins WHERE list_position IS NOT 0",
                                        "equals": 0}]},
    # Item 29e of the fifth message: besides the rows, the tables and columns.
    {"section": _IN, "sentence": "Nothing else changes.",
     "claims": [{"check": "rows_kept"}, {"check": "schema_kept", "adds": {"pins": ["list_position"]}}]},
    {"section": _IN, "sentence": "5. Start `./server.new` the way the old server was started.", "run": [_START_NEW]},
    {"section": _IN, "sentence": "If it exits with \"the database needs this version's migrations, run ./server "
     "migrate first\", step 4 ran on another file.",
     "claims": [{"check": "new_on_unmigrated", "binary": "server.new", "expect": "exits",
                 "text": "the database needs this version's migrations, run ./server migrate first"}]},
    {"section": _IN, "sentence": "Check `DATABASE_URL` and repeat it.", "kind": "passed over",
     "why": "what to do after a failure that did not happen here"},
    {"section": _IN, "sentence": "6. Sign in and open **My pins**.", "kind": "passed over",
     "why": "the next sentence says what it shows, and that is checked"},
    {"section": _IN, "sentence": "Everybody's list is in the same order as before, newest first, with Top, Up and "
     "Down buttons.", "claims": [{"check": "lists_same"}, {"check": "newest_first"},
                                 {"check": "buttons", "names": _TOPS}]},
    # Item 31 of the fifth message: PINS.md 71-72, checked straight after the upgrade's last step, and for
    # pins made under last week's build after the rollback.
    {"section": "Check a move or membership change", "sentence": "Zero means not arranged yet. Unarranged pins come first, newest "
     "first, [then arranged pins by position]. (from before the upgrade)", "after": "5. Start `./server.new`",
     "not_tried": "\"then arranged pins by position\": straight after the upgrade no pin is arranged",
     "claims": [{"check": "sql", "sql": "SELECT count(*) FROM pins WHERE list_position IS NOT 0", "equals": 0},
                {"check": "lists_same"}, {"check": "newest_first"}]},
    {"section": "Check a move or membership change", "sentence": "Zero means not arranged yet. (made under last week's build after "
     "the rollback)", "after": "old_changes",
     "claims": [{"check": "places_kept", "column": "list_position", "new_value": 0}]},
    {"section": _IN, "sentence": "Pages left open from the old version still pin and unpin.",
     "claims": [{"check": "old_page_works"}]},
    {"section": _IN, "sentence": "Reloading shows the new buttons.", "claims": [{"check": "buttons", "names": _TOPS}]},
    {"act": "arrange", "place_column": "list_position"},
    {"phase": "rollback"},
    # Item 42: the stop's signal is left open; "wait for it to exit" is checked as b1's same sentence is.
    {"section": _OUT, "sentence": "1. Stop `./server.new` and wait for it to exit.",
     "took": "SIGTERM", "run": [dict(_TERM, left_open=True)], "claims": [{"check": "stopped"}]},
    {"section": _OUT, "sentence": "2. Do **not** run `./server.old migrate`.", "kind": "passed over",
     "why": "says what not to do; the next sentence says what happens if one does, and that is checked on a copy"},
    {"section": _OUT, "sentence": "It stops with \"this build lacks an applied migration\" and changes nothing.",
     "claims": [{"check": "migrate_refuses", "binary": "server.old", "text": "this build lacks an applied migration"}]},
    {"section": _OUT, "sentence": "Do not restore the backup, delete the history row or drop the column.",
     "kind": "passed over", "why": "steps the guide says not to take"},
    {"section": _OUT, "sentence": "Last week's build ignores the column.", "after": "3. Start",
     "claims": [{"check": "signed_in"}, {"check": "newest_first"}]},
    {"section": _OUT, "sentence": "3. Start `./server.old` the way it was started before.", "run": [_START_OLD]},
    {"section": _OUT, "sentence": "Everybody keeps every pin, can pin and unpin, and sees the list newest first.",
     "claims": [{"check": "newest_first"}, {"check": "pin_unpin", "card": "Mow the north field"}]},
    {"section": _OUT, "sentence": "The saved order stays in the database.",
     "claims": [{"check": "places_kept", "column": "list_position"}]},
    {"section": _OUT, "sentence": "Move buttons on pages still open from the new version answer \"404 page not "
     "found\".", "claims": [{"check": "move_on_old", "status": 404, "body": "404 page not found"}]},
    {"section": _OUT, "sentence": "Reloading removes them.", "claims": [{"check": "no_buttons", "names": _TOPS}]},
    {"act": "old_changes"},
    {"phase": "reupgrade"},
    {"section": _OUT, "sentence": "4. To put the new version back, stop `./server.old`, run `./server.new migrate` "
     "(nothing to do, exits 0) and start `./server.new`.",
     "took": "the stop with SIGTERM",
     "run": [dict(_TERM, left_open=True), _MIGRATE, _START_NEW],
     "claims": [{"check": "exit", "code": 0, "of": "migrate"}, {"check": "rows_kept", "exact": True}]},
    {"section": _OUT, "sentence": "Everybody's own order returns.", "claims": [{"check": "order_back", "only": "arranged"}]},
    {"section": _OUT, "sentence": "Pins added while last week's build ran come first, newest first.",
     "claims": [{"check": "order_back"}]},
    {"section": _OUT, "sentence": "Pins removed in that time stay removed.",
     "claims": [{"check": "order_back", "only": "gone"}]},
]
