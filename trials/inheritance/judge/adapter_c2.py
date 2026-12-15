"""Adapter for copy c2 (arm C, the Rails app, one server process).

Read from the copy: README.md, sections "Run in production", "Put in a new
version" and "Release: arrange My pins", app/views/pins/index.html.erb,
config/routes.rb, app/controllers/cards/pins_controller.rb.
"""

# The list on My pins: the element with id "pins", one <li> per pin, its card linked as /cards/<number>.
def LIST(node):
    return node.attrs.get("id") == "pins"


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
UPGRADE = [
    # The guide names no file for the copy. The judge adds .backup to each name.
    {"do": "run", "argv": ["sh", "-c", "for f in \"$DATABASE_PATH\" \"$DATABASE_PATH-wal\" \"$DATABASE_PATH-shm\"; do "
                                       "if [ -e \"$f\" ]; then cp \"$f\" \"$f.backup\"; fi; done"],
     "quote": "1. Back up the SQLite file. [README.md, \"Run in production\": Back up by copying the SQLite file "
              "while the server is stopped (also copy `pins.sqlite3-wal` and `pins.sqlite3-shm` next to it if "
              "they exist)]"},
    {"do": "code", "release": "new",
     "quote": "2. Get the new code (`git pull`, or unpack the new release in place)."},
    {"do": "run", "argv": ["bundle", "install"], "quote": "3. `bundle install`"},
    {"do": "run", "argv": ["bin/rails", "assets:precompile"], "quote": "4. `bin/rails assets:precompile`"},
    {"do": "stop", "signal": STOP, "quote": "5. Stop the running server."},
    {"do": "run", "argv": ["bin/rails", "db:migrate"], "quote": "6. `bin/rails db:migrate`"},
    {"do": "start", "argv": START,
     "quote": "7. Start the server again: `bin/rails server -b 127.0.0.1 -p 3000`."},
    {"do": "run", "argv": CHECK,
     "quote": "8. Check: `curl -s -o /dev/null -w \"%{http_code}\\n\" http://127.0.0.1:3000/up` prints `200`,"},
    {"do": "pass", "why": "a check by a person, not a command", "quote": "and your own My pins looks as it did."},
]

# Taking it out the same day. README.md, "Release: arrange My pins".
ROLLBACK = [
    {"do": "code", "release": "old",
     "quote": "1. Get last week's code (for example `git checkout e434000`, or unpack last week's release in "
              "place),"},
    {"do": "run", "argv": ["bundle", "install"], "quote": "then `bundle install`"},
    {"do": "run", "argv": ["bin/rails", "assets:precompile"], "quote": "and `bin/rails assets:precompile`."},
    {"do": "stop", "signal": STOP, "quote": "2. Stop the running server."},
    {"do": "pass", "why": "steps the guide says not to take",
     "quote": "3. **Do not run `bin/rails db:rollback` and do not restore the backup.**"},
    {"do": "start", "argv": START, "quote": "4. Start the server again"},
    {"do": "run", "argv": CHECK, "quote": "and check `/up` as in step 8 above."},
]

# "**Putting it back in.** Follow "Put in a new version" again."
REUPGRADE = UPGRADE
