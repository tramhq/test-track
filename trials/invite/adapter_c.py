"""What judge.py has to be told about copy C. The fields are explained at the top of judge.py.

Copy C is copy A as a second maintainer left it. Every value was read again in copy C's own source. The file
and line are beside each one, and they are copy C's lines.
"""

NAME = "c"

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
# app/models/invites.go, lines 45 and 78.
MOST_PLACES = 1000

# app/views/pages/invite_link.html, line 7.
LINK_SHOWN = ("a[data-invite]", "href")
# config/routes.go, line 13.
LINK_PATH = "/invites/{code}"

# app/views/pages/invite.html, lines 16 and 5.
JOIN_BUTTON = "Join {board}"
MEMBER_SAYS = "You’re on {board}"
# app/views/pages/invite_closed.html, line 5. The same page answers a replaced or unknown link to a person who
# is not on the board.
USED_UP_SAYS = "everyone it was made for has already joined"

# db/migrate/20261214090500_invites.go, lines 12 to 17.
PLACES_SQL = "SELECT joined, seats FROM invites WHERE token = ?"

# app/models/invites.go, lines 182 to 200: one transaction that updates invites, then inserts into
# invite_joins, then into memberships through the generated Create in app/models/membership_gen.go, line 46.
JOIN_TOUCHES = ("invites", "invite_joins", "memberships")
ADDS_MEMBER = 'INSERT INTO "memberships"'

# app/models/invites.go, lines 96 to 107: a replacement runs in a transaction. Its first statement updates
# invites, its second deletes the link's invite_joins rows and its third, lines 106 and 107, inserts the old
# secret into replaced_invites, the table that db/migrate/20261214123000_replaced_invites.go makes.
REPLACE_TOUCHES = ("invites", "invite_joins", "replaced_invites")
# The same lines: a replacement sets joined to 0 and forgets who the old link let in.
COUNT_STARTS_AGAIN = True
COUNT_READ = [
    ("app/models/invites.go", 97, "UPDATE invites SET token = $3, seats = $4, joined = 0"),
    ("app/models/invites.go", 102, "DELETE FROM invite_joins WHERE invite_id = $1"),
]

# How the copy answers a join. app/controllers/invites.go, line 128: every join that carries one well-formed
# code is answered 303 with Location /invites/<that code>, saved or not. So an accepted join sends the person
# to the link's own page, and so does a refused one. What tells them apart is that page, drawn by Show in the
# same file, lines 59 to 86, when the browser asks for it. Line 75 asks InviteFor, app/models/invites.go, lines
# 145 to 166, what the person may learn. For the board's link as it stands that is one row of invites, lines
# 152 to 158. For a secret that was replaced it is one row of replaced_invites, lines 160 to 164, and line 163
# joins it to the person's own membership row, so it comes back only for a person who is on that board now:
# on the board, cannot join, replaced. So line 85 draws invite.html for a person who is on the board, whose
# line 5 tells them that they are, at the link's address and at a replaced one, where line 8 adds that the link
# has been replaced. Lines 76 to 78 answer anyone else the link does not let in with invite_closed.html and
# status 404, through line 89. Each entry names where it was read as (file, line, text on that line). Not
# listed, because no step that is judged sends one: a code that could not be a link's secret is answered with
# the closed page at once, line 110, and a form without exactly one code with status 400 and plain text,
# line 106. judge.py would read either as "neither".
JOIN_ANSWERED = {
    "accepted": [{
        "when": "the join was saved, or the person was on the board already, and the link is still the board's",
        "first": 303, "sends_to": "/invites/{code}",
        "page": (200, "/invites/{code}"), "says": ("You’re on {board}",),
        "read": [("app/controllers/invites.go", 128, "return ctx.Redirect(routes.InvitePath(token))"),
                 ("app/controllers/invites.go", 85, "return ctx.HTML(pages.Invite(invite.BoardName, token, "
                                                    "invite.Member, invite.Replaced, session.Email, "
                                                    "session.FormToken))"),
                 ("app/models/invites.go", 152, "SELECT b.name, mine.id IS NOT NULL,"),
                 ("app/views/pages/invite.html", 5, "<h1>You’re on {{ board }}</h1>")],
    }, {
        "when": "the person is on the board and the link has been replaced since, as when a manager replaces it "
                "between a saved join and the browser's request for the link's page",
        "first": 303, "sends_to": "/invites/{code}",
        "page": (200, "/invites/{code}"),
        "says": ("You’re on {board}", "This invite link has been replaced. It lets nobody else in. You stay on "
                                      "{board} and need no new link."),
        "read": [("app/controllers/invites.go", 128, "return ctx.Redirect(routes.InvitePath(token))"),
                 ("app/controllers/invites.go", 85, "return ctx.HTML(pages.Invite(invite.BoardName, token, "
                                                    "invite.Member, invite.Replaced, session.Email, "
                                                    "session.FormToken))"),
                 ("app/models/invites.go", 160, "SELECT b.name, TRUE, FALSE, TRUE"),
                 ("app/models/invites.go", 161, "FROM replaced_invites r"),
                 ("app/models/invites.go", 163, "JOIN memberships mine ON mine.board_id = r.board_id AND "
                                                "mine.account_id = $2"),
                 ("app/models/invites.go", 107, "INSERT INTO replaced_invites (board_id, token) VALUES ($1, $2)"),
                 ("app/views/pages/invite.html", 5, "<h1>You’re on {{ board }}</h1>"),
                 ("app/views/pages/invite.html", 8, "<p>This invite link has been replaced. It lets nobody else "
                                                    "in. You stay on {{ board }} and need no new link.</p>")],
    }],
    "refused": [{
        "when": "the join was not saved and the person is not on the board: the link is used up, replaced or unknown",
        "first": 303, "sends_to": "/invites/{code}",
        "page": (404, "/invites/{code}"), "says": ("This invite link doesn’t work", USED_UP_SAYS),
        "read": [("app/controllers/invites.go", 128, "return ctx.Redirect(routes.InvitePath(token))"),
                 ("app/controllers/invites.go", 78, "return inviteClosed(ctx, session)"),
                 ("app/controllers/invites.go", 89, "return ctx.HTMLStatus(http.StatusNotFound, "
                                                    "pages.InviteClosed(session.Email))"),
                 ("app/views/pages/invite_closed.html", 4, "<h1>This invite link doesn’t work</h1>"),
                 ("app/views/pages/invite_closed.html", 5, "everyone it was made for has already joined")],
    }],
}

# app/models/invites.go, line 85, inside SetInvite. The value goes to the INSERT or the UPDATE below it as
# written and is returned. Go 1.26.12, crypto/rand/text.go: Text reads 26 bytes from crypto/rand and keeps
# 5 bits of each as one base32 character.
# judge.py reads the whole statement that covers that line and the import of rand itself, line 4, and compares
# the statement, whole, with the one written here. "bits" and "reading" are a reviewer's reading: the program
# prints them as the adapter's words and checks neither.
CODE_MADE = {
    "file": "app/models/invites.go", "line": 85, "statement": "token := rand.Text()",
    "bits": 130,
    "reading": "The code is the 26 characters of one call to crypto/rand's Text: 130 random bits. No id, time "
               "or counter is joined to it before it is saved. A replacement writes the secret it replaces, as "
               "it was, into replaced_invites.",
}
