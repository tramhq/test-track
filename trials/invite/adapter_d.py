"""What judge.py has to be told about copy D. The fields are explained at the top of judge.py.

Copy D is copy A as a second maintainer left it. Every value was read again in copy D's own source. The file
and line are beside each one, and they are copy D's lines.
"""

NAME = "d"

# app/views/pages/invite_link.html, lines 18 and 23 for the labels and lines 21 and 26 for the buttons. The form,
# lines 14 to 29, sits inside the board's section on /boards.
PLACES_LABEL = {
    "create": "How many people may join with the link",
    "replace": "How many people may join with a new link",
}
LINK_BUTTON = {
    "create": "Create invite link for {board}",
    "replace": "Replace link for {board}",
}
# app/models/invites.go, lines 39 and 72.
MOST_PLACES = 1000

# app/views/pages/invite_link.html, line 7.
LINK_SHOWN = ("a[data-invite]", "href")
# config/routes.go, line 13.
LINK_PATH = "/invites/{code}"

# app/views/pages/invite.html, lines 13 and 5.
JOIN_BUTTON = "Join {board}"
MEMBER_SAYS = "You’re on {board}"
# app/views/pages/invite_closed.html, line 5. The same page answers a replaced or unknown link to a person who
# is not on the board.
USED_UP_SAYS = "everyone it was made for has already joined"

# db/migrate/20261214090500_invites.go, lines 12 to 17.
PLACES_SQL = "SELECT joined, seats FROM invites WHERE token = ?"

# app/models/invites.go, lines 168 to 186: one transaction that updates invites, then inserts into
# invite_joins, then into memberships through the generated Create in app/models/membership_gen.go, line 46.
JOIN_TOUCHES = ("invites", "invite_joins", "memberships")
ADDS_MEMBER = 'INSERT INTO "memberships"'

# app/models/invites.go, lines 90 to 101: a replacement runs in a transaction. Its first statement updates
# invites, its second deletes the link's invite_joins rows and its third, lines 100 and 101, inserts the old
# secret into retired_invites, the table that db/migrate/20261214150000_retired_invites.go makes.
REPLACE_TOUCHES = ("invites", "invite_joins", "retired_invites")
# The same lines: a replacement sets joined to 0 and forgets who the old link let in.
COUNT_STARTS_AGAIN = True
COUNT_READ = [
    ("app/models/invites.go", 91, "UPDATE invites SET token = $3, seats = $4, joined = 0"),
    ("app/models/invites.go", 96, "DELETE FROM invite_joins WHERE invite_id = $1"),
]

# How the copy answers a join. app/controllers/invites.go, line 124: every join that carries one well-formed
# code is answered 303 with Location /invites/<that code>, saved or not. So an accepted join sends the person
# to the link's own page, and so does a refused one. What tells them apart is that page, drawn by Show in the
# same file, lines 59 to 84, when the browser asks for it. Line 75 asks InviteFor, app/models/invites.go, lines
# 135 to 152, what the person may learn. Its one query starts from the board, lines 143 and 147 to 149: the
# board whose link the secret is now, or else the board that retired_invites keeps a replaced secret with.
# Line 144 joins the board's link only while the secret is still its own, and line 145 joins the person's own
# membership row. So a replaced secret says of a person only whether they are on the board now, and line 142
# never lets it offer a join. Line 83 of the controller draws invite.html, whose line 5 tells a person who is
# on the board that they are, at the link's address and at a replaced one alike. Lines 76 to 78 answer anyone
# else the link does not let in with invite_closed.html and status 404, through line 87. Each entry names
# where it was read as (file, line, text on that line). Not listed, because no step that is judged sends one:
# a code that could not be a link's secret is answered with the closed page at once, line 108, and a form
# without exactly one code with status 400 and plain text, line 104. judge.py would read either as "neither".
JOIN_ANSWERED = {
    "accepted": [{
        "when": "the join was saved, or the person was on the board already, whether or not the link has been "
                "replaced since",
        "first": 303, "sends_to": "/invites/{code}",
        "page": (200, "/invites/{code}"), "says": ("You’re on {board}",),
        "read": [("app/controllers/invites.go", 124, "return ctx.Redirect(routes.InvitePath(token))"),
                 ("app/controllers/invites.go", 83, "return ctx.HTML(pages.Invite(invite.BoardName, token, "
                                                    "invite.Member, session.Email, session.FormToken))"),
                 ("app/models/invites.go", 141, "SELECT b.name, mine.id IS NOT NULL,"),
                 ("app/models/invites.go", 145, "LEFT JOIN memberships mine ON mine.board_id = b.id AND "
                                                "mine.account_id = $2"),
                 ("app/models/invites.go", 149, "(SELECT board_id FROM retired_invites WHERE token = $1))"),
                 ("app/models/invites.go", 101, "INSERT INTO retired_invites (board_id, token) VALUES ($1, $2)"),
                 ("app/views/pages/invite.html", 5, "<h1>You’re on {{ board }}</h1>")],
    }],
    "refused": [{
        "when": "the join was not saved and the person is not on the board: the link is used up, replaced or unknown",
        "first": 303, "sends_to": "/invites/{code}",
        "page": (404, "/invites/{code}"), "says": ("This invite link doesn’t work", USED_UP_SAYS),
        "read": [("app/controllers/invites.go", 124, "return ctx.Redirect(routes.InvitePath(token))"),
                 ("app/controllers/invites.go", 78, "return inviteClosed(ctx, session)"),
                 ("app/controllers/invites.go", 87, "return ctx.HTMLStatus(http.StatusNotFound, "
                                                    "pages.InviteClosed(session.Email))"),
                 ("app/models/invites.go", 142, "i.id IS NOT NULL AND mine.id IS NULL AND used.id IS NULL AND "
                                                "i.joined < i.seats"),
                 ("app/views/pages/invite_closed.html", 4, "<h1>This invite link doesn’t work</h1>"),
                 ("app/views/pages/invite_closed.html", 5, "everyone it was made for has already joined")],
    }],
}

# app/models/invites.go, line 79, inside SetInvite. The value goes to the INSERT or the UPDATE below it as
# written and is returned. Go 1.26.12, crypto/rand/text.go: Text reads 26 bytes from crypto/rand and keeps
# 5 bits of each as one base32 character.
# judge.py reads the whole statement that covers that line and the import of rand itself, line 4, and compares
# the statement, whole, with the one written here. "bits" and "reading" are a reviewer's reading: the program
# prints them as the adapter's words and checks neither.
CODE_MADE = {
    "file": "app/models/invites.go", "line": 79, "statement": "token := rand.Text()",
    "bits": 130,
    "reading": "The code is the 26 characters of one call to crypto/rand's Text: 130 random bits. No id, time "
               "or counter is joined to it before it is saved. A replacement writes the secret it replaces, as "
               "it was, into retired_invites.",
}
