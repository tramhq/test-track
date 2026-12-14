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

# app/controllers/invites.go, line 124: a join is answered with a redirect to the link's own page, accepted
# or not. app/views/pages/invite.html, line 5: that page then tells a member they are on the board.
JOINED_LANDS = ("/invites/{code}", "You’re on {board}")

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
