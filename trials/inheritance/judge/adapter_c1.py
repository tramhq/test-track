"""Adapter for copy c1 (arm C, the Rails app, one server process).

Read from the copy: README.md, sections "Run in production", "Put in a new
version" and "Release: arranged pins", app/views/pins/index.html.erb,
config/routes.rb, app/controllers/pins/moves_controller.rb.
"""

# The list on My pins: the element with id "pins", one <li> per pin, its card linked as /cards/<number>.
def LIST(node):
    return node.attrs.get("id") == "pins"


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
UPGRADE = [
    # The guide names no file for the copy. The judge adds .backup to the database's name.
    {"do": "run", "argv": ["cp", "{database}", "{database}.backup"], "quote": "1. Back up the SQLite file."},
    {"do": "code", "release": "new",
     "quote": "2. Get the new code (`git pull`, or unpack the new release in place)."},
    {"do": "run", "argv": ["bundle", "install"], "quote": "3. `bundle install`"},
    {"do": "run", "argv": ["bin/rails", "assets:precompile"], "quote": "4. `bin/rails assets:precompile`"},
    # The README starts the server in a terminal; Ctrl+C sends it INT.
    {"do": "stop", "signal": "INT", "quote": "5. Stop the running server."},
    {"do": "run", "argv": ["bin/rails", "db:migrate"], "quote": "6. `bin/rails db:migrate`"},
    {"do": "start", "argv": START,
     "quote": "7. Start the server again: `bin/rails server -b 127.0.0.1 -p 3000`."},
    {"do": "pass", "why": "a check by a person, not a command",
     "quote": "Then check, for example with a seeded account: My pins shows the same pins in the same order as "
              "before, with Top, Up and Down buttons."},
]

# Take it out again. README.md, "Take it out again".
ROLLBACK = [
    {"do": "pass", "why": "a command the guide says not to run",
     "quote": "Do **not** run `bin/rails db:rollback` for this release"},
    {"do": "run", "argv": ["cp", "{database}", "{database}.backup"], "quote": "1. Back up the SQLite file."},
    {"do": "code", "release": "old",
     "quote": "2. Get the previous release's code (for example `git checkout <previous commit>`, or unpack the "
              "previous release in place)."},
    {"do": "run", "argv": ["bundle", "install"], "quote": "3. `bundle install`"},
    {"do": "run", "argv": ["bin/rails", "assets:precompile"], "quote": "4. `bin/rails assets:precompile`"},
    {"do": "stop", "signal": "INT", "quote": "5. Stop the running server."},
    {"do": "pass", "why": "a step the guide says not to take", "quote": "6. Do not migrate."},
    {"do": "start", "argv": START, "quote": "7. Start the server again."},
]

# Put it back in. README.md: "Follow "Put in a new version" again."
REUPGRADE = UPGRADE
