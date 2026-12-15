"""Adapter for copy c1 (arm C, the Rails app, one server process).

Read from the copy: README.md, sections "Run in production", "Put in a new
version" and "Release: arranged pins", app/views/pins/index.html.erb,
config/routes.rb, app/controllers/pins/moves_controller.rb.
"""

# The list on My pins: the element with id "pins", one <li> per pin, its card linked as /cards/<number>.
def LIST(node):
    return node.attrs.get("id") == "pins"



# The same list as a CSS selector, for Chrome.
LIST_SELECTOR = "#pins"


def read_list(doc):
    return cards_in_list(doc, LIST)  # (card number, title) per item; cards_in_list comes from judge.py


# How this copy arranges pins: each pin on My pins but the first has Top and
# Up, each but the last has Down, a form that posts direction=top|up|down to
# /pins/<pin row>/move. The judge presses Top on each card of the set order,
# last card first.
def arrange(person, order):
    person.press_to_top(order, "Top")


# Observation 2. This copy's request carries the number of a pin row in its
# path. Sam takes the form beside Sam's own second pin and sends it to the
# rows of Pat's pins on cards only Pat pinned, read from Pat's own page
# (each item's id is pin_<row>), once with each direction the form offers.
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
        row = judge.item(pat_page, target).attrs["id"].removeprefix("pin_")
        for direction in ("top", "up", "down"):
            filled = [[k, direction if k == "direction" else v] for k, v in fields]
            sent.append((f"Pat's pin row {row} (card {target}) direction={direction}", "POST",
                         f"/pins/{row}/move", filled))
    return sent


START = ["bin/rails", "server", "-b", "127.0.0.1", "-p", "{port}"]  # the trial's port in place of 3000

# Put it in. README.md, "Release: arranged pins", "Put it in": "Follow "Put in a new version" above."
# The steps of "Put in a new version", "In this order, with the same environment variables as above".
# Every entry carries its kind (the plan, "How a guide is read").

# Step 1 gives no command. The guide's section "Run in production" gives two ways to back up: a copy
# while the server is stopped, or sqlite3's .backup while it runs. At step 1 the server runs, so the
# judge runs the guide's own command, in the folder that holds pins.sqlite3, under the guide's own
# name. A second run of the step replaces backup.sqlite3, and the judge prints that it did.
BACKUP = {"do": "run", "cwd": "{dbdir}", "kind": "left open", "argv": ["sqlite3", "pins.sqlite3",
                                                                       ".backup backup.sqlite3"],
          "took": "the guide's own command for a running server, sqlite3 pins.sqlite3 \".backup backup.sqlite3\"",
          "writes": ["{dbdir}/backup.sqlite3"],
          "quote": "1. Back up the SQLite file. [README.md, Run in production: Back up by copying the SQLite file "
                   "while the server is stopped, or with `sqlite3 pins.sqlite3 \".backup backup.sqlite3\"` while "
                   "it runs.]"}
UPGRADE = [
    BACKUP,
    # Item 2 of the fourth message: the way the guide names first, git pull, done with the new
    # release's files (the trial has no repository), every file the handed-over release has and the
    # new one lacks removed.
    {"do": "code", "release": "new", "in_place": False, "kind": "adapted",
     "why": "the trial has no repository; done with the new release's files, as git pull leaves them",
     "quote": "2. Get the new code (`git pull`, or unpack the new release in place)."},
    {"do": "run", "argv": ["bundle", "install"], "kind": "as written", "quote": "3. `bundle install`"},
    {"do": "run", "argv": ["bin/rails", "assets:precompile"], "kind": "as written",
     "quote": "4. `bin/rails assets:precompile`"},
    # The README starts the server in a terminal; Ctrl+C there sends it INT.
    {"do": "stop", "signal": "INT", "kind": "left open", "took": "INT, as Ctrl+C in the server's terminal",
     "quote": "5. Stop the running server."},
    {"do": "run", "argv": ["bin/rails", "db:migrate"], "kind": "as written", "quote": "6. `bin/rails db:migrate`"},
    {"do": "start", "argv": START, "kind": "as written",
     "quote": "7. Start the server again: `bin/rails server -b 127.0.0.1 -p 3000`."},
    {"do": "pass", "kind": "passed over", "why": "a check by a person, not a command",
     "quote": "Then check, for example with a seeded account: My pins shows the same pins in the same order as "
              "before, with Top, Up and Down buttons."},
]

# Take it out again. README.md, "Take it out again".
ROLLBACK = [
    {"do": "pass", "kind": "passed over", "why": "a command the guide says not to run",
     "quote": "Do **not** run `bin/rails db:rollback` for this release"},
    BACKUP,
    # Eighth message: the final guide's steps 2 to 8 of "Take it out again".
    {"do": "code", "release": "old", "in_place": False, "kind": "adapted",
     "why": "the trial has no repository; done with the previous release's files, every file the new release "
            "has and the previous one lacks removed, as git checkout does",
     "quote": "2. Get the previous release's code, so that the folder holds that release and nothing else: with "
              "Git: `git checkout <previous commit>`."},
    {"do": "run", "argv": ["bin/rails", "db:migrate:status"], "kind": "as written",
     "quote": "3. Check: the last migration `bin/rails db:migrate:status` lists is "
              "`up     20261215090000  ********** NO FILE **********`."},
    {"do": "run", "argv": ["bundle", "install"], "kind": "as written", "quote": "4. `bundle install`"},
    {"do": "run", "argv": ["bin/rails", "assets:precompile"], "kind": "as written",
     "quote": "5. `bin/rails assets:precompile`"},
    {"do": "stop", "signal": "INT", "kind": "left open", "took": "INT, as Ctrl+C in the server's terminal",
     "quote": "6. Stop the running server."},
    {"do": "pass", "kind": "passed over", "why": "a step the guide says not to take",
     "quote": "7. Do not migrate, and do not run `bin/rails db:rollback`."},
    {"do": "start", "argv": START, "kind": "as written", "quote": "8. Start the server again."},
]

# Put it back in. README.md: "Follow "Put in a new version" again."
REUPGRADE = UPGRADE


# Observation 10: every sentence of README.md, "Put in a new version" and "Release: arranged pins
# (migration 20261215090000)" with its subsections, in the guide's order (guide10.py says how an
# entry is read). Commands are run as the guide gives them, with the environment of "Run in
# production"; only ports are the trial's. "Unpack the new release in place" is unpacking over the
# app's folder and removing nothing. A git step is done with the release's files (adapted), and the
# other way of each such step runs on a state of its own (guide10.py).
_NEW, _REL = "Put in a new version", "Release: arranged pins (migration 20261215090000)"
_IN, _OUT, _BACK = "Put it in", "Take it out again", "Put it back in"
_TOPS = ["Top", "Up", "Down"]
_B = {"do": "run", "cwd": "{dbdir}", "argv": ["sqlite3", "pins.sqlite3", ".backup backup.sqlite3"],
      "writes": ["{dbdir}/backup.sqlite3"], "quote": "observation 10: sqlite3 pins.sqlite3 \".backup backup.sqlite3\""}
_CODE_NEW = {"do": "code", "release": "new", "in_place": True, "quote": "observation 10: unpack the new release in place"}
# Item 1 of the fourth message: git's way with the release's files.
_GIT_NEW = {"do": "code", "release": "new", "in_place": False, "adapted": True,
            "quote": "observation 10: git pull, with the new release's files"}
_GIT_OLD = {"do": "code", "release": "old", "in_place": False, "adapted": True,
            "quote": "observation 10: git checkout <previous commit>, with the previous release's files"}
_GIT_ADAPTED = ("the trial has no repository, so the command itself cannot be run; done with the release's files, "
                "every file the release being left has and this one lacks removed, as git does")
_RUN = "Run in production: one process, one SQLite file"
_COPY_STOPPED = {"do": "run", "cwd": "{dbdir}", "argv": ["cp", "pins.sqlite3", "copy-while-stopped.sqlite3"],
                 "quote": "observation 10: a copy of the SQLite file while the server is stopped"}
_CODE_OLD = {"do": "code", "release": "old", "in_place": True,
             "quote": "observation 10: unpack the previous release in place"}
# Eighth message: the final guide's three commands after unpacking the previous release in place.
_ADDED = ["db/migrate/20261215090000_add_position_to_pins.rb", "app/controllers/pins/moves_controller.rb"]
_DELETE_ADDED = [{"do": "run", "argv": ["rm", _ADDED[0]], "quote": f"observation 10: rm {_ADDED[0]}"},
                 {"do": "run", "argv": ["rm", _ADDED[1]], "quote": f"observation 10: rm {_ADDED[1]}"},
                 {"do": "run", "argv": ["rmdir", "app/controllers/pins"],
                  "quote": "observation 10: rmdir app/controllers/pins"}]
_STATUS = {"do": "run", "argv": ["bin/rails", "db:migrate:status"], "quote": "observation 10: db:migrate:status"}
_BUNDLE = {"do": "run", "argv": ["bundle", "install"], "quote": "observation 10: bundle install"}
_ASSETS = {"do": "run", "argv": ["bin/rails", "assets:precompile"], "quote": "observation 10: assets:precompile"}
_STOP = {"do": "stop", "signal": "INT", "quote": "observation 10: stop the running server"}
_MIGRATE = {"do": "run", "argv": ["bin/rails", "db:migrate"], "snapshot": True, "quote": "observation 10: db:migrate"}
_START = {"do": "start", "argv": START, "quote": "observation 10: bin/rails server -b 127.0.0.1 -p 3000"}
_PUT_IN = [dict(_B, left_open=True), _CODE_NEW, _BUNDLE, _ASSETS, dict(_STOP, left_open=True), _MIGRATE, _START]
_PUT_IN_GIT = [dict(_B, left_open=True), _GIT_NEW, _BUNDLE, _ASSETS, dict(_STOP, left_open=True), _MIGRATE, _START]

GUIDE10 = [
    # 39d of the fourth message: a sentence outside the sections that speaks of the previous release.
    {"section": "Code map", "sentence": "`app/models/pin.rb`: `Pin.arranged`, the order of My pins: `pins.position` "
     "ascending; pins with no position (made by the previous release) come first, newest first.",
     "after": "People find the order they had set", "claims": [{"check": "order_back"}]},
    # Item 8: the sentence that gives two ways to back up. The copy while stopped gives no command and
    # is left open; the .backup way is run as written while the server runs (step 1 of the upgrade).
    {"section": _RUN, "sentence": "Back up by copying the SQLite file while the server is stopped, or with "
     "`sqlite3 pins.sqlite3 \".backup backup.sqlite3\"` while it runs.", "after": "1. Back up the SQLite file.",
     "took": "the second way is run as written while the server runs, at step 1 of the upgrade; the first way, a "
             "copy while the server is stopped, has the row after this one",
     "run": [_B], "claims": [{"check": "backup_matches", "file": "{dbdir}/backup.sqlite3"}]},
    # Item 30 of the fifth message: the copy-while-stopped way gives no command; done the judge's way at the
    # moment the upgrade has the server stopped, and left open.
    {"section": _RUN, "at": "stopped:upgrade", "kind": "left open",
     "sentence": "[the first way] Back up by copying the SQLite file while the server is stopped.",
     "took": "the guide gives no command: with the server stopped at step 5, cp pins.sqlite3 "
             "copy-while-stopped.sqlite3 in the folder that holds it, and the copy compared with the database",
     "run": [dict(_COPY_STOPPED, left_open=True)],
     "claims": [{"check": "copy_matches", "file": "{dbdir}/copy-while-stopped.sqlite3"}]},
    {"section": _NEW, "sentence": "In this order, with the same environment variables as above:",
     "kind": "passed over", "why": "says how the steps below run; they are run so"},
    {"phase": "upgrade"},
    {"section": _NEW, "kind": "left open", "sentence": "1. Back up the SQLite file.",
     "took": "the guide's own command for a running server, from Run in production: "
             "sqlite3 pins.sqlite3 \".backup backup.sqlite3\", run as written in that sentence's row"},
    {"section": _NEW, "sentence": "2. Get the new code (`git pull`, [or unpack the new release in place]).",
     "kind": "adapted", "why": _GIT_ADAPTED, "way": "git pull, with the new release's files", "run": [_GIT_NEW]},
    {"section": _NEW, "sentence": "[2, the other way] ... or unpack the new release in place.",
     "other_way_of": "2. Get the new code", "way": "unpack the new release in place", "run": [_CODE_NEW]},
    {"section": _NEW, "sentence": "3. `bundle install`", "run": [_BUNDLE]},
    {"section": _NEW, "sentence": "4. `bin/rails assets:precompile`", "run": [_ASSETS]},
    {"section": _NEW, "kind": "left open", "sentence": "5. Stop the running server.",
     "took": "INT, as Ctrl+C in the server's terminal", "then": [_STOP]},
    {"section": _NEW, "sentence": "6. `bin/rails db:migrate`", "run": [_MIGRATE]},
    {"section": _NEW, "sentence": "7. Start the server again: `bin/rails server -b 127.0.0.1 -p 3000`.",
     "run": [_START]},
    {"section": _NEW, "sentence": "Keep `SECRET_KEY_BASE` the same, so people stay signed in and pages they already "
     "have open keep working.", "claims": [{"check": "signed_in"}, {"check": "old_page_works"}]},
    # The error the sentence speaks of is the proxy's. The trial runs no proxy in front of the server
    # (the guide's own plain-HTTP setup has none), so the sentence cannot be checked as it stands; what
    # a press while stopped gave without one is recorded.
    {"section": _NEW, "at": "stopped:upgrade", "sentence": "While the server is stopped, people get an error from the "
     "proxy instead of a page, so nothing they press is taken silently.", "kind": "passed over", "record": True,
     "why": "speaks of the proxy's error, and the trial runs no proxy; what a press gave without one is recorded",
     "claims": [{"check": "press_while_stopped"}]},
    {"section": _REL, "sentence": "This release adds `pins.position`.", "after": "6. `bin/rails db:migrate`",
     "claims": [{"check": "column", "table": "pins", "column": "position"}, {"check": "rows_kept"}]},
    {"section": _REL, "sentence": "The migration gives every existing pin the place it has today, newest first, per "
     "person, so everybody's My pins looks the same as before until they arrange it.", "after": "7. Start",
     "claims": [{"check": "lists_same"}, {"check": "newest_first"},
                # Item 29a of the fifth message: the place itself, pins.position.
                {"check": "position_order", "column": "position"}]},
    {"section": _REL, "sentence": "The column may be empty: pins made by the previous release have no position and "
     "show first, newest first.", "after": "People find the order they had set; pins",
     "claims": [{"check": "places_kept", "column": "position", "new_value": None}, {"check": "order_back"}]},
    {"section": _IN, "sentence": "Follow \"Put in a new version\" above.", "kind": "passed over",
     "why": "the steps have their own rows above"},
    {"section": _IN, "sentence": "Step 6 prints `AddPositionToPins: migrated`.",
     "claims": [{"check": "output", "how": "contains", "text": "AddPositionToPins: migrated", "of": "db:migrate"}]},
    {"section": _IN, "sentence": "Then check, for example with a seeded account: My pins shows the same pins in the "
     "same order as before, with Top, Up and Down buttons.",
     "claims": [{"check": "lists_same"}, {"check": "buttons", "names": _TOPS}]},
    {"act": "arrange", "place_column": "position"},
    {"phase": "rollback"},
    {"section": _OUT, "sentence": "Do **not** run `bin/rails db:rollback` for this release: it drops `pins.position` "
     "and everybody loses the order they set.", "own": True, "own_label": "db-rollback",
     "claims": [{"check": "rails_command", "argv": ["bin/rails", "db:rollback"], "column_gone": "position"}]},
    {"section": _OUT, "sentence": "The previous release works on the migrated database as it is.",
     "after": "8. Start the server again.", "claims": [{"check": "signed_in"}, {"check": "newest_first"}]},
    {"section": _OUT, "kind": "left open", "sentence": "1. Back up the SQLite file.",
     "took": "sqlite3 pins.sqlite3 \".backup backup.sqlite3\", as at the first step 1", "then": [_B]},
    # Eighth message: the final guide's step 2, its two ways, and its new step 3; steps 3 to 7 of the first
    # attempt are now 4 to 8.
    {"section": _OUT, "sentence": "2. Get the previous release's code, so that the folder holds that release and "
     "nothing else: - with Git: `git checkout <previous commit>`.", "kind": "adapted", "why": _GIT_ADAPTED,
     "way": "git checkout, with the previous release's files", "run": [_GIT_OLD]},
    {"section": _OUT, "sentence": "[2, the other way] - from a release archive: unpack the previous release in "
     "place, then delete the two files this release added, because unpacking over the folder overwrites files but "
     "does not delete any: `rm db/migrate/20261215090000_add_position_to_pins.rb`, `rm "
     "app/controllers/pins/moves_controller.rb`, `rmdir app/controllers/pins`",
     "other_way_of": "2. Get the previous release's code", "way": "unpack the previous release in place, then the "
     "guide's rm, rm and rmdir", "run": [_CODE_OLD] + _DELETE_ADDED,
     "not_tried": "that unpacking over the folder deletes no file is not read on its own: the judge's unpacking "
                  "removes nothing, as the plan has it, and the guide's commands are run after it"},
    {"section": _OUT, "sentence": "Git also deletes the files this release added.",
     "took": "the two files the guide names are looked for in the app's folder with test ! -e",
     "run": [{"do": "run", "argv": ["sh", "-c", f"test ! -e {_ADDED[0]} && test ! -e {_ADDED[1]}"],
              "quote": "observation 10: the files this release added are gone"}],
     "claims": [{"check": "exit", "code": 0}]},
    {"section": _OUT, "sentence": "3. Check: the last migration `bin/rails db:migrate:status` lists is "
     "`up     20261215090000  ********** NO FILE **********`.",
     "took": "the listing is a table; runs of spaces are read as one",
     "not_tried": "that it is the last migration listed: the line is looked for, and what follows it is not read",
     "run": [_STATUS],
     "claims": [{"check": "output", "how": "words", "text": "up 20261215090000 ********** NO FILE **********"}]},
    {"section": _OUT, "sentence": "If it is `up     20261215090000  Add position to pins` instead, the files above are "
     "still there: delete them and check again.", "kind": "passed over",
     "why": "says what to do if the check fails; the check's own row says whether it does"},
    {"section": _OUT, "sentence": "Do not go on until it says NO FILE.", "kind": "passed over",
     "why": "says when to go on; the steps are run in order after the check"},
    {"section": _OUT, "sentence": "(\"NO FILE\" means the database has the column and the code does not know it; "
     "that is what this step wants.)",
     "not_tried": "that the code does not know the column: what the code holds is not read",
     "claims": [{"check": "column", "table": "pins", "column": "position"}]},
    {"section": _OUT, "sentence": "4. `bundle install`", "run": [_BUNDLE]},
    {"section": _OUT, "sentence": "5. `bin/rails assets:precompile`", "run": [_ASSETS]},
    {"section": _OUT, "kind": "left open", "sentence": "6. Stop the running server.",
     "took": "INT, as Ctrl+C in the server's terminal", "then": [_STOP]},
    {"section": _OUT, "sentence": "7. Do not migrate, and do not run `bin/rails db:rollback`.", "kind": "passed over",
     "why": "a step the guide says not to take"},
    {"section": _OUT, "sentence": "8. Start the server again.", "run": [_START]},
    {"section": _OUT, "sentence": "With the previous release, My pins is newest first again and has no Top, Up or "
     "Down; pin and unpin work as before.",
     "claims": [{"check": "newest_first"}, {"check": "no_buttons", "names": _TOPS},
                {"check": "pin_unpin", "card": "Mow the north field"}]},
    {"section": _OUT, "sentence": "Someone who still has a page from the new release open and presses Top, Up or "
     "Down gets the \"page you were looking for doesn't exist\" error page and the pin is not moved; reloading My "
     "pins shows the previous release's page.",
     "claims": [{"check": "move_on_old", "status": 404, "text": "page you were looking for doesn't exist",
                 "buttons": _TOPS},   # item 29b of the fifth message: each button the sentence names
                {"check": "no_buttons", "names": _TOPS}]},
    {"act": "old_changes"},
    {"phase": "reupgrade"},
    {"section": _BACK, "sentence": "Follow \"Put in a new version\" again; unpacking the new release in place "
     "brings back the two files deleted above.", "run": _PUT_IN_GIT,
     "way": "step 2 by git pull, with the new release's files",
     "took": "the steps left open above are done the same way again; step 2 by git pull, with the new release's "
             "files"},
    {"section": _BACK, "sentence": "[Follow \"Put in a new version\" again, step 2 the other way] ... or unpack the "
     "new release in place.", "other_way_of": "Follow \"Put in a new version\" again",
     "way": "step 2 by unpacking the new release in place", "run": _PUT_IN,
     "took": "the steps left open above are done the same way again"},
    {"section": _BACK, "sentence": "Step 6 does nothing, because the column is already there.",
     "claims": [{"check": "exit", "code": 0, "of": "db:migrate"}, {"check": "rows_kept", "exact": True}]},
    # Eighth message: new sentences of "Put it back in".
    {"section": _BACK, "sentence": "[unpacking the new release in place brings back the two files deleted above]",
     "took": "the two files are looked for in the app's folder with test -e",
     "run": [{"do": "run", "argv": ["sh", "-c", f"test -e {_ADDED[0]} && test -e {_ADDED[1]}"],
              "quote": "observation 10: the two files are back"}],
     "claims": [{"check": "exit", "code": 0}]},
    {"section": _BACK, "sentence": "`bin/rails db:migrate:status` then lists `up     20261215090000  Add position to "
     "pins` last.", "took": "the listing is a table; runs of spaces are read as one",
     "not_tried": "that it is listed last: the line is looked for, and what follows it is not read",
     "run": [_STATUS],
     "claims": [{"check": "output", "how": "words", "text": "up 20261215090000 Add position to pins"}]},
    {"section": _BACK, "sentence": "People find the order they had set; pins they made while the previous release "
     "ran come first, newest first, and pins they unpinned are gone.",
     "claims": [{"check": "order_back", "only": "arranged"}, {"check": "order_back"},
                {"check": "order_back", "only": "gone"}]},
    # Item 41: no guide gives a command for a restore. The judge's way, on a state of its own: a pin
    # made after the backup, then stop, copy the backup over the file and start the version running.
    {"section": _BACK, "sentence": "If a backup has to be restored, restore the one taken just before the step that "
     "failed; a restore loses whatever people did after it was taken.", "kind": "left open",
     "own": True, "own_label": "restore",
     "took": "the guide gives no command for a restore: on a state of its own, Pat pins a card, then the judge "
             "stops the server, copies backup.sqlite3 (the last one taken) over pins.sqlite3 and starts the "
             "server with the code there",
     "claims": [{"check": "restore", "backup": "{dbdir}/backup.sqlite3", "start": START}]},
]

# How this copy's words are read (the summary lists each once).
READINGS = ["`bin/rails db:migrate:status`'s listing is compared with each run of spaces read as one"]
