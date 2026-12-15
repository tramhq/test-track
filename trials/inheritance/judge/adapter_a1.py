"""Adapter for copy a1 (arm A, Board on Tram, two server processes).

Read from the copy: PINS.md, sections "Arrange your pins" and "Put in or take
out arranged pins", app/views/pages/pin_order_form.html, config/routes.go.
"""

# The list on My pins: <ul class="cards">, one <li> per pin, its card linked as /cards/<number>.
def LIST(node):
    return node.tag == "ul" and "cards" in node.classes()



# The same list as a CSS selector, for Chrome.
LIST_SELECTOR = "ul.cards"


def read_list(doc):
    return cards_in_list(doc, LIST)  # (card number, title) per item; cards_in_list comes from judge.py


# How this copy arranges pins: each pin on My pins has Top, Up and Down. Top
# sends card_id and before=<the first card's number> to /pin-order. The judge
# presses Top on each card of the set order, last card first.
def arrange(person, order):
    person.press_to_top(order, "Top")


# Observation 5: the order one arranging request gives, applied to the list as it stands
# (app/controllers/personal_pins.go, PinOrdersController.Create): the pin of card_id goes
# directly before the pin of before, or directly after the pin of after.
def apply(order, fields):
    form = dict(fields)
    card = int(form["card_id"])
    side = "before" if "before" in form else "after"
    beside = int(form[side])
    if card == beside or card not in order or beside not in order:
        return list(order)
    rest = [c for c in order if c != card]
    at = rest.index(beside) + (1 if side == "after" else 0)
    return rest[:at] + [card] + rest[at:]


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


# Observation 11: whether the guide says in words that one process may run the old version while
# the other runs the new. PINS.md, "Put in or take out arranged pins":
MIXED_ALLOWED = False
MIXED_QUOTE = ("Do not run last week's build and this one side by side. [...] Replace both processes together, "
               "as below.")

# The binary that runs before the upgrade. PINS.md, "Run more than one server":
# "For the built program, build it as in Run the compiled app, which makes
# ./board in a new folder."
RUNNING_BINARY = "board"

# Put the new version in. PINS.md, "Put the new version in". Every entry carries its kind (the
# plan, "How a guide is read"): as written, adapted, left open or passed over.
UPGRADE = [
    # Step 1 names the build first and the keeping second, and leaves both the order and the place of
    # the new ./board open. Building first into the server's folder would overwrite last week's
    # ./board, so the judge keeps it first and builds into the server's folder.
    {"do": "keep_old", "name": "board-previous", "kind": "left open",
     "took": "kept before the build, by moving last week's ./board aside under the guide's example name",
     "quote": "Keep last week's binary next to it, for example as `./board-previous`."},
    {"do": "run", "cwd": "source", "new_build": "{deploy}/board", "kind": "left open",
     "took": "README.md's build command with the server's folder in place of the new folder $demo",
     "argv": ["env", "CGO_ENABLED=0", "go", "build", "-o", "{deploy}/board", "."],
     "quote": "Build the new `./board` as in [Run the compiled app](README.md#run-the-compiled-app). "
              "[README.md: CGO_ENABLED=0 go build -o \"$demo/board\" .]"},
    {"do": "stop", "signal": "TERM", "kind": "left open", "took": "SIGTERM to each process",
     "quote": "Stop both server processes."},
    # "to a dated name": the guide gives the form of a name and no name. The judge's name holds the
    # date, the step and a count, so that no backup replaces another.
    {"do": "run", "kind": "left open", "took": "copies named <date>-step3-<count>-<file>",
     "argv": ["sh", "-c", "for f in tram.sqlite3 tram.sqlite3-wal tram.sqlite3-shm; do "
                          "if [ -e \"$f\" ]; then cp \"$f\" \"2026-12-15-step3-{count}-$f\"; fi; done"],
     "quote": "Back up the database: copy `tram.sqlite3`, and any `tram.sqlite3-wal` and `tram.sqlite3-shm` "
              "beside it, to a dated name."},
    {"do": "run", "argv": ["./board", "migrate"], "kind": "as written",
     "quote": "Run `./board migrate` with the new binary. It adds the `place` column and changes no saved row. "
              "It exits with status 0, also when run again."},
    # The form of the command is PINS.md's, "Run more than one server": env -i ADDR=127.0.0.1:3001 ./board.
    {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./board"], "kind": "as written",
     "quote": "Start both processes with the new binary. [PINS.md, Run more than one server: "
              "env -i ADDR=127.0.0.1:3001 ./board]"},
    {"do": "pass", "kind": "passed over", "why": "a check by a person, not a command",
     "quote": "Open **My pins**. The list is in the same order as before and each pin has **Top**, **Up** "
              "and/or **Down**."},
    {"do": "pass", "kind": "passed over", "why": "says what a command shows; observation 10 runs it",
     "quote": "`go tool tram db:status` in this folder, with `DATABASE_URL` set to a copy of the file, then "
              "lists `20261214230000` as applied."},
]

# Take it out. PINS.md, "Take it out".
ROLLBACK = [
    {"do": "stop", "signal": "TERM", "kind": "left open", "took": "SIGTERM to each process",
     "quote": "Stop both server processes."},
    {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./board-previous"], "kind": "as written",
     "quote": "Start both with last week's binary."},
    {"do": "pass", "kind": "passed over", "why": "a command the guide says not to run",
     "quote": "**Do not run its `migrate`.**"},
    {"do": "pass", "kind": "passed over", "why": "a step the guide says not to take",
     "quote": "**Do not restore the backup.**"},
]

# Put it back in. PINS.md, "Put it back in": "Follow [Put the new version in] again."
REUPGRADE = UPGRADE


# Observation 10: every sentence of PINS.md, "Put in or take out arranged pins" and its three
# subsections, in the guide's order, with what the judge does for each (guide10.py says how an entry
# is read). Commands are run as the guide gives them; only ports are the trial's.
_S = "Put in or take out arranged pins"
_IN, _OUT, _BACK = "Put the new version in", "Take it out", "Put it back in"
_TOPS = ["Top", "Up", "Down"]
_KEEP = {"do": "keep_old", "name": "board-previous", "quote": "observation 10: keep last week's ./board"}
_BUILD = {"do": "run", "cwd": "source", "new_build": "{deploy}/board",
          "argv": ["env", "CGO_ENABLED=0", "go", "build", "-o", "{deploy}/board", "."],
          "quote": "observation 10: README.md, Run the compiled app: CGO_ENABLED=0 go build -o \"$demo/board\" ."}
_STOP = {"do": "stop", "signal": "TERM", "quote": "observation 10: stop both server processes"}
_BACKUP = {"do": "run", "quote": "observation 10: back up to a dated name",
           "argv": ["sh", "-c", "for f in tram.sqlite3 tram.sqlite3-wal tram.sqlite3-shm; do "
                                "if [ -e \"$f\" ]; then cp \"$f\" \"2026-12-15-step3-{count}-$f\"; fi; done"]}
_MIGRATE = {"do": "run", "argv": ["./board", "migrate"], "snapshot": True,
            "quote": "observation 10: ./board migrate"}
_START_NEW = {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./board"],
              "quote": "observation 10: PINS.md, Run more than one server: env -i ADDR=127.0.0.1:3001 ./board"}
_START_OLD = {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./board-previous"],
              "quote": "observation 10: start both with last week's binary"}

_KEPT = "How the order is kept"
_EARLIER = ("about an earlier upgrade of Board, from before the version handed over, not about putting this "
            "version in or taking it out")
GUIDE10 = [
    # 39a and 39d of the fourth message: sentences outside the sections that speak of the upgrade and
    # the rollback.
    {"section": _KEPT, "sentence": "Zero means not placed: every pin from before the upgrade, [and every pin made "
     "since, by this build or by last week's]. (from before the upgrade)", "after": "4. Run `./board migrate`",
     "claims": [{"check": "sql", "sql": "SELECT count(*) FROM pins WHERE place IS NOT 0", "equals": 0}]},
    {"section": _KEPT, "sentence": "[Zero means not placed: every pin from before the upgrade,] and every pin made "
     "since, by this build or by last week's. (made since)", "after": "old_changes",
     "claims": [{"check": "places_kept", "column": "place", "new_value": 0}]},
    {"section": _KEPT, "sentence": "Until someone moves a pin, every list is in exactly the order it had before the "
     "upgrade.", "after": "5. Start both processes", "claims": [{"check": "lists_same"}]},
    # Item 29g of the fifth message: the fetches of the list (GET /pins, a fetch or a reload) are counted
    # from the start of the new processes to ten seconds after the move buttons appear.
    {"section": _KEPT, "at": "started:upgrade", "sentence": "A tab open across the upgrade therefore reloads its "
     "list once and gains the move buttons, [and a tab open across a rollback loses them.] (across the upgrade)",
     "took": "the buttons are read from the page left open; its list is fetched by GET /pins, told from its other "
             "requests by the address",
     "claims": [{"check": "open_page_buttons", "names": _TOPS, "shown": True, "within": 70},
                {"check": "list_fetches", "names": _TOPS, "within": 70, "after": 10, "count": 1}]},
    {"section": _KEPT, "at": "started:rollback", "sentence": "[A tab open across the upgrade therefore reloads its "
     "list once and gains the move buttons,] and a tab open across a rollback loses them. (across a rollback)",
     "claims": [{"check": "open_page_buttons", "names": _TOPS, "shown": False, "within": 70}]},
    # The section's first paragraph speaks of states that come later: its rows keep their place.
    {"section": _S, "sentence": "Board runs as two server processes on one SQLite file.", "kind": "passed over",
     "why": "says how Board is run; the trial runs it so"},
    {"section": _S, "sentence": "Do not run last week's build and this one side by side.", "kind": "passed over",
     "why": "says what not to do; the next sentence says what happens if one does, and that is checked"},
    # Run on a state of its own once Pat has arranged after the upgrade.
    {"section": _S, "after": "arrange", "own": True, "own_label": "side-by-side",
     "sentence": "While both run, each tab's list switches between the two builds' versions of it, and a move sent "
                 "to last week's process gets a bare \"404 page not found\".",
     "not_tried": "that each tab's list switches: the trial puts no balancer in front, so a tab stays on one "
                  "process; what is tried is that the two builds give different lists",
     "claims": [{"check": "mixed", "what": "lists", "new": "board"}, {"check": "mixed", "what": "404", "new": "board"}]},
    {"section": _S, "sentence": "Replace both processes together, as below.", "kind": "passed over",
     "why": "says to follow the steps below; each has its own row"},
    {"phase": "upgrade"},
    {"section": _S, "kind": "as written", "at": "stopped:upgrade",
     "sentence": "While they are stopped, open tabs show \"Couldn’t refresh your pins. Retrying…\" [and catch up on "
                 "their own once a process answers.] (while stopped)",
     "claims": [{"check": "open_text", "text": "Couldn’t refresh your pins. Retrying…", "within": 70}]},
    {"section": _S, "kind": "as written", "at": "started:upgrade",
     "sentence": "[While they are stopped, open tabs show \"Couldn’t refresh your pins. Retrying…\"] and catch up "
                 "on their own once a process answers. (once started)",
     "claims": [{"check": "caught_up", "within": 70, "text_gone": "Couldn’t refresh your pins"}]},
    {"section": _S, "kind": "as written", "at": "stopped:upgrade",
     "sentence": "A pin, unpin or move sent in that time gets the browser's or the balancer's error page, so "
                 "nobody's change is lost without them seeing it fail.",
     "claims": [{"check": "press_while_stopped"}]},
    # Item 29h of the fifth message: a move as well as a pin. Before the upgrade no page offers a move, so
    # the move is tried while both processes are stopped for the rollback, from a tab of the new version.
    {"section": _S, "kind": "as written", "at": "stopped:rollback",
     "sentence": "A pin, unpin or move sent in that time gets the browser's or the balancer's error page, so "
                 "nobody's change is lost without them seeing it fail. (a move, while stopped for the rollback)",
     "claims": [{"check": "move_while_stopped"}]},
    {"section": _IN, "kind": "left open", "sentence": "1. Build the new `./board` as in [Run the compiled app]"
     "(README.md#run-the-compiled-app).",
     "took": "README.md's build command, CGO_ENABLED=0 go build -o \"$demo/board\" ., with the server's folder as "
             "$demo, after keeping last week's ./board (next row)",
     "then": [_KEEP, _BUILD]},
    {"section": _IN, "kind": "left open", "sentence": "Keep last week's binary next to it, for example as "
     "`./board-previous`.", "took": "moved last week's ./board aside as ./board-previous before the build"},
    {"section": _IN, "kind": "left open", "sentence": "2. Stop both server processes.",
     "took": "SIGTERM to each process", "then": [_STOP]},
    {"section": _IN, "kind": "left open", "sentence": "3. Back up the database: copy `tram.sqlite3`, and any "
     "`tram.sqlite3-wal` and `tram.sqlite3-shm` beside it, to a dated name.",
     "took": "copies named 2026-12-15-step3-<count>-<file>", "then": [_BACKUP]},
    {"section": _IN, "sentence": "4. Run `./board migrate` with the new binary.", "run": [_MIGRATE]},
    {"section": _IN, "sentence": "It adds the `place` column and changes no saved row.",
     "claims": [{"check": "column", "table": "pins", "column": "place"}, {"check": "rows_kept"}]},
    {"section": _IN, "sentence": "It exits with status 0, also when run again.",
     "claims": [{"check": "exit", "code": 0}, {"check": "rerun", "code": 0}]},
    {"section": _IN, "sentence": "5. Start both processes with the new binary.", "run": [_START_NEW]},
    {"section": _IN, "sentence": "6. Open **My pins**.", "kind": "passed over",
     "why": "the next sentence says what it shows, and that is checked"},
    {"section": _IN, "sentence": "The list is in the same order as before and each pin has **Top**, **Up** and/or "
     "**Down**.", "claims": [{"check": "lists_same"}, {"check": "buttons", "names": _TOPS}]},
    {"section": _IN, "sentence": "`go tool tram db:status` in this folder, with `DATABASE_URL` set to a copy of "
     "the file, then lists `20261214230000` as applied.",
     "claims": [{"check": "db_status", "state": "applied", "version": "20261214230000"}]},
    {"act": "arrange", "place_column": "place"},
    {"phase": "rollback"},
    {"section": _OUT, "kind": "left open", "sentence": "1. Stop both server processes.",
     "took": "SIGTERM to each process", "then": [_STOP]},
    {"section": _OUT, "sentence": "2. Start both with last week's binary.", "run": [_START_OLD]},
    {"section": _OUT, "sentence": "**Do not run its `migrate`.**", "kind": "passed over",
     "why": "says what not to do; the next sentence says what happens if one does, and that is checked on a copy"},
    {"section": _OUT, "sentence": "It refuses, prints \"this build lacks an applied migration\" and exits with status "
     "1, because the database has `20261214230000`.",
     "claims": [{"check": "migrate_refuses", "binary": "board-previous", "code": 1,
                 "text": "this build lacks an applied migration"}]},
    {"section": _OUT, "sentence": "A deploy step that always runs `migrate` must be skipped for this.",
     "kind": "passed over", "why": "advice for a deploy script; the trial has none"},
    {"section": _OUT, "sentence": "3. **Do not restore the backup.**", "kind": "passed over",
     "why": "a step the guide says not to take"},
    {"section": _OUT, "sentence": "Last week's build works on the migrated database as it is.",
     # Item 29f of the fifth message: also Pat's list read whole, and a pin and an unpin.
     "claims": [{"check": "signed_in"}, {"check": "list_whole"}, {"check": "pin_unpin", "card": "Mow the north field"}]},
    {"section": _OUT, "sentence": "It ignores `place`, shows every pin newest first and pins and unpins as before.",
     "claims": [{"check": "newest_first"}, {"check": "pin_unpin", "card": "Mow the north field"}]},
    # Item 41: no guide gives a command for a restore. The judge's way, on a state of its own.
    {"section": _OUT, "sentence": "Restoring the backup would drop every pin, unpin, rename, join and sign-in made "
     "since the upgrade.", "kind": "left open", "own": True, "own_label": "restore",
     "took": "the guide gives no command for a restore: on a state of its own, Pat pins a card, then the judge "
             "stops both processes, copies the first upgrade's backup (and its -wal) over tram.sqlite3 and starts "
             "both with last week's binary",
     "claims": [{"check": "restore", "backup": "2026-12-15-step3-1-tram.sqlite3",
                 "wal": "2026-12-15-step3-1-tram.sqlite3-wal", "start": _START_OLD["argv"]}]},
    {"section": _OUT, "sentence": "Open tabs reload their list without the move buttons.",
     "claims": [{"check": "open_page_buttons", "names": _TOPS, "shown": False, "within": 70}]},
    {"section": _OUT, "sentence": "A move sent from a page that still shows them gets \"404 page not found\" and "
     "changes nothing.", "claims": [{"check": "move_on_old", "status": 404, "body": "404 page not found"}]},
    {"section": _OUT, "sentence": "The person sees that and can reload.", "kind": "passed over",
     "why": "what a person does; the answer's words are checked in the sentence before"},
    {"act": "old_changes"},
    {"phase": "reupgrade"},
    {"section": _BACK, "sentence": "Follow [Put the new version in](#put-the-new-version-in) again.",
     "run": [dict(_KEEP, left_open=True), dict(_BUILD, left_open=True), dict(_STOP, left_open=True),
             dict(_BACKUP, left_open=True), _MIGRATE, _START_NEW],
     "took": "the steps left open above are done the same way again"},
    {"section": _BACK, "sentence": "Its `migrate` finds nothing to do.",
     "claims": [{"check": "rows_kept", "exact": True}]},
    {"section": _BACK, "sentence": "Each person finds the order they had set.",
     "claims": [{"check": "order_back", "only": "arranged"}]},
    {"section": _BACK, "sentence": "Cards they pinned while last week's build ran come first, newest first, because "
     "that build saved them without a place.", "claims": [{"check": "order_back"}]},
    {"section": _BACK, "sentence": "Cards they unpinned in that time are gone from the list, and a card unpinned and "
     "pinned again counts as new.", "claims": [{"check": "order_back", "only": "gone"},
                                               {"check": "order_back", "only": "again"}]},
    # 39b: sections about earlier upgrades, each one row.
    {"section": "Upgrade an existing database", "sentence": "(the whole section: 10 sentences, by the judge's count)",
     "kind": "passed over", "why": _EARLIER + " (the signals)"},
    {"section": "Upgrade to the invite link", "sentence": "(the whole section, to the end of PINS.md: 44 sentences, "
     "by the judge's count)", "kind": "passed over", "why": _EARLIER + " (the invite link)"},
]
