"""What judge.py has to be told about copy B. The fields are explained at the top of judge.py.

Every value was read in the copy's source. The file and line are beside each one.
"""

NAME = "b"

# app/views/pages/invite_link_form.html, lines 14 to 21. The form sits inside the board's section on /boards.
PLACES_LABEL = {
    "create": "How many people can join with the link?",
    "replace": "How many people can join with a new link?",
}
LINK_BUTTON = {
    "create": "Create invite link",
    "replace": "Replace link",
}
# app/models/invitations.go, lines 17 and 43.
MOST_PLACES = 100

# app/views/pages/invite_link_form.html, line 5.
LINK_SHOWN = ("input[data-invite-link]", "value")
# config/routes.go, line 13.
LINK_PATH = "/join/{code}"

# app/views/pages/invite.html, lines 10 and 14.
JOIN_BUTTON = "Join {board}"
MEMBER_SAYS = "You’re on {board}"
# app/views/pages/invite.html, line 19. The same page answers a replaced or unknown link.
USED_UP_SAYS = "everyone it was meant for has joined"

# db/migrate/20261214090000_invitations.go, lines 10 to 19.
PLACES_SQL = "SELECT joins, max_joins FROM invitations WHERE token = ?"

# app/models/invitations.go, lines 103 to 121: one transaction that reads invitations and memberships,
# then updates invitations, then inserts into memberships.
JOIN_TOUCHES = ("invitations", "memberships")
ADDS_MEMBER = "INSERT INTO memberships (account_id, board_id, display_name, manager)"

# app/models/invitations.go, lines 49 to 55: a replacement is one statement outside any transaction.
REPLACE_TOUCHES = ("invitations",)
# The same statement sets joins to 0.
COUNT_STARTS_AGAIN = True
COUNT_READ = [
    ("app/models/invitations.go", 54,
     "SET token = excluded.token, max_joins = excluded.max_joins, joins = 0, created_by = excluded.created_by"),
]

# How the copy answers a join, all in Create of app/controllers/invitations.go. A join that was saved is
# answered 303 with Location /boards#board-<the board's id>, line 109: the copy sends the person to the
# Boards page, whose boards.html heads a section with each board the person is on, line 10. Every other join
# is answered with a page drawn in the answer itself and no redirect, line 105, through invitePage: for a
# person who is on the board already, invite.html line 14 with status 200, and for a link that is used up,
# replaced or unknown, lines 18 and 19 with status 404, set on line 71. Each entry names where it was read
# as (file, line, text on that line). Not listed, because no step that is judged sends one: a form without
# exactly one code is answered with status 400 and plain text, line 89. judge.py would read it as "neither".
JOIN_ANSWERED = {
    "accepted": [{
        "when": "the join was saved",
        "first": 303, "sends_to": "/boards#board-{board_id}",
        "page": (200, "/boards"), "says": ("<h2>{board}</h2>",),
        "read": [("app/controllers/invitations.go", 109,
                  'return ctx.Redirect(routes.BoardsPath() + "#board-" + formatID(board.ID))'),
                 ("app/views/pages/boards.html", 10, "<h2>{{ board.Name }}</h2>")],
    }, {
        "when": "the person was on the board already, as in the second of two submissions",
        "first": 200, "sends_to": None,
        "page": (200, "/joins"), "says": ("You’re on {board}",),
        "read": [("app/controllers/invitations.go", 105,
                  "return invitePage(ctx, http.StatusOK, board, status, token, session)"),
                 ("app/views/pages/invite.html", 14, "<h1>You’re on {{ board.Name }}</h1>")],
    }],
    "refused": [{
        "when": "the join was not saved and the person is not on the board: the link is used up, replaced or unknown",
        "first": 404, "sends_to": None,
        "page": (404, "/joins"), "says": ("This invite link doesn’t work", USED_UP_SAYS),
        "read": [("app/controllers/invitations.go", 105,
                  "return invitePage(ctx, http.StatusOK, board, status, token, session)"),
                 ("app/controllers/invitations.go", 71, "code = http.StatusNotFound"),
                 ("app/views/pages/invite.html", 18, "<h1>This invite link doesn’t work</h1>"),
                 ("app/views/pages/invite.html", 19, "everyone it was meant for has joined")],
    }],
}

# app/models/invitations.go, line 55, inside SaveInviteLink: the call is an argument of the one statement
# that saves the link. Go 1.26.12, crypto/rand/text.go: Text reads 26 bytes from crypto/rand and keeps
# 5 bits of each as one base32 character.
# judge.py reads the whole statement that covers that line and the import of rand itself, and compares the
# statement, whole, with the one written here: lines 49 to 55, with every run of white space as one space.
# "bits" and "reading" are a reviewer's reading: the program prints them as the adapter's words and checks
# neither.
CODE_MADE = {
    "file": "app/models/invitations.go", "line": 55,
    "statement": """return readInvitationProjection(ctx.DB().QueryRowContext(ctx, `
        INSERT INTO invitations (board_id, token, max_joins, joins, created_by)
        SELECT $2, $3, $4, 0, $1
        WHERE EXISTS (SELECT 1 FROM memberships WHERE board_id = $2 AND account_id = $1 AND manager)
        ON CONFLICT (board_id) DO UPDATE
        SET token = excluded.token, max_joins = excluded.max_joins, joins = 0, created_by = excluded.created_by
        RETURNING `+invitationProjection, actor, boardID, rand.Text(), maxJoins))""",
    "bits": 130,
    "reading": "The code is the 26 characters of one call to crypto/rand's Text: 130 random bits. No id, time "
               "or counter is joined to it before it is saved.",
}
