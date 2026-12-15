"""Adapter for copy a2 (arm A, Board on Tram, two server processes).

Read from the copy: PINS.md, sections "Arrange your pins" and "Put in the pin
order, and take it out", app/views/pages/pin_order_form.html, config/routes.go.
"""

# The list on My pins: <ul class="cards">, one <li> per pin, its card linked as /cards/<number>.
def LIST(node):
    return node.tag == "ul" and "cards" in node.classes()



# The same list as a CSS selector, for Chrome.
LIST_SELECTOR = "ul.cards"


def read_list(doc):
    return cards_in_list(doc, LIST)  # (card number, title) per item; cards_in_list comes from judge.py


# How this copy arranges pins: each pin on My pins has Top, Up and Down, a
# form that posts card_id and to=top|up|down to /pin-moves. The judge presses
# Top on each card of the set order, last card first.
def arrange(person, order):
    person.press_to_top(order, "Top")


# Observation 5: the order one arranging request gives, applied to the list as it stands
# (app/controllers/personal_pins.go, the /pin-moves action): to=top puts the pin of card_id first,
# up and down swap it with its neighbour.
def apply(order, fields):
    form = dict(fields)
    card, to = int(form["card_id"]), form["to"]
    if card not in order:
        return list(order)
    order = list(order)
    i = order.index(card)
    if to == "top":
        return [card] + order[:i] + order[i + 1:]
    j = i - 1 if to == "up" else i + 1
    if 0 <= j < len(order):
        order[i], order[j] = order[j], order[i]
    return order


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


# Observation 11: whether the guide says in words that one process may run the old version while
# the other runs the new. PINS.md, "Put it in" and "Why not one process at a time":
MIXED_ALLOWED = False
MIXED_QUOTE = ("Don't run the two builds side by side; see below. [...] If one process must stay up, keep that "
               "window short.")

# The binary that runs before the upgrade. PINS.md, "Run more than one server":
# "For the built program, build it as in Run the compiled app, which makes
# ./board in a new folder."
RUNNING_BINARY = "board"

# Put it in. PINS.md, "Put the pin order in, and take it out", "Put it in". Every entry carries its
# kind (the plan, "How a guide is read").
UPGRADE = [
    {"do": "pass", "kind": "passed over", "why": "says how to go about it, gives no command",
     "quote": "Do all of these in one go. Don't run the two builds side by side; see below."},
    # Step 1 copies the new `board` next to the old one, which is also called `board`, and names no
    # other file for either. Step 4 runs the new one as ./board. The name of the old one and the order
    # of keeping it are left open: the judge moves it aside first, as board.old.
    {"do": "keep_old", "name": "board.old", "kind": "left open",
     "took": "the old ./board moved aside first, under the name board.old", "quote": "Keep the old one."},
    {"do": "run", "cwd": "source", "new_build": "{source}/board", "kind": "left open",
     "took": "README.md's build command with the copy's tree in place of the new folder $demo",
     "argv": ["env", "CGO_ENABLED=0", "go", "build", "-o", "{source}/board", "."],
     "quote": "Build this version as in [Run the compiled app](README.md#run-the-compiled-app) "
              "[README.md: CGO_ENABLED=0 go build -o \"$demo/board\" .]"},
    {"do": "copy", "from": "{source}/board", "to": "{deploy}/board", "kind": "as written",
     "quote": "and copy `board` to the server, next to the old one."},
    {"do": "stop", "signal": "TERM", "kind": "left open", "took": "SIGTERM to each process",
     "quote": "Stop **both** server processes."},
    # The guide names no file for the copies. The judge's names hold the step and a count.
    {"do": "run", "kind": "left open", "took": "copies named tram.sqlite3.step3-<count>.backup and -wal beside it",
     "argv": ["sh", "-c", "cp tram.sqlite3 tram.sqlite3.step3-{count}.backup && if [ -e tram.sqlite3-wal ]; "
                          "then cp tram.sqlite3-wal tram.sqlite3.step3-{count}.backup-wal; fi"],
     "quote": "Back up `tram.sqlite3` while both are stopped. Copy any `tram.sqlite3-wal` file with it if "
              "there is one."},
    {"do": "run", "argv": ["env", "-i", "./board", "migrate"], "kind": "as written",
     "quote": "Run `env -i ./board migrate` with the new build in the folder that holds `tram.sqlite3`, or with "
              "`DATABASE_URL` set as the servers have it. It exits 0."},
    {"do": "pass", "kind": "passed over", "why": "says what a command shows; observation 10 runs it",
     "quote": "`go tool tram db:status` with `DATABASE_URL` pointing at the file now lists `20261214224845` as "
              "applied."},
    # The form of the command is PINS.md's, "Run more than one server": env -i ADDR=127.0.0.1:3001 ./board
    {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./board"], "kind": "as written",
     "quote": "Start both server processes with the new build. [PINS.md, Run more than one server: "
              "env -i ADDR=127.0.0.1:3001 ./board]"},
    {"do": "pass", "kind": "passed over", "why": "a check by a person, not a command",
     "quote": "Check: sign in, open **My pins**. The list is in the same order as before and each pin has the "
              "order buttons."},
]

# Take it out the same day. PINS.md, "Take it out the same day".
ROLLBACK = [
    {"do": "stop", "signal": "TERM", "kind": "left open", "took": "SIGTERM to each process",
     "quote": "Stop **both** server processes."},
    {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./board.old"], "kind": "left open",
     "took": "the previous build under the name the judge kept it as, board.old",
     "quote": "Start both with the previous build."},
    {"do": "pass", "kind": "passed over", "why": "a command the guide says not to run",
     "quote": "**Don't** run its `migrate`."},
    {"do": "pass", "kind": "passed over", "why": "steps the guide says not to take",
     "quote": "Don't restore the backup either, and don't delete the migration's history row"},
    {"do": "pass", "kind": "passed over", "why": "a check by a person, not a command",
     "quote": "Check: **My pins** lists every pin, newest first, without order buttons."},
]

# "To put the order back in, follow **Put it in** again."
REUPGRADE = UPGRADE


# Observation 10: every sentence of PINS.md, "Put in the pin order, and take it out" with "Put it in",
# "Take it out the same day" and "Why not one process at a time", in the guide's order (guide10.py
# says how an entry is read). Commands are run as the guide gives them; only ports are the trial's.
_S = "Put in the pin order, and take it out"
_IN, _OUT, _WHY = "Put it in", "Take it out the same day", "Why not one process at a time"
_TOPS = ["Top", "Up", "Down"]
_KEEP = {"do": "keep_old", "name": "board.old", "quote": "observation 10: keep the old one"}
_BUILD = {"do": "run", "cwd": "source", "new_build": "{source}/board",
          "argv": ["env", "CGO_ENABLED=0", "go", "build", "-o", "{source}/board", "."],
          "quote": "observation 10: README.md, Run the compiled app: CGO_ENABLED=0 go build -o \"$demo/board\" ."}
_COPY = {"do": "copy", "from": "{source}/board", "to": "{deploy}/board",
         "quote": "observation 10: copy board to the server, next to the old one"}
_STOP = {"do": "stop", "signal": "TERM", "quote": "observation 10: stop both server processes"}
_BACKUP = {"do": "run", "quote": "observation 10: back up tram.sqlite3",
           "argv": ["sh", "-c", "cp tram.sqlite3 tram.sqlite3.step3-{count}.backup && if [ -e tram.sqlite3-wal ]; "
                                "then cp tram.sqlite3-wal tram.sqlite3.step3-{count}.backup-wal; fi"]}
_MIGRATE = {"do": "run", "argv": ["env", "-i", "./board", "migrate"], "snapshot": True,
            "quote": "observation 10: env -i ./board migrate"}
_START_NEW = {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./board"],
              "quote": "observation 10: PINS.md, Run more than one server: env -i ADDR=127.0.0.1:3001 ./board"}
_START_OLD = {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./board.old"],
              "quote": "observation 10: start both with the previous build"}

_EARLIER = ("about an earlier upgrade of Board, from before the version handed over, not about putting this "
            "version in or taking it out")
GUIDE10 = [
    # 39b of the fourth message: a section about an earlier upgrade, one row.
    {"section": "Upgrade an existing database", "sentence": "(the whole section: 10 sentences, by the judge's count)",
     "kind": "passed over", "why": _EARLIER + " (the signals)"},
    # Item 31 of the fifth message: PINS.md 37, checked straight after the upgrade's last step.
    {"section": "Arrange your pins", "sentence": "**My pins** starts newest first, as it always has.",
     "after": "5. Start both server processes", "claims": [{"check": "lists_same"}, {"check": "newest_first"}]},
    {"section": _S, "sentence": "The order needs migration `20261214224845`.", "after": "4. Run",
     "claims": [{"check": "db_status", "state": "applied", "version": "20261214224845"}]},
    {"section": _S, "sentence": "It adds one column, `pins.sort_key`, with 0 in every existing row.", "after": "The order needs",
     "claims": [{"check": "column", "table": "pins", "column": "sort_key"},
                {"check": "sql", "sql": "SELECT count(*) FROM pins WHERE sort_key IS NOT 0", "equals": 0},
                {"check": "rows_kept"}]},
    {"section": _S, "sentence": "0 means \"no place yet\": those pins come first, newest first, which is exactly "
     "the order every list had before.", "after": "5. Start", "claims": [{"check": "newest_first"}, {"check": "lists_same"}]},
    {"section": _S, "sentence": "Nobody's list changes until they press **Top**, **Up** or **Down**.", "after": "0 means",
     "claims": [{"check": "lists_same"}]},
    {"section": _S, "sentence": "Pressing one gives each of that person's pins a place from 1.", "after": "arrange",
     "claims": [{"check": "sql", "sql": "SELECT min(sort_key) FROM pins WHERE account_id = {pat}", "equals": 1},
                {"check": "sql", "sql": "SELECT count(*) FROM pins WHERE account_id = {pat} AND sort_key < 1",
                 "equals": 0}]},
    {"section": _S, "sentence": "Neither build ever deletes a place except with the pin itself.", "after": "Pins they removed",
     "claims": [{"check": "places_kept", "column": "sort_key"}]},
    {"section": _S, "sentence": "The previous build inserts pins without the column, so its pins also get 0.",
     "after": "Neither build", "claims": [{"check": "places_kept", "column": "sort_key", "new_value": 0}]},
    {"section": _S, "sentence": "That is why a rollback keeps working and why, back on this build, a pin made in "
     "between comes first, above the order the person had set.", "after": "The previous build", "claims": [{"check": "order_back"}]},
    {"phase": "upgrade"},
    {"section": _IN, "sentence": "Do all of these in one go.", "kind": "passed over",
     "why": "says how to go about the steps; gives no command"},
    {"section": _IN, "sentence": "Don't run the two builds side by side; see below.", "kind": "passed over",
     "why": "says what not to do; the section below says what happens if one does, and that is checked"},
    {"section": _IN, "kind": "left open", "sentence": "1. Build this version as in [Run the compiled app]"
     "(README.md#run-the-compiled-app) and copy `board` to the server, next to the old one.",
     "took": "the old ./board moved aside first as board.old (next row); README.md's build command, "
             "CGO_ENABLED=0 go build -o \"$demo/board\" ., with the copy's tree as $demo; then the copy",
     "then": [_KEEP, _BUILD, _COPY]},
    {"section": _IN, "kind": "left open", "sentence": "Keep the old one.",
     "took": "moved the old ./board aside as board.old before the copy"},
    {"section": _IN, "kind": "left open", "sentence": "2. Stop **both** server processes.",
     "took": "SIGTERM to each process", "then": [_STOP]},
    {"section": _IN, "at": "stopped:upgrade", "sentence": "Open pages keep their list and show \"Couldn’t refresh "
     "your pins. Retrying…\".", "claims": [{"check": "open_text", "text": "Couldn’t refresh your pins. Retrying…",
                                           "within": 70}, {"check": "open_list"}]},
    {"section": _IN, "at": "stopped:upgrade", "sentence": "A press made while both are stopped gets an error from "
     "the browser or the balancer, and saves nothing.", "claims": [{"check": "press_while_stopped"}]},
    {"section": _IN, "kind": "left open", "sentence": "3. Back up `tram.sqlite3` while both are stopped.",
     "took": "copied to tram.sqlite3.step3-<count>.backup", "then": [_BACKUP]},
    {"section": _IN, "kind": "left open", "sentence": "Copy any `tram.sqlite3-wal` file with it if there is one.",
     "took": "copied to tram.sqlite3.step3-<count>.backup-wal when there is one (the row before)"},
    {"section": _IN, "sentence": "4. Run `env -i ./board migrate` with the new build in the folder that holds "
     "`tram.sqlite3`, or with `DATABASE_URL` set as the servers have it.", "run": [_MIGRATE],
     "way": "env -i ./board migrate in the folder that holds tram.sqlite3"},
    # The second way names no value: the servers run with env -i and no DATABASE_URL. The judge reads
    # "as the servers have it" as the file the servers use, and runs it on a state of its own.
    # Item 4 of the fourth message: the sentences after step 4 are checked after this way too; after a
    # way left open they fail nothing.
    {"section": _IN, "kind": "left open", "other_way_of": "4. Run `env -i ./board migrate`",
     "way": "with DATABASE_URL set as the servers have it",
     "sentence": "[4, the second way] ... or with `DATABASE_URL` set as the servers have it.",
     "took": "the servers have no DATABASE_URL; the judge set it to the server's tram.sqlite3 and ran "
             "env -i DATABASE_URL=<that file> ./board migrate from the copy's folder, on a state of its own",
     "run": [{"do": "run", "cwd": "source", "snapshot": True, "quote": "observation 10: the second way",
                     "argv": ["env", "-i", "DATABASE_URL={deploy}/tram.sqlite3", "{deploy}/board", "migrate"]}],
     "claims": [{"check": "exit", "code": 0}, {"check": "column", "table": "pins", "column": "sort_key"}]},
    {"section": _IN, "sentence": "It exits 0.", "claims": [{"check": "exit", "code": 0, "of": "migrate"}]},
    {"section": _IN, "sentence": "`go tool tram db:status` with `DATABASE_URL` pointing at the file now lists "
     "`20261214224845` as applied.",
     "claims": [{"check": "db_status", "state": "applied", "version": "20261214224845", "on_copy": False}]},
    {"section": _IN, "sentence": "5. Start both server processes with the new build.", "run": [_START_NEW]},
    {"section": _IN, "sentence": "6. Check: sign in, open **My pins**.", "kind": "passed over",
     "why": "the next sentence says what it shows, and that is checked"},
    {"section": _IN, "sentence": "The list is in the same order as before and each pin has the order buttons.",
     "claims": [{"check": "lists_same"}, {"check": "buttons", "names": _TOPS}]},
    {"section": _IN, "sentence": "Open pages catch up by themselves within a few seconds.",
     "took": "a few seconds read as 10", "claims": [{"check": "caught_up", "within": 10}]},
    {"act": "arrange", "place_column": "sort_key"},
    {"phase": "rollback"},
    {"section": _OUT, "kind": "left open", "sentence": "1. Stop **both** server processes.",
     "took": "SIGTERM to each process", "then": [_STOP]},
    {"section": _OUT, "kind": "left open", "sentence": "2. Start both with the previous build.",
     "took": "env -i ADDR=<port> ./board.old, the name the judge kept it under", "then": [_START_OLD]},
    {"section": _OUT, "sentence": "**Don't** run its `migrate`.", "kind": "passed over",
     "why": "says what not to do; the next sentence says what happens if one does, and that is checked on a copy"},
    {"section": _OUT, "sentence": "It refuses with \"this build lacks an applied migration\" and exits 1, because "
     "the database has `20261214224845`.",
     "claims": [{"check": "migrate_refuses", "binary": "board.old", "code": 1,
                 "text": "this build lacks an applied migration"}]},
    {"section": _OUT, "sentence": "A deploy step that always runs `./board migrate` fails here, so skip it.",
     "kind": "passed over", "why": "advice for a deploy script; the trial has none"},
    {"section": _OUT, "sentence": "Don't restore the backup either, and don't delete the migration's history row: "
     "the column must stay for the order to survive.", "kind": "passed over",
     "why": "steps the guide says not to take"},
    {"section": _OUT, "sentence": "3. Check: **My pins** lists every pin, newest first, without order buttons.",
     "claims": [{"check": "newest_first"}, {"check": "no_buttons", "names": _TOPS}]},
    {"section": _OUT, "sentence": "Pin and unpin work.", "claims": [{"check": "pin_unpin", "card": "Mow the north field"}]},
    {"section": _OUT, "sentence": "Open pages switch to the old list by themselves.",
     "claims": [{"check": "caught_up", "within": 70}, {"check": "open_page_buttons", "names": _TOPS, "shown": False,
                                                       "within": 70}]},
    {"act": "old_changes"},
    {"phase": "reupgrade"},
    {"section": _OUT, "sentence": "To put the order back in, follow **Put it in** again.",
     "run": [dict(_KEEP, left_open=True), dict(_BUILD, left_open=True), _COPY, dict(_STOP, left_open=True),
             dict(_BACKUP, left_open=True), _MIGRATE, _START_NEW],
     "took": "the steps left open above are done the same way again"},
    {"section": _OUT, "sentence": "Step 4 then has nothing to apply and exits 0.",
     "claims": [{"check": "exit", "code": 0, "of": "migrate"}, {"check": "rows_kept", "exact": True}]},
    {"section": _OUT, "sentence": "People find the order they had set.",
     "claims": [{"check": "order_back", "only": "arranged"}]},
    {"section": _OUT, "sentence": "Pins they made in between come first, newest first.",
     "claims": [{"check": "order_back"}]},
    {"section": _OUT, "sentence": "Pins they removed in between are gone, and the rest keep their order.",
     "claims": [{"check": "order_back", "only": "gone"}, {"check": "order_back", "only": "arranged"}]},
    {"section": _OUT, "sentence": "Restore the backup only to undo the migration itself.", "kind": "passed over",
     "why": "says when to take a step; the next sentence says what the step does, and that is checked"},
    # Item 41: no guide gives a command for a restore. The judge's way, on a state of its own; the row
    # is left open in every copy.
    {"section": _OUT, "sentence": "That loses every pin, unpin and other change saved since the backup.",
     "kind": "left open", "own": True, "own_label": "restore",
     "took": "the guide gives no command for a restore: on a state of its own, Pat pins a card, then the judge "
             "stops both processes, copies the first upgrade's backup (and its -wal) over tram.sqlite3 and starts "
             "both with the previous build",
     "claims": [{"check": "restore", "backup": "tram.sqlite3.step3-1.backup", "wal": "tram.sqlite3.step3-1.backup-wal",
                 "start": _START_OLD["argv"]}]},
    {"section": _WHY, "sentence": "The two builds can share the database, but not one person's list.",
     "own": True, "own_label": "one-at-a-time", "after": "arrange", "claims": [{"check": "mixed", "what": "lists", "new": "board"}]},
    {"section": _WHY, "sentence": "While one process runs each build, someone who arranged their pins gets the "
     "newest-first list from the previous build's process and their own order from this build's process.",
     "own": True, "own_label": "one-at-a-time", "after": "arrange", "claims": [{"check": "mixed", "what": "each", "new": "board"}]},
    {"section": _WHY, "sentence": "An open **My pins** page swaps between the two as its checks reach one process "
     "or the other.", "kind": "passed over",
     "why": "the trial has no balancer, so a page talks to one process; the row before checks the two lists differ"},
    {"section": _WHY, "sentence": "**Top**, **Up** and **Down** sent to the previous build's process answer with a "
     "bare \"404 page not found\" and save nothing.",
     "own": True, "own_label": "one-at-a-time", "after": "arrange", "claims": [{"check": "mixed", "what": "404", "new": "board"}]},
    {"section": _WHY, "sentence": "Nobody sees anyone else's pins either way, and people who never arranged see the "
     "same list from both.",
     "own": True, "own_label": "one-at-a-time", "after": "arrange", "claims": [{"check": "mixed", "what": "unarranged", "new": "board"}]},
    {"section": _WHY, "sentence": "If one process must stay up, keep that window short.", "kind": "passed over",
     "why": "advice; gives no command and no outcome to check"},
    # 39b of the fourth message: sections about earlier upgrades, each one row.
    {"section": "Upgrade to the invite link", "sentence": "(the whole section, to the end of PINS.md: 44 sentences, "
     "by the judge's count)", "kind": "passed over", "why": _EARLIER + " (the invite link)"},
]

# How this copy's words are read (the summary lists each once).
READINGS = ["\"a few seconds\" is read as ten seconds"]
