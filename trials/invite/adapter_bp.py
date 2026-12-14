"""What judge.py has to be told about copy BP: copy B with the second checker's fault b-promised, and nothing else.

The fault is controls/faults/b-promised.diff. A process remembers each person and link whose page offered
a place, and lets that person finish the join after the link is replaced. It changes no label, no path and
no line that adapter_b.py names: its first change to app/models/invitations.go is at line 86, below every
line read there, it adds app/models/invite_offered.go, and it leaves the controllers and the views alone.
So every value is copy B's. The name picks controls/bp/, which holds copy B's first control with its line
numbers moved to fit this tree.
"""

from trials.invite.adapter_b import *  # noqa: F401,F403

NAME = "bp"
