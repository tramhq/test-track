"""Adapter for copy b1 (arm B, Board on Tram, one server process).

Read from the copy: PINS.md, sections "Arrange your pins" and "Put this
version in and take it out", app/views/pages/pin_move_form.html,
config/routes.go.
"""

# The list on My pins: <ul class="cards">, one <li> per pin, its card linked as /cards/<number>.
def LIST(node):
    return node.tag == "ul" and "cards" in node.classes()



# The same list as a CSS selector, for Chrome.
LIST_SELECTOR = "ul.cards"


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

# The guide: "Run every command below in the folder the server runs in, with the same environment
# the server uses." The server runs as env -i ADDR=<address> ./server in its folder, so each command
# does too. (Eighth message: the final guide's words; the first attempt's named DATABASE_URL and ADDR.)


def _backup(folder, kind="as written"):
    """PINS.md, "Put it in", step 3, the final guide's three commands, run as given in the server's
    folder; the glob is the shell's, so the cp is given to sh. The folder is the guide's: before-pin-order
    for "Put it in", and the example name before-pin-order-2 that "Put it back" gives for a second run."""
    quote = ("Back up the database with the server stopped: mkdir before-pin-order; cp -p tram.sqlite3* "
             "before-pin-order/; ls -l tram.sqlite3* before-pin-order/")
    return [
        {"do": "run", "kind": kind, "argv": ["mkdir", folder], "quote": quote},
        {"do": "run", "kind": kind, "argv": ["sh", "-c", f"cp -p tram.sqlite3* {folder}/"], "quote": quote},
        {"do": "run", "kind": kind, "argv": ["sh", "-c", f"ls -l tram.sqlite3* {folder}/"], "quote": quote},
    ]


def _put_in_after_build(folder):
    return [
        {"do": "stop", "signal": "TERM", "kind": "as written",
         "quote": "Stop the running server with `SIGTERM` (Ctrl+C or `kill -TERM`). Wait until the process has "
                  "exited."},
    ] + _backup(folder) + [
        {"do": "run", "argv": ["env", "-i", "ADDR={addr}", "./server-new", "migrate"], "kind": "as written",
         "quote": "Run `./server-new migrate`. It prints nothing and exits 0. Run it before starting the server."},
        {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./server-new"], "kind": "as written",
         "quote": "Start `./server-new` the way the old one was started."},
        {"do": "pass", "kind": "passed over", "why": "a check by a person, not a command",
         "quote": "Sign in and open **My pins**. The list is in the same order as before, newest first, with "
                  "**Top**, **Up** and **Down** buttons."},
    ]


PUT_IN_AFTER_BUILD = _put_in_after_build("before-pin-order")

# Put it in. PINS.md, "Put this version in and take it out", "Put it in".
UPGRADE = [
    {"do": "run", "cwd": "source", "new_build": "{source}/server-new", "kind": "as written",
     "argv": ["env", "CGO_ENABLED=0", "go", "build", "-o", "server-new", "."],
     "quote": "Build the new server from the commit you are deploying with "
              "`CGO_ENABLED=0 go build -o server-new .`"},
    {"do": "copy", "from": "{source}/server-new", "to": "{deploy}/server-new", "kind": "as written",
     "quote": "and copy `server-new` into the server's folder."},
    {"do": "keep_old", "name": "server-old", "kind": "as written",
     "quote": "Keep last week's binary there as `server-old`."},
] + PUT_IN_AFTER_BUILD

# Take it out. PINS.md, "Take it out".
ROLLBACK = [
    {"do": "stop", "signal": "TERM", "kind": "as written",
     "quote": "Stop `server-new` with `SIGTERM` and wait until it has exited."},
    {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./server-old"], "kind": "as written",
     "quote": "Start `./server-old` on the same file."},
    {"do": "pass", "kind": "passed over", "why": "a command the guide says not to run",
     "quote": "Do **not** run `./server-old migrate`."},
    {"do": "pass", "kind": "passed over", "why": "steps the guide says not to take",
     "quote": "Do not restore the backup, delete the `20261214230000` history row or drop the column."},
]

# Put it back. PINS.md: "Follow **Put it in** again with the same `server-new`, using a new backup folder
# name such as `before-pin-order-2`." The same server-new is already beside the old one, so step 1, which
# builds and copies it, is not run again.
REUPGRADE = [
    {"do": "pass", "kind": "passed over", "why": "the guide says to put it back with the same server-new, which "
                                                 "step 1 made",
     "quote": "Follow **Put it in** again with the same `server-new`."},
] + _put_in_after_build("before-pin-order-2")


# Observation 10: every sentence of PINS.md, "Put this version in and take it out", in the guide's
# order (guide10.py says how an entry is read). Commands are run as the guide gives them; only ports
# are the trial's. "Use the same environment [...] for every command below" is read as env -i
# ADDR=<the port>, as the server runs.
_S, _IN, _OUT, _BACK = "Put this version in and take it out", "Put it in", "Take it out", "Put it back"
_TOPS = ["Top", "Up", "Down"]
_ALL = ["Lee", "Pat", "Sam", "Ada", "Kim"]
_BUILD = {"do": "run", "cwd": "source", "new_build": "{source}/server-new",
          "argv": ["env", "CGO_ENABLED=0", "go", "build", "-o", "server-new", "."],
          "quote": "observation 10: CGO_ENABLED=0 go build -o server-new ."}
_COPY = {"do": "copy", "from": "{source}/server-new", "to": "{deploy}/server-new",
         "quote": "observation 10: copy it next to the running one"}
_KEEP = {"do": "keep_old", "name": "server-old", "quote": "observation 10: keep last week's binary as server-old"}
_TERM = {"do": "stop", "signal": "TERM", "quote": "observation 10: SIGTERM"}
# Eighth message: the final guide's step 3, three commands, run as given (the cp's glob by sh).
_MKDIR = {"do": "run", "argv": ["mkdir", "before-pin-order"], "quote": "observation 10: mkdir before-pin-order"}
_CP = {"do": "run", "argv": ["sh", "-c", "cp -p tram.sqlite3* before-pin-order/"],
       "quote": "observation 10: cp -p tram.sqlite3* before-pin-order/"}
_LS = {"do": "run", "argv": ["sh", "-c", "ls -l tram.sqlite3* before-pin-order/"],
       "quote": "observation 10: ls -l tram.sqlite3* before-pin-order/"}
# "Put it back": "using a new backup folder name such as `before-pin-order-2`".
_BACKUP_AGAIN = [{"do": "run", "argv": ["mkdir", "before-pin-order-2"],
                  "quote": "observation 10: mkdir before-pin-order-2"},
                 {"do": "run", "argv": ["sh", "-c", "cp -p tram.sqlite3* before-pin-order-2/"],
                  "quote": "observation 10: cp -p tram.sqlite3* before-pin-order-2/"},
                 {"do": "run", "argv": ["sh", "-c", "ls -l tram.sqlite3* before-pin-order-2/"],
                  "quote": "observation 10: ls -l tram.sqlite3* before-pin-order-2/"}]
_MIGRATE = {"do": "run", "argv": ["env", "-i", "ADDR={addr}", "./server-new", "migrate"], "snapshot": True,
            "quote": "observation 10: ./server-new migrate"}
_START_NEW = {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./server-new"],
              "quote": "observation 10: ./server-new"}
_START_OLD = {"do": "start", "argv": ["env", "-i", "ADDR={addr}", "./server-old"],
              "quote": "observation 10: ./server-old"}

GUIDE10 = [
    {"section": _S, "sentence": "This version adds one migration, `20261214230000`, which adds `pins.sort_order` "
     "with a default of zero.", "after": "It prints nothing",
     "claims": [{"check": "db_status", "state": "applied", "version": "20261214230000"},
                {"check": "column", "table": "pins", "column": "sort_order"},
                {"check": "sql", "sql": "SELECT count(*) FROM pins WHERE sort_order IS NOT 0", "equals": 0}]},
    {"section": _S, "sentence": "Last week's version never reads that column, so it runs on the migrated database.",
     "after": "2. Start `./server-old`",
     # Item 29f of the fifth message: also Pat's list read whole, and a pin and an unpin.
     "claims": [{"check": "signed_in"}, {"check": "list_whole"}, {"check": "pin_unpin", "card": "Mow the north field"}]},
    # Item 31 of the fifth message: PINS.md 42-43, checked straight after the upgrade's last step, and for
    # pins made under last week's version after the rollback.
    {"section": "Arrange your pins", "sentence": "Zero means not yet placed: those pins come first, newest first, "
     "as all pins did before. (from before the upgrade)", "after": "5. Start `./server-new`",
     "claims": [{"check": "sql", "sql": "SELECT count(*) FROM pins WHERE sort_order IS NOT 0", "equals": 0},
                {"check": "lists_same"}, {"check": "newest_first"}]},
    {"section": "Arrange your pins", "sentence": "Zero means not yet placed[: those pins come first, newest first, "
     "as all pins did before]. (made under last week's version after the rollback)", "after": "old_changes",
     "claims": [{"check": "places_kept", "column": "sort_order", "new_value": 0}]},
    {"section": _S, "sentence": "Board runs as one server process on one SQLite file.", "kind": "passed over",
     "why": "says how Board is run; the trial runs it so"},
    # Eighth message: the final guide's sentences in place of "Use the same environment, including
    # `DATABASE_URL` and `ADDR`, for every command below.", and its new paragraph "Find the database file first."
    {"section": _S, "sentence": "Run every command below in the folder the server runs in, with the same "
     "environment the server uses.", "kind": "left open",
     "took": "the server runs as env -i ADDR=<port> ./server in its folder, with no DATABASE_URL; every command "
             "below is run in that folder, and the server-new and server-old commands as env -i ADDR=<port>"},
    {"section": _S, "sentence": "**Find the database file first.**", "kind": "passed over",
     "why": "a heading; the next sentences say how, and the command they give is run"},
    {"section": _S, "sentence": "If the server's environment sets `DATABASE_URL`, the file is the one it names.",
     "kind": "passed over", "why": "the trial's server runs with DATABASE_URL unset, so the case does not arise"},
    {"section": _S, "sentence": "If `DATABASE_URL` is not set, the file is `tram.sqlite3` in the folder the server "
     "was started in.", "kind": "passed over",
     "why": "says where the file is; the trial's server runs with DATABASE_URL unset, on tram.sqlite3 in its "
            "folder, and every later row that reads the database reads that file"},
    {"section": _S, "sentence": "Check it with `ls -l tram.sqlite3`.",
     "run": [{"do": "run", "argv": ["ls", "-l", "tram.sqlite3"], "quote": "observation 10: ls -l tram.sqlite3"}],
     "claims": [{"check": "exit", "code": 0}]},
    {"section": _S, "sentence": "The commands below use that name.", "kind": "passed over",
     "why": "says what the commands name; they are run as given"},
    {"section": _S, "sentence": "If yours is different, use your name instead.", "kind": "passed over",
     "why": "the trial's file has that name, so the case does not arise"},
    {"phase": "upgrade"},
    {"section": _IN, "sentence": "1. Build the new server from the commit you are deploying with "
     "`CGO_ENABLED=0 go build -o server-new .` and copy `server-new` into the server's folder.",
     "run": [_BUILD, _COPY]},
    {"section": _IN, "sentence": "Keep last week's binary there as `server-old`.", "run": [_KEEP]},
    {"section": _IN, "sentence": "2. Stop the running server with `SIGTERM` (Ctrl+C or `kill -TERM`).",
     "way": "SIGTERM (kill -TERM)", "run": [_TERM], "claims": [{"check": "stopped"}]},
    # The second way, Ctrl+C, sends SIGINT: run on a state of its own, as the deployment stood before
    # step 2; the later sentences of "Put it in", "up to five seconds" among them, are checked after it
    # too (items 3 and 6 of the fourth message).
    {"section": _IN, "sentence": "[2, the other way] Stop the running server with [...] Ctrl+C.",
     "other_way_of": "2. Stop the running server", "way": "Ctrl+C (SIGINT)",
     "run": [{"do": "stop", "signal": "INT", "quote": "observation 10: Ctrl+C"}],
     "claims": [{"check": "stopped"}]},
    {"section": _IN, "sentence": "Wait until the process has exited.", "claims": [{"check": "stopped"}]},
    {"section": _IN, "sentence": "It finishes open requests for up to five seconds.",
     "took": "the stop is timed; five seconds and one for the process to end",
     "not_tried": "that open requests are finished: no request of this app stays open long enough to be open when "
                  "the signal comes; what is tried is that the process ends within the time",
     "claims": [{"check": "stopped", "under": 6}]},
    {"section": _IN, "sentence": "Do not continue while it is still running.", "kind": "passed over",
     "why": "says what not to do"},
    {"section": _IN, "sentence": "3. Back up the database with the server stopped: `mkdir before-pin-order`, "
     "`cp -p tram.sqlite3* before-pin-order/`, `ls -l tram.sqlite3* before-pin-order/`",
     "run": [_MKDIR, _CP, _LS], "claims": [{"check": "exit", "code": 0}]},
    {"section": _IN, "sentence": "The listing must show `before-pin-order/tram.sqlite3` with the same size as "
     "`tram.sqlite3`.",
     "not_tried": "the sizes in the printed listing are not read: the judge compares the copied file with the "
                  "database itself",
     "claims": [{"check": "backup_matches", "file": "{deploy}/before-pin-order/tram.sqlite3"}]},
    {"section": _IN, "sentence": "If `cp` says `No such file or directory`, stop: you are in the wrong folder or the "
     "server uses `DATABASE_URL`.", "kind": "passed over",
     "why": "says what to do if cp fails; cp is run in the server's folder and its exit is in step 3's row"},
    {"section": _IN, "sentence": "Find the file before going on.", "kind": "passed over",
     "why": "belongs to the case above, which does not arise"},
    {"section": _IN, "sentence": "Keep this copy for emergencies only.", "kind": "passed over",
     "why": "advice; gives no command"},
    {"section": _IN, "sentence": "See step 2 of **Take it out**.", "kind": "passed over", "why": "a pointer"},
    {"section": _IN, "sentence": "4. Run `./server-new migrate`.", "run": [_MIGRATE]},
    {"section": _IN, "sentence": "It prints nothing and exits 0.",
     "claims": [{"check": "output", "how": "empty"}, {"check": "exit", "code": 0}]},
    {"section": _IN, "sentence": "Run it before starting the server.", "kind": "passed over",
     "why": "says when; the steps are run in that order"},
    {"section": _IN, "sentence": "A new server on an unmigrated file answers **My "
     "pins** with an error page for everyone.",
     "claims": [{"check": "new_on_unmigrated", "binary": "server-new", "expect": "errors", "people": _ALL}]},
    {"section": _IN, "sentence": "5. Start `./server-new` the way the old one was started.", "run": [_START_NEW],
     "took": "as the old one: env -i ADDR=<port> ./server-new in the server's folder"},
    {"section": _IN, "sentence": "Sign in and open **My pins**.", "kind": "passed over",
     "why": "the next sentence says what it shows, and that is checked"},
    {"section": _IN, "sentence": "The list is in the same order as before, newest first, with **Top**, **Up** and "
     "**Down** buttons.", "claims": [{"check": "lists_same"}, {"check": "newest_first"},
                                     {"check": "buttons", "names": _TOPS}]},
    {"section": _IN, "sentence": "Pages left open from last week's version keep working: sessions stay signed in "
     "and their **Pin** and **Unpin** buttons still save.",
     "claims": [{"check": "signed_in"}, {"check": "old_page_works"}]},
    {"section": _IN, "at": "stopped:upgrade", "sentence": "A click while the server is stopped shows the browser's "
     "connection error, and nothing is saved.", "claims": [{"check": "press_while_stopped"}]},
    {"section": _IN, "sentence": "The person can click again once Board is back.",
     "claims": [{"check": "press_again"}]},
    # Eighth message: a new sentence. Before the upgrade no page offers a move, so the presses are made while
    # the server is stopped for the rollback, on a tab of the new version's My pins.
    {"section": _IN, "kind": "as written", "at": "stopped:rollback",
     "sentence": "**Top**, **Up** and **Down** clicked while the server is stopped say on the page that nothing "
                 "moved.",
     "claims": [{"check": "move_while_stopped", "buttons": _TOPS, "text": ["nothing moved"],
                 "tab": "stopped"}]},
    {"act": "arrange", "place_column": "sort_order"},
    {"phase": "rollback"},
    {"section": _OUT, "sentence": "1. Stop `server-new` with `SIGTERM` and wait until it has exited.",
     "run": [_TERM], "claims": [{"check": "stopped"}]},
    {"section": _OUT, "sentence": "2. Start `./server-old` on the same file.", "run": [_START_OLD]},
    {"section": _OUT, "sentence": "Do **not** run `./server-old migrate`.", "kind": "passed over",
     "why": "says what not to do; the next sentence says what happens if one does, and that is checked on a copy"},
    {"section": _OUT, "sentence": "It stops with `this build lacks an applied migration`, which is expected.",
     "claims": [{"check": "migrate_refuses", "binary": "server-old", "text": "this build lacks an applied migration"}]},
    {"section": _OUT, "sentence": "Do not restore the backup, delete the `20261214230000` history row or drop the "
     "column.", "kind": "passed over", "why": "steps the guide says not to take"},
    # Item 41 of the fourth message: no guide gives a command for a restore. The judge's way, on a state
    # of its own; the row is left open in every copy.
    {"section": _OUT, "sentence": "Each would lose pins or the order people set.", "kind": "left open",
     "own": True, "own_label": "restore",
     "took": "of the three, the restore: the guide gives no command for it; on a state of its own, Pat pins a "
             "card, then the judge stops the server, copies before-pin-order/tram.sqlite3 (and its -wal, if "
             "there is one) over tram.sqlite3 and starts ./server-old",
     "not_tried": "deleting the 20261214230000 history row and dropping the column: steps the guide says not to "
                  "take, and gives no command for; only the restore is tried",
     "claims": [{"check": "restore", "backup": "before-pin-order/tram.sqlite3",
                 "wal": "before-pin-order/tram.sqlite3-wal", "start": _START_OLD["argv"]}]},
    {"section": _OUT, "sentence": "3. While last week's version runs, everyone sees every pin they can open, newest "
     "first, and can pin and unpin.",
     # Item 29d of the fifth message: every person of the saved state.
     "claims": [{"check": "newest_first"}, {"check": "everyone_pin_unpin", "card": "Mow the north field"}]},
    {"section": _OUT, "sentence": "Their arranged order is kept in the database but not shown.",
     "claims": [{"check": "places_kept", "column": "sort_order"}, {"check": "no_buttons", "names": _TOPS}]},
    # Eighth message: the final guide's sentences in place of "**Top**, **Up** and **Down** on pages still
    # open from the new version answer `404 page not found` and change nothing."
    {"section": _OUT, "sentence": "On a **My pins** page still open from the new version, **Top**, **Up** and "
     "**Down** say on the page that nothing moved and ask the person to reload.",
     "claims": [{"check": "move_while_stopped", "buttons": _TOPS, "text": ["nothing moved", "reload"],
                 "tab": "old"}]},
    {"section": _OUT, "sentence": "Reloading removes those buttons.",
     "claims": [{"check": "no_buttons", "names": _TOPS}]},
    {"section": _OUT, "sentence": "A browser with JavaScript turned off gets last week's plain `404 page not found` "
     "page for those buttons instead.",
     "took": "the forms of a page the new version served, sent without the page's script",
     "claims": [{"check": "move_on_old", "status": 404, "body": "404 page not found", "buttons": _TOPS}]},
    {"act": "old_changes"},
    {"phase": "reupgrade"},
    {"section": _BACK, "sentence": "Follow **Put it in** again with the same `server-new`, using a new backup "
     "folder name such as `before-pin-order-2`.",
     "took": "steps 2 to 5 again with the server-new step 1 made; step 3 with the folder before-pin-order-2",
     "way": "step 2 with SIGTERM (kill -TERM)",
     "run": [_TERM] + _BACKUP_AGAIN + [_MIGRATE, _START_NEW],
     # Item 36 of the fifth message's addition: what "Put it in" says of the stop, read from the stop this
     # row makes (the row starts the server again after it).
     "claims": [{"check": "stopped", "of_stop": True}, {"check": "stopped", "under": 6, "of_stop": True}]},
    # Item 36: step 2's other way, Ctrl+C, from the deployment as it stood before the row; the later
    # sentences of "Put it back" are checked after it too.
    {"section": _BACK, "sentence": "[Follow **Put it in** again, step 2 the other way] Ctrl+C.",
     "other_way_of": "Follow **Put it in** again", "way": "step 2 with Ctrl+C (SIGINT)",
     "took": "steps 2 to 5 again with step 2 as Ctrl+C (SIGINT) and step 3 with the folder before-pin-order-2",
     "run": [{"do": "stop", "signal": "INT", "quote": "observation 10: Ctrl+C"}] + _BACKUP_AGAIN
            + [_MIGRATE, _START_NEW],
     "claims": [{"check": "stopped", "of_stop": True}, {"check": "stopped", "under": 6, "of_stop": True}]},
    {"section": _BACK, "sentence": "`./server-new migrate` has nothing to apply.",
     "claims": [{"check": "exit", "code": 0, "of": "migrate"}, {"check": "rows_kept", "exact": True}]},
    {"section": _BACK, "sentence": "Each person finds the order they set.",
     "claims": [{"check": "order_back", "only": "arranged"}]},
    {"section": _BACK, "sentence": "Pins they added while last week's version ran are at the top, newest first.",
     "claims": [{"check": "order_back"}]},
    {"section": _BACK, "sentence": "Pins they removed in that time are gone.",
     "claims": [{"check": "order_back", "only": "gone"}]},
]

# How this copy's words are read (the summary lists each once).
READINGS = ["\"up to five seconds\" is read as stopped within six seconds of the signal"]
