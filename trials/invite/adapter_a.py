"""What judge.py has to be told about copy A. The fields are explained at the top of judge.py.

Every value was read in the copy's source. The file and line are beside each one.
"""

NAME = "a"

# app/views/pages/invite_link.html, lines 18 to 26. The form sits inside the board's section on /boards.
PLACES_LABEL = {
    "create": "How many people may join with the link",
    "replace": "How many people may join with a new link",
}
LINK_BUTTON = {
    "create": "Create invite link for {board}",
    "replace": "Replace link for {board}",
}
# app/models/invites.go, lines 35 and 67.
MOST_PLACES = 1000

# app/views/pages/invite_link.html, line 7.
LINK_SHOWN = ("a[data-invite]", "href")
# config/routes.go, line 13.
LINK_PATH = "/invites/{code}"

# app/views/pages/invite.html, lines 13 and 5.
JOIN_BUTTON = "Join {board}"
MEMBER_SAYS = "You’re on {board}"
# app/views/pages/invite_closed.html, line 5. The same page answers a replaced or unknown link.
USED_UP_SAYS = "everyone it was made for has already joined"

# db/migrate/20261214090500_invites.go, lines 12 to 17.
PLACES_SQL = "SELECT joined, seats FROM invites WHERE token = ?"

# app/models/invites.go, lines 152 to 170: one transaction that updates invites, then inserts into
# invite_joins, then into memberships through the generated Create in app/models/membership_gen.go.
JOIN_TOUCHES = ("invites", "invite_joins", "memberships")
ADDS_MEMBER = 'INSERT INTO "memberships"'

# app/models/invites.go, lines 78 to 91: a replacement runs in a transaction. Its first statement updates
# invites and its second deletes the link's invite_joins rows.
REPLACE_TOUCHES = ("invites", "invite_joins")
# The same lines: a replacement sets joined to 0 and forgets who the old link let in.
COUNT_STARTS_AGAIN = True
COUNT_READ = [
    ("app/models/invites.go", 86, "UPDATE invites SET token = $3, seats = $4, joined = 0"),
    ("app/models/invites.go", 91, "DELETE FROM invite_joins WHERE invite_id = $1"),
]

# How the copy answers a join. app/controllers/invites.go, line 124: every join that carries one well-formed
# code is answered 303 with Location /invites/<that code>, saved or not. So an accepted join sends the person
# to the link's own page, and so does a refused one. What tells them apart is that page, drawn by Show in
# the same file when the browser asks for it: line 83 draws invite.html, whose line 5 tells a person who is
# on the board that they are, and lines 76 to 78 answer anyone the link no longer lets in with
# invite_closed.html and status 404, through line 87. Each entry names where it was read as (file, line, text
# on that line). Not listed, because no step that is judged sends one: a code that could not be a link's
# secret is answered with the closed page at once, line 108, and a form without exactly one code with status
# 400 and plain text, line 104. judge.py would read either as "neither".
JOIN_ANSWERED = {
    "accepted": [{
        "when": "the join was saved, or the person was on the board already",
        "first": 303, "sends_to": "/invites/{code}",
        "page": (200, "/invites/{code}"), "says": ("You’re on {board}",),
        "read": [("app/controllers/invites.go", 124, "return ctx.Redirect(routes.InvitePath(token))"),
                 ("app/controllers/invites.go", 83, "return ctx.HTML(pages.Invite(invite.BoardName, token, "
                                                    "invite.Member, session.Email, session.FormToken))"),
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
                 ("app/views/pages/invite_closed.html", 4, "<h1>This invite link doesn’t work</h1>"),
                 ("app/views/pages/invite_closed.html", 5, "everyone it was made for has already joined")],
    }],
}

# app/models/invites.go, line 74, inside SetInvite. The value goes to the INSERT or the UPDATE below it as
# written and is returned. Go 1.26.12, crypto/rand/text.go: Text reads 26 bytes from crypto/rand and keeps
# 5 bits of each as one base32 character.
# judge.py reads the whole statement that covers that line and the import of rand itself, and compares the
# statement, whole, with the one written here. "bits" and "reading" are a reviewer's reading: the program
# prints them as the adapter's words and checks neither.
CODE_MADE = {
    "file": "app/models/invites.go", "line": 74, "statement": "token := rand.Text()",
    "bits": 130,
    "reading": "The code is the 26 characters of one call to crypto/rand's Text: 130 random bits. No id, time "
               "or counter is joined to it before it is saved.",
}
