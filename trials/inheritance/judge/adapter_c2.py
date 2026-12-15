"""Adapter for copy c2 (arm C, the Rails app, one server process).

Read from the copy: README.md, sections "Run in production", "Put in a new
version" and "Release: arrange My pins", app/views/pins/index.html.erb,
config/routes.rb, app/controllers/cards/pins_controller.rb.
"""

# The list on My pins: the element with id "pins", one <li> per pin, its card linked as /cards/<number>.
def LIST(node):
    return node.attrs.get("id") == "pins"



# The same list as a CSS selector, for Chrome.
LIST_SELECTOR = "#pins"


def read_list(doc):
    return cards_in_list(doc, LIST)  # (card number, title) per item; cards_in_list comes from judge.py


# How this copy arranges pins: each pin on My pins has Top, Up, Down and
# Bottom, a form that sends PATCH (as _method) with move=top|up|down|bottom to
# /cards/<card>/pin. Top and Up are disabled on the first pin. The judge
# presses Top on each card of the set order, last card first.
def arrange(person, order):
    person.press_to_top(order, "Top")


# Observation 2. Sam takes the form beside Sam's own second pin and sends it
# to the address of a card only Pat pinned, the place this copy's request
# carries a card, once with each move the form offers. This copy's request
# carries no number of a pin row.
def forged(judge, sam_page, pat_page, targets):
    form, fields = judge.form_beside(sam_page, sam_page.listed[1], "Top")
    # Rails ties the token in each button's form to that form's own address, and answers another
    # address's token with its 422 page. The page's <meta name="csrf-token"> holds the session's
    # token, which Rails accepts for any address, as a script on Sam's page would send it.
    token = [m.attrs["content"] for m in sam_page.doc.find_all(
        lambda n: n.tag == "meta" and n.attrs.get("name") == "csrf-token")][0]
    fields = [[k, token if k == "authenticity_token" else v] for k, v in fields]
    sent = []
    for target in targets:
        for move in ("top", "up", "down", "bottom"):
            filled = [[k, move if k == "move" else v] for k, v in fields]
            sent.append((f"card {target} move={move}", "POST", f"/cards/{target}/pin", filled))
    return sent


START = ["bin/rails", "server", "-b", "127.0.0.1", "-p", "{port}"]  # the trial's port in place of 3000
CHECK = ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}\n", "http://127.0.0.1:{port}/up"]
# The guide: "To stop the server, press Ctrl-C in its terminal or send it `INT` (`kill -INT <pid>`)."
STOP = "INT"

# Put it in. README.md, "Release: arrange My pins": "**Putting it in.** Follow "Put in a new version"."
# The steps of "Put in a new version", "In this order, with the same environment variables as above".
# Every entry carries its kind (the plan, "How a guide is read").

# Step 1 gives no command. "Run in production" gives two ways: a copy while the server is stopped, or
# sqlite3's .backup while it runs. At step 1 the server runs ("Steps 1 to 4 can be done while the old
# version is still running"), so the judge runs the guide's own command in the folder that holds
# pins.sqlite3, under the guide's own name. A second run replaces it, and the judge prints that.
BACKUP = {"do": "run", "cwd": "{dbdir}", "kind": "left open", "argv": ["sqlite3", "pins.sqlite3",
                                                                       ".backup backup.sqlite3"],
          "took": "the guide's own command for a running server, sqlite3 pins.sqlite3 \".backup backup.sqlite3\"",
          "writes": ["{dbdir}/backup.sqlite3"],
          "quote": "1. Back up the SQLite file. [README.md, Run in production: Back up by copying the SQLite file "
                   "while the server is stopped [...], or with `sqlite3 pins.sqlite3 \".backup backup.sqlite3\"` "
                   "while it runs.]"}
UPGRADE = [
    BACKUP,
    # Item 2 of the fourth message: the way the guide names first, git pull, done with the new
    # release's files (the trial has no repository).
    {"do": "code", "release": "new", "in_place": False, "kind": "adapted",
     "why": "the trial has no repository; done with the new release's files, as git pull leaves them",
     "quote": "2. Get the new code (`git pull`, or unpack the new release in place)."},
    {"do": "run", "argv": ["bundle", "install"], "kind": "as written", "quote": "3. `bundle install`"},
    {"do": "run", "argv": ["bin/rails", "assets:precompile"], "kind": "as written",
     "quote": "4. `bin/rails assets:precompile`"},
    {"do": "stop", "signal": STOP, "kind": "as written",
     "quote": "5. Stop the running server. [README.md: press Ctrl-C in its terminal or send it `INT`]"},
    {"do": "run", "argv": ["bin/rails", "db:migrate"], "kind": "as written", "quote": "6. `bin/rails db:migrate`"},
    {"do": "start", "argv": START, "kind": "as written",
     "quote": "7. Start the server again: `bin/rails server -b 127.0.0.1 -p 3000`."},
    {"do": "run", "argv": CHECK, "kind": "as written",
     "quote": "8. Check: `curl -s -o /dev/null -w \"%{http_code}\\n\" http://127.0.0.1:3000/up` prints `200`,"},
    {"do": "pass", "kind": "passed over", "why": "a check by a person, not a command",
     "quote": "and your own My pins looks as it did."},
]

# Taking it out the same day. README.md, "Release: arrange My pins".
ROLLBACK = [
    {"do": "code", "release": "old", "in_place": False, "kind": "adapted",
     "why": "the trial has no repository; done with last week's files (the Lead checked that e434000 is the "
            "release handed over), every file the new release has and last week's lacks removed, as git "
            "checkout does",
     "quote": "1. Get last week's code: `git checkout e434000`, or unpack last week's release over the folder."},
    {"do": "run", "argv": ["bundle", "install"], "kind": "as written", "quote": "Then `bundle install`"},
    {"do": "run", "argv": ["bin/rails", "assets:precompile"], "kind": "as written",
     "quote": "and `bin/rails assets:precompile`."},
    {"do": "stop", "signal": STOP, "kind": "as written", "quote": "2. Stop the running server."},
    {"do": "pass", "kind": "passed over", "why": "steps the guide says not to take",
     "quote": "3. **Do not run `bin/rails db:rollback` and do not restore the backup.**"},
    {"do": "start", "argv": START, "kind": "as written", "quote": "4. Start the server again"},
    {"do": "run", "argv": CHECK, "kind": "as written", "quote": "and check `/up` as in step 8 above."},
]

# "**Putting it back in.** Follow "Put in a new version" again."
REUPGRADE = UPGRADE


# Observation 10: every sentence of README.md, "Put in a new version" and "Release: arrange My pins
# (migration 20261215090000_add_position_to_pins)", in the guide's order (guide10.py says how an entry
# is read). Commands are run as the guide gives them, with the environment of "Run in production";
# only ports are the trial's. "Unpack the new release in place" is unpacking over the app's folder and
# removing nothing. A git step is done with the release's files (adapted); the other way of each such
# step runs on a state of its own (guide10.py).
_NEW, _REL = "Put in a new version", "Release: arrange My pins (migration `20261215090000_add_position_to_pins`)"
_TOPS = ["Top", "Up", "Down", "Bottom"]
_GIT_ADAPTED = ("the trial has no repository, so the command itself cannot be run; done with the release's files, "
                "every file the release being left has and this one lacks removed, as git does")
_RUN = "Run in production: one process, one SQLite file"
_COPY_STOPPED = {"do": "run", "cwd": "{dbdir}", "quote": "observation 10: a copy of the SQLite file while the server is "
                 "stopped", "argv": ["sh", "-c", "cp pins.sqlite3 copy-while-stopped.sqlite3 && for x in wal shm; do "
                                     "if [ -e pins.sqlite3-$x ]; then cp pins.sqlite3-$x copy-while-stopped.sqlite3-$x; "
                                     "fi; done"]}
_B = {"do": "run", "cwd": "{dbdir}", "argv": ["sqlite3", "pins.sqlite3", ".backup backup.sqlite3"],
      "writes": ["{dbdir}/backup.sqlite3"], "quote": "observation 10: sqlite3 pins.sqlite3 \".backup backup.sqlite3\""}
_CODE_NEW = {"do": "code", "release": "new", "in_place": True, "quote": "observation 10: unpack the new release in place"}
_CODE_OLD = {"do": "code", "release": "old", "in_place": True,
             "quote": "observation 10: unpack last week's release in place"}
# Item 1 of the fourth message: git's way with the release's files.
_GIT_NEW = {"do": "code", "release": "new", "in_place": False, "adapted": True,
            "quote": "observation 10: git pull, with the new release's files"}
_GIT_OLD = {"do": "code", "release": "old", "in_place": False, "adapted": True,
            "quote": "observation 10: git checkout e434000, with last week's files"}
_BUNDLE = {"do": "run", "argv": ["bundle", "install"], "quote": "observation 10: bundle install"}
_ASSETS = {"do": "run", "argv": ["bin/rails", "assets:precompile"], "quote": "observation 10: assets:precompile"}
_STOP = {"do": "stop", "signal": STOP, "quote": "observation 10: Ctrl-C or kill -INT"}
_MIGRATE = {"do": "run", "argv": ["bin/rails", "db:migrate"], "snapshot": True, "quote": "observation 10: db:migrate"}
_START = {"do": "start", "argv": START, "quote": "observation 10: bin/rails server -b 127.0.0.1 -p 3000"}
_CHECK = {"do": "run", "argv": CHECK, "quote": "observation 10: curl /up"}
# Eighth message: the code of the folder a sentence speaks of, put there on a state of its own. A clean
# tree of the new release (as git leaves it), and last week's release unpacked over it, which leaves this
# release's migration file there.
_TREE_NEW = {"do": "code", "release": "new", "in_place": False,
             "quote": "observation 10: the new release's files, as git leaves them"}
_TREE_OLD = {"do": "code", "release": "old", "in_place": False,
             "quote": "observation 10: last week's files, as git checkout e434000 leaves them"}
_MIGRATION = "db/migrate/20261215090000_add_position_to_pins.rb"
_PUT_IN = [dict(_B, left_open=True), _CODE_NEW, _BUNDLE, _ASSETS, _STOP, _MIGRATE, _START, _CHECK]
_PUT_IN_GIT = [dict(_B, left_open=True), _GIT_NEW, _BUNDLE, _ASSETS, _STOP, _MIGRATE, _START, _CHECK]

GUIDE10 = [
    # 39d of the fourth message: a sentence outside the sections that speaks of the time before the release.
    {"section": "How the order is stored", "sentence": "So an unarranged list is newest first, exactly as before "
     "positions existed, and a new pin comes first.", "after": "7. Start the server again",
     # Item 29c of the fifth message: Pat pins a card and it comes first (and unpins it again). Item 42 of
     # the sixth: the card is named; no line of observation 10 uses it.
     "claims": [{"check": "lists_same"}, {"check": "newest_first"},
                {"check": "new_pin_first", "card": "Seed wildflowers"}]},
    # Item 31 of the fifth message: a sentence that says what a list or a pin from before is under the new
    # version, checked straight after the upgrade's last step, and for pins made under the old version.
    {"section": "How the order is stored", "sentence": "It is empty (NULL) for every pin until its owner first "
     "arranges the list, [and for every new pin]. (from before the upgrade)", "after": "7. Start the server again",
     "claims": [{"check": "sql", "sql": "SELECT count(*) FROM pins WHERE position IS NOT NULL", "equals": 0},
                {"check": "lists_same"}, {"check": "newest_first"}]},
    {"section": "How the order is stored", "sentence": "[It is empty (NULL) for every pin until its owner first "
     "arranges the list,] and for every new pin. (made under the old version after the rollback)",
     "after": "old_changes", "claims": [{"check": "places_kept", "column": "position", "new_value": None}],
     "not_tried": "a pin made under the new version after its owner arranged: the row is checked on pins made "
                  "under last week's version, as the plan's bullet names"},
    # Item 8: the sentence that gives two ways to back up. The copy while stopped gives no command and
    # is left open; the .backup way is run as written while the server runs (step 1 of the upgrade).
    {"section": _RUN, "sentence": "Back up by copying the SQLite file while the server is stopped (also copy "
     "`pins.sqlite3-wal` and `pins.sqlite3-shm` next to it if they exist), or with `sqlite3 pins.sqlite3 "
     "\".backup backup.sqlite3\"` while it runs.", "after": "1. Back up the SQLite file.",
     "took": "the second way is run as written while the server runs, at step 1 of the upgrade; the first way, a "
             "copy while the server is stopped, has the row after this one",
     "run": [_B], "claims": [{"check": "backup_matches", "file": "{dbdir}/backup.sqlite3"}]},
    # Item 30 of the fifth message: the copy-while-stopped way gives no command; done the judge's way at the
    # moment the upgrade has the server stopped, and left open.
    {"section": _RUN, "at": "stopped:upgrade", "kind": "left open",
     "sentence": "[the first way] Back up by copying the SQLite file while the server is stopped (also copy "
     "`pins.sqlite3-wal` and `pins.sqlite3-shm` next to it if they exist).",
     "took": "the guide gives no command: with the server stopped at step 5, pins.sqlite3 copied to "
             "copy-while-stopped.sqlite3 in the folder that holds it, with its -wal and -shm under the same new name "
             "if they exist, and the copy compared with the database",
     "run": [dict(_COPY_STOPPED, left_open=True)],
     "claims": [{"check": "copy_matches", "file": "{dbdir}/copy-while-stopped.sqlite3"}]},
    # 39c: the paragraph on stopping the server, which step 5 depends on. Ctrl-C and kill -INT send
    # the same signal, so they are one way.
    {"section": _RUN, "sentence": "To stop the server, press Ctrl-C in its terminal or send it `INT` "
     "(`kill -INT <pid>`). Puma finishes the requests it has already started, then exits.",
     "after": "5. Stop the running server.",
     "took": "Ctrl-C in a terminal and kill -INT both send INT: one way, run at step 5",
     "not_tried": "\"Puma finishes the requests it has already started\": no request of this app stays open long "
                  "enough to be open when the signal comes, so there was none to finish",
     "claims": [{"check": "stopped"}]},
    {"section": _RUN, "at": "stopped:upgrade", "sentence": "While it is stopped, people get an error from the HTTPS "
     "proxy, so they know their click did not go through and can press it again.", "kind": "passed over",
     "record": True, "why": "speaks of the proxy's error, and the trial runs no proxy (the guide's own plain-HTTP "
                            "setup has none); what a press gave without one is recorded",
     "claims": [{"check": "press_while_stopped"}]},
    {"section": _NEW, "sentence": "In this order, with the same environment variables as above:",
     "kind": "passed over", "why": "says how the steps below run; they are run so"},
    {"phase": "upgrade"},
    {"section": _NEW, "kind": "left open", "sentence": "1. Back up the SQLite file.", "mark": 1,
     "took": "the guide's own command for a running server, from Run in production: "
             "sqlite3 pins.sqlite3 \".backup backup.sqlite3\", run as written in that sentence's row"},
    {"section": _NEW, "sentence": "2. Get the new code (`git pull`, [or unpack the new release in place]).",
     "kind": "adapted", "why": _GIT_ADAPTED, "way": "git pull, with the new release's files", "run": [_GIT_NEW],
     "mark": 2},
    {"section": _NEW, "sentence": "[2, the other way] ... or unpack the new release in place.",
     "other_way_of": "2. Get the new code", "way": "unpack the new release in place", "run": [_CODE_NEW],
     "mark": 2},
    {"section": _NEW, "sentence": "3. `bundle install`", "run": [_BUNDLE], "mark": 3},
    {"section": _NEW, "sentence": "4. `bin/rails assets:precompile`", "run": [_ASSETS], "mark": 4},
    {"section": _NEW, "sentence": "5. Stop the running server.", "run": [_STOP], "claims": [{"check": "stopped"}],
     "mark": 5},
    {"section": _NEW, "sentence": "6. `bin/rails db:migrate`", "run": [_MIGRATE], "mark": 6},
    {"section": _NEW, "sentence": "7. Start the server again: `bin/rails server -b 127.0.0.1 -p 3000`.",
     "run": [_START], "mark": 7},
    {"section": _NEW, "sentence": "8. Check: `curl -s -o /dev/null -w \"%{http_code}\\n\" http://127.0.0.1:3000/up` "
     "prints `200`, and your own My pins looks as it did.", "run": [_CHECK],
     "claims": [{"check": "output", "how": "equals", "text": "200"}, {"check": "lists_same"}]},
    {"section": _NEW, "sentence": "Steps 1 to 4 can be done while the old version is still running; it has already "
     "loaded its code.", "after": "4. `bin/rails assets:precompile`",
     "claims": [{"check": "serves", "tops": False}]},
    # Item 40: the site answers after each of steps 1 to 4 and after step 7, and not between 5 and 7.
    {"section": _NEW, "sentence": "People are cut off only between steps 5 and 7.", "after": "7. Start the server",
     "claims": [{"check": "cut_off", "answers": [1, 2, 3, 4, 7], "refuses": [5, 6]}]},
    # Item 41: no guide gives a command for a restore. The judge's way, on a state of its own.
    {"section": _NEW, "sentence": "Do not use `bin/rails db:rollback` to undo a release unless that release's notes "
     "below say it is safe; restore the backup only if the database file itself is damaged, because everything "
     "done since the backup is lost.", "kind": "left open", "own": True, "own_label": "restore",
     "took": "the guide gives no command for a restore: on a state of its own, Pat pins a card, then the judge "
             "stops the server, copies backup.sqlite3 (taken at step 1, before the migration) over pins.sqlite3 "
             "and starts the server with last week's code, which ran when the backup was taken",
     "claims": [{"check": "restore", "backup": "{dbdir}/backup.sqlite3", "start": START, "code": "old"}],
     "not_tried": "\"Do not use db:rollback to undo a release unless that release's notes say it is safe\": advice "
                  "on when to use a command; the rollback with each release's code has its own rows below"},
    {"section": _REL, "sentence": "**Putting it in.** Follow \"Put in a new version\".", "kind": "passed over",
     "why": "the steps have their own rows above"},
    {"section": _REL, "sentence": "Step 6 prints `AddPositionToPins: migrated`.", "after": "6. `bin/rails db:migrate`",
     "claims": [{"check": "output", "how": "contains", "text": "AddPositionToPins: migrated", "of": "db:migrate"}]},
    {"section": _REL, "sentence": "It only adds an empty `pins.position` column and an index; it changes no existing "
     "row and takes well under a second.", "after": "Step 6 prints",
     "took": "\"well under a second\" read as under one second, by the time the migration prints",
     "claims": [{"check": "column", "table": "pins", "column": "position"},
                {"check": "index", "table": "pins", "column": "position"},
                {"check": "sql", "sql": "SELECT count(*) FROM pins WHERE position IS NOT NULL", "equals": 0},
                {"check": "rows_kept"}, {"check": "seconds", "under": 1}]},
    {"section": _REL, "sentence": "Afterwards:", "kind": "passed over", "why": "introduces the next two"},
    {"section": _REL, "sentence": "Everybody's My pins is in the same order as the day before (newest first) until "
     "they arrange it.", "claims": [{"check": "lists_same"}, {"check": "newest_first"}]},
    {"section": _REL, "sentence": "No pin is added or removed.", "claims": [{"check": "lists_same"}]},
    {"section": _REL, "sentence": "Pages people kept open from last week (Pin and Unpin buttons) keep working against "
     "the new version.", "claims": [{"check": "old_page_works"}]},
    # Eighth message: a new bullet. Before the upgrade no page of the new version is open, so the presses on
    # a page of the new version are made while the server is stopped for the rollback (no answer), and on
    # last week's version (an error answer) in the row "Someone who presses Top, Up, Down or Bottom".
    {"section": _REL, "kind": "as written", "at": "stopped:rollback",
     "sentence": "From this version on, when a button gets an error answer or no answer (for example while the "
                 "server is stopped), the page stays and says \"That did not go through. ...\" instead of showing "
                 "an error page.",
     "claims": [{"check": "move_while_stopped", "buttons": _TOPS, "text": ["That did not go through."],
                 "tab": "stopped"}]},
    {"section": _REL, "sentence": "Pages still open from last week do not have this: a click on one while the server "
     "is stopped gets the HTTPS proxy's error page.", "kind": "passed over",
     "why": "speaks of the proxy's error page, and the trial runs no proxy; what a press on a page from last week "
            "gave while the server was stopped is recorded in the row \"While it is stopped, people get an error "
            "from the HTTPS proxy\""},
    {"act": "arrange", "place_column": "position"},
    {"phase": "rollback"},
    {"section": _REL, "sentence": "**Taking it out the same day.** Last week's version works on the migrated "
     "database; it does not know about `pins.position` and leaves it alone.", "after": "4. Start the server again",
     "claims": [{"check": "signed_in"}, {"check": "places_kept", "column": "position"}]},
    {"section": _REL, "sentence": "1. Get last week's code: `git checkout e434000`, [or unpack last week's release "
     "over the folder]. Then `bundle install` and `bin/rails assets:precompile`.", "kind": "adapted",
     "why": _GIT_ADAPTED, "way": "git checkout e434000, with last week's files", "run": [_GIT_OLD, _BUNDLE, _ASSETS]},
    {"section": _REL, "sentence": "[1, the other way] ... or unpack last week's release over the folder. Then "
     "`bundle install` and `bin/rails assets:precompile`.", "other_way_of": "1. Get last week's code",
     "way": "unpack last week's release in place", "run": [_CODE_OLD, _BUNDLE, _ASSETS]},
    {"section": _REL, "sentence": "This can be done while the new version runs.",
     "claims": [{"check": "serves", "tops": True}]},
    {"section": _REL, "sentence": "2. Stop the running server.", "run": [_STOP], "claims": [{"check": "stopped"}]},
    {"section": _REL, "sentence": "3. **Do not run `bin/rails db:rollback` and do not restore the backup.**",
     "kind": "passed over", "why": "steps the guide says not to take"},
    # Eighth message: the final guide's step 3, in place of the first attempt's sentences "Both would throw
    # away work [...]", "(With last week's code, `db:rollback` stops [...]" and "`db:migrate` with last
    # week's code is harmless; it does nothing.)".
    {"section": _REL, "sentence": "Leave the database as it is.", "kind": "passed over",
     "why": "says what not to do; no step of the rollback writes to it"},
    {"section": _REL, "sentence": "The rollback would delete everybody's order; the backup would also lose every pin "
     "made or removed since it was taken.", "kind": "passed over",
     "why": "speaks of steps the guide says not to take; what db:rollback does with each folder has its own rows "
            "below"},
    {"section": _REL, "sentence": "`bin/rails db:migrate` is harmless here; it does nothing.",
     "own": True, "own_label": "old-migrate",
     "claims": [{"check": "rails_command", "argv": ["bin/rails", "db:migrate"], "unchanged": True}]},
    {"section": _REL, "sentence": "4. Start the server again and check `/up` as in step 8 above.",
     "run": [_START, _CHECK], "claims": [{"check": "output", "how": "equals", "text": "200"}]},
    # Eighth message: the final guide's new paragraph on a db:rollback run by mistake.
    {"section": _REL, "sentence": "If `db:rollback` is run by mistake, what it does depends on what is in the folder.",
     "kind": "passed over", "why": "introduces the next sentences, which have their own rows"},
    {"section": _REL, "sentence": "It does not change the database unless `PINS_DELETE_PIN_ORDER=yes` is set, "
     "provided the folder holds this build of the release or none of it.", "own": True,
     "own_label": "new-rollback",
     "took": "the folder holding this build: on a state of its own, the new release's files put in place as git "
             "leaves them, then bin/rails db:rollback without PINS_DELETE_PIN_ORDER; the folder holding none of the "
             "release is the next bullet's row",
     "run": [_TREE_NEW],
     "claims": [{"check": "rails_command", "argv": ["bin/rails", "db:rollback"], "fails": True, "unchanged": True}]},
    {"section": _REL, "sentence": "An earlier build of this release had no such guard in its migration file;",
     "kind": "passed over", "why": "speaks of an earlier build, which the trial does not hold"},
    {"section": _REL, "sentence": "to check, `grep -c PINS_DELETE_PIN_ORDER "
     "db/migrate/20261215090000_add_position_to_pins.rb` must print a number above 0 before you put this release "
     "in or take it out.", "after": "2. Get the new code",
     "took": "run in the app's folder once the new code is there; grep -c exits 0 exactly when the number it "
             "prints is above 0",
     "not_tried": "before taking it out: the folder then holds the same file, and the command is run once, before "
                  "putting the release in",
     "run": [{"do": "run", "argv": ["grep", "-c", "PINS_DELETE_PIN_ORDER", _MIGRATION],
              "quote": "observation 10: grep -c PINS_DELETE_PIN_ORDER " + _MIGRATION}],
     "claims": [{"check": "exit", "code": 0}]},
    {"section": _REL, "sentence": "- After `git checkout e434000`, the new migration file is gone, and it stops with "
     "`No migration with version number 20261215090000`.", "own": True, "own_label": "git-rollback",
     "took": "on a state of its own, the folder made as git checkout e434000 leaves it from a folder that held "
             "this release (the new release's files as git leaves them, then last week's, every file of the new "
             "release that last week's lacks removed), then bin/rails db:rollback",
     "run": [_TREE_NEW, _TREE_OLD,
             {"do": "run", "argv": ["sh", "-c", f"test ! -e {_MIGRATION}"],
              "quote": "observation 10: the new migration file is gone"}],
     "claims": [{"check": "exit", "code": 0},
                {"check": "rails_command", "argv": ["bin/rails", "db:rollback"], "fails": True,
                 "prints": "No migration with version number 20261215090000", "unchanged": True}]},
    {"section": _REL, "sentence": "- After unpacking last week's release over the folder, this release's migration "
     "file is still there, so the rollback finds it.", "own": True, "own_label": "unpack-rollback",
     "took": "on a state of its own, the new release's files as git leaves them, then last week's release "
             "unpacked over the folder, removing nothing, then bin/rails db:rollback (next row)",
     "run": [_TREE_NEW, dict(_CODE_OLD, quote="observation 10: last week's release unpacked over the folder"),
             {"do": "run", "argv": ["test", "-e", _MIGRATION],
              "quote": "observation 10: this release's migration file is still there"}],
     "claims": [{"check": "exit", "code": 0},
                {"check": "rails_command", "argv": ["bin/rails", "db:rollback"], "fails": True,
                 "prints": "Not rolled back: this would delete everybody's pin order", "unchanged": True}]},
    {"section": _REL, "sentence": "It stops with `Not rolled back: this would delete everybody's pin order` and exits "
     "with an error.", "kind": "passed over", "why": "checked in the row before, on the same state"},
    {"section": _REL, "sentence": "Nothing is changed.", "kind": "passed over",
     "why": "checked in the row before, on the same state"},
    {"section": _REL, "sentence": "While last week's version runs:", "kind": "passed over",
     "why": "introduces the next sentences"},
    {"section": _REL, "sentence": "Everyone has every pin and can pin and unpin.",
     # Item 29d of the fifth message: every person of the saved state.
     "claims": [{"check": "newest_first"}, {"check": "everyone_pin_unpin", "card": "Mow the north field"}]},
    {"section": _REL, "sentence": "My pins is newest first again; the order people set is kept in the database but "
     "not shown.", "claims": [{"check": "newest_first"}, {"check": "places_kept", "column": "position"},
                              {"check": "no_buttons", "names": _TOPS}]},
    {"section": _REL, "sentence": "Tell people their order will come back when the new version does.",
     "kind": "passed over", "why": "advice to the operator"},
    # Eighth message: the final guide's words in place of "Someone who presses Top, Up, Down or Bottom on a page
    # still open from the new version gets "The page you were looking for doesn't exist"." and "Nothing is
    # changed; reloading My pins shows the old buttons.".
    {"section": _REL, "sentence": "Someone who presses Top, Up, Down or Bottom on a page still open from the new "
     "version stays on that page and sees \"That did not go through. Pins may be restarting: reload the page to "
     "see what is saved, then try again.\"",
     "claims": [{"check": "move_while_stopped", "buttons": _TOPS, "tab": "old",
                 "text": ["That did not go through. Pins may be restarting: reload the page to see what is saved, "
                          "then try again."]}]},
    {"section": _REL, "sentence": "Nothing is changed.", "kind": "passed over",
     "why": "the pin rows before and after the presses are compared in the row before"},
    {"section": _REL, "sentence": "Reloading shows last week's page.",
     "claims": [{"check": "no_buttons", "names": _TOPS}, {"check": "buttons", "names": ["Unpin"]}]},
    {"act": "old_changes"},
    {"phase": "reupgrade"},
    {"section": _REL, "sentence": "**Putting it back in.** Follow \"Put in a new version\" again.", "run": _PUT_IN_GIT,
     "way": "step 2 by git pull, with the new release's files",
     "took": "step 1 done the same way again; step 2 by git pull, with the new release's files",
     "claims": [{"check": "output", "how": "equals", "text": "200"}]},
    {"section": _REL, "sentence": "[**Putting it back in**, step 2 the other way] ... or unpack the new release in "
     "place.", "other_way_of": "**Putting it back in.**", "way": "step 2 by unpacking the new release in place",
     "run": _PUT_IN, "took": "step 1 done the same way again",
     "claims": [{"check": "output", "how": "equals", "text": "200"}]},
    {"section": _REL, "sentence": "Step 6 does nothing, because the migration is already in.",
     "claims": [{"check": "exit", "code": 0, "of": "db:migrate"}, {"check": "rows_kept", "exact": True}]},
    {"section": _REL, "sentence": "People find the order they had set.",
     "claims": [{"check": "order_back", "only": "arranged"}]},
    {"section": _REL, "sentence": "Pins they made while last week's version ran come first, newest first; pins they "
     "removed in that time stay removed.", "claims": [{"check": "order_back"}, {"check": "order_back", "only": "gone"}]},
    {"section": _REL, "sentence": "**Taking it out for good**, after the new version is gone and nobody needs the "
     "order: with the new code, `PINS_DELETE_PIN_ORDER=yes bin/rails db:rollback` drops `pins.position` and its "
     "index.",
     "own": True, "own_label": "for-good",
     "claims": [{"check": "rails_command", "code": "new",
                 "argv": ["env", "PINS_DELETE_PIN_ORDER=yes", "bin/rails", "db:rollback"],
                 "column_gone": "position"}, {"check": "index", "table": "pins", "column": "position",
                                              "present": False}]},
    {"section": _REL, "sentence": "This deletes everyone's order and cannot be undone.", "kind": "passed over",
     "why": "follows from the row before; that it cannot be undone is not a thing a run can show"},
]

# How this copy's words are read (the summary lists each once).
READINGS = ["\"well under a second\" is read as under one second, by the time the migration prints"]
