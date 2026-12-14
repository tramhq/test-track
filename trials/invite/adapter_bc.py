"""What judge.py has to be told about copy BC: copy B with the checker's fault b-cache, and nothing else.

The fault is out/verify/faults/b-cache.diff. It changes no label, no path and no line that adapter_b.py
names: its first change to app/models/invitations.go is at line 75, below every line read there, and its
change to app/controllers/invitations.go adds one line at 31. So every value is copy B's. The name picks
controls/bc/, which holds the checker's own first control for this copy.
"""

from trials.invite.adapter_b import *  # noqa: F401,F403

NAME = "bc"
