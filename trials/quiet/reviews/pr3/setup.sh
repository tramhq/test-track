#!/bin/bash
# Make scratch copies of board/ at the branch head, each with one fix undone.
set -euo pipefail
S=/home/user/review/pr3-scratch
M=$S/mut
copy() {
  rm -rf "$M/$1"
  mkdir -p "$M/$1"
  git -C "$S/work" archive "${2:-HEAD}" board | tar -x -C "$M/$1"
}
py() { python3 - "$@"; }

# F2a: reset the starting point on every new stream.
copy f2a
py "$M/f2a/board/app/controllers/pin_relay.go" <<'EOF'
import sys
p = sys.argv[1]; s = open(p).read()
old = "\tif r.streams == 0 {\n\t\tseen, err := models.LastPinSignal(ctx)"
assert s.count(old) == 1
open(p, "w").write(s.replace(old, "\tif true {\n\t\tseen, err := models.LastPinSignal(ctx)"))
EOF

# F2b: never reset the starting point.
copy f2b
py "$M/f2b/board/app/controllers/pin_relay.go" <<'EOF'
import sys
p = sys.argv[1]; s = open(p).read()
old = "\tif r.streams == 0 {\n\t\tseen, err := models.LastPinSignal(ctx)"
assert s.count(old) == 1
open(p, "w").write(s.replace(old, "\tif false {\n\t\tseen, err := models.LastPinSignal(ctx)"))
EOF

# F2c: the stream that takes over waits a period before its first read.
copy f2c
py "$M/f2c/board/app/controllers/pin_relay.go" <<'EOF'
import sys
p = sys.argv[1]; s = open(p).read()
old = "\tfailing := false\n\tfor {\n"
assert s.count(old) == 1
new = "\tfailing := false\n\tselect {\n\tcase <-period.C:\n\tcase <-reading.Done():\n\t\treturn\n\t}\n\tfor {\n"
open(p, "w").write(s.replace(old, new))
EOF

# F3a: ended() returns the error again (plain check, handshake, join).
copy f3a
py "$M/f3a/board/app/controllers/personal_pins.go" <<'EOF'
import sys
p = sys.argv[1]; s = open(p).read()
old = "\tif ctx.Err() != nil {\n\t\treturn nil\n\t}\n\treturn err\n}"
assert s.count(old) == 1
open(p, "w").write(s.replace(old, "\treturn err\n}"))
EOF

# F3b: watchPins returns the stream's error as before the fix.
copy f3b
py "$M/f3b/board/app/controllers/pin_signals.go" <<'EOF'
import sys
p = sys.argv[1]; s = open(p).read()
a = s.index("\tswitch {\n\tcase failed != nil:")
b = s.index("\treturn err\n}\n", a)
s = s[:a] + "\t_ = failed\n\tif errors.Is(err, errSessionEnded) {\n\t\treturn nil\n\t}\n" + s[b:]
open(p, "w").write(s)
EOF

# F3c: pass() logs a read cut short by a cancelled request context again.
copy f3c
py "$M/f3c/board/app/controllers/pin_relay.go" <<'EOF'
import sys
p = sys.argv[1]; s = open(p).read()
old = "if reading.Err() != nil || ctx.Err() != nil {"
assert s.count(old) == 1
open(p, "w").write(s.replace(old, "if reading.Err() != nil {"))
EOF

# F3all: the three together.
copy f3all
cp "$M/f3a/board/app/controllers/personal_pins.go" "$M/f3all/board/app/controllers/personal_pins.go"
cp "$M/f3b/board/app/controllers/pin_signals.go" "$M/f3all/board/app/controllers/pin_signals.go"
cp "$M/f3c/board/app/controllers/pin_relay.go" "$M/f3all/board/app/controllers/pin_relay.go"

# F4: no fallback when the signal save fails.
copy f4
py "$M/f4/board/app/controllers/pin_signals.go" <<'EOF'
import sys
p = sys.argv[1]; s = open(p).read()
old = "\t\taccounts, err = models.CardPinAccounts(ctx, cardID, from, to)\n"
assert s.count(old) == 1
open(p, "w").write(s.replace(old, ""))
EOF

# F5: never look back.
copy f5
py "$M/f5/board/app/controllers/pin_relay.go" <<'EOF'
import sys
p = sys.argv[1]; s = open(p).read()
old = "\tif len(signals) == 0 {\n\t\treturn r.lookBack(ctx, seen)\n\t}\n"
assert s.count(old) == 1
open(p, "w").write(s.replace(old, "\tif len(signals) == 0 {\n\t\treturn nil\n\t}\n"))
EOF

# own: the branch head unchanged, for the reviewer's own extra tests.
copy own
echo made: $(ls "$M")
