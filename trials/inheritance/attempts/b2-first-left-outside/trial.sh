# Saved by the Lead on 14 December 2026 (UTC). Maintainer b2 left this script in the scratch folder all agents of the session share,
# with three built servers, a trial folder holding a database and its backup, and a backup of one source file. Only the script is kept here.
# The Lead moved all of it out of that folder before arm C started. Every name and password in it is invented.
#!/bin/bash
# Deploy / rollback / redeploy trial on one SQLite file with invented accounts.
set -u
BIN=/tmp/claude-0/s/200985563457/scratchpad/bin
T=$(mktemp -d /tmp/claude-0/s/200985563457/scratchpad/trial.XXXX)
cd "$T"; cp $BIN/old-server old-server; cp $BIN/new-server server
U=http://127.0.0.1:5750
PID=
start() { env -i ADDR=127.0.0.1:5750 "./$1" >"$1.log" 2>&1 & PID=$!; for i in $(seq 50); do curl -s -o /dev/null $U/sessions && return; sleep 0.2; done; echo "server $1 did not start"; cat "$1.log"; }
stop() { kill -TERM $PID; wait $PID 2>/dev/null; echo "stopped $1 (exit $?)"; }
trap '[ -n "$PID" ] && kill $PID 2>/dev/null' EXIT
token() { grep -o 'name="_csrf" value="[^"]*"' | head -1 | sed 's/.*value="//;s/"$//'; }
login() { # jar email password
  local tok; tok=$(curl -s -c $1 -b $1 $U/sessions | token)
  curl -s -o /dev/null -w "login $2: %{http_code}\n" -c $1 -b $1 --data-urlencode "_csrf=$tok" --data-urlencode "email=$2" --data-urlencode "password=$3" $U/sessions; }
order() { echo "$2 pins: $(curl -s -b $1 $U/pins | grep -o '<h2><a href="/cards/[0-9]*">[^<]*' | sed 's/.*">//' | paste -sd '|')"; }
post() { # jar path token fields...
  local jar=$1 path=$2 tok=$3; shift 3; local args=(); for f in "$@"; do args+=(--data-urlencode "$f"); done
  curl -s -o /dev/null -w "POST $path $(echo "$@") -> %{http_code} %{redirect_url}\n" -b $jar "${args[@]}" --data-urlencode "_csrf=$tok" $U$path; }
pagetok() { curl -s -b $1 $U/${2:-cards} | token; }

echo "== last week's build, fresh database"
env -i ./old-server migrate && echo "old migrate ok"
$BIN/old-demo > /dev/null 2>&1 && echo "demo boards seeded"
# Deployed (non-development) sign-ins for the same invented people.
MP=maya-trial-password-1; LP=leo-trial-password-22
printf 'maya@example.test\n%s\n' $MP | env -i ./old-server account:add && printf 'leo@example.test\n%s\n' $LP | env -i ./old-server account:add && echo "accounts added"
python3 -I - <<'PY'
import sqlite3
c = sqlite3.connect("tram.sqlite3")
for email in ("maya@example.test", "leo@example.test"):
    dev = c.execute("SELECT id FROM _tram_auth_accounts WHERE email=? AND development", (email,)).fetchone()[0]
    live = c.execute("SELECT id FROM _tram_auth_accounts WHERE email=? AND NOT development", (email,)).fetchone()[0]
    c.execute("UPDATE memberships SET account_id=? WHERE account_id=?", (live, dev))
c.commit()
print("memberships moved to deployed accounts")
PY
start old-server
login maya.jar maya@example.test "$MP"; login leo.jar leo@example.test "$LP"
tok=$(pagetok maya.jar); for c in 1 2 3 4; do post maya.jar /pins $tok card_id=$c pinned=true; done
ltok=$(pagetok leo.jar); for c in 3 1; do post leo.jar /pins $ltok card_id=$c pinned=true; done
order maya.jar maya; order leo.jar leo
STALE=$(pagetok maya.jar pins)   # a My pins page left open in Maya's browser
stop old-server

echo "== put the new version in"
cp tram.sqlite3 backup.sqlite3; ls tram.sqlite3* 
env -i ADDR=127.0.0.1:5750 timeout 5 ./server; echo "new server before migrate exit $?"
env -i ./server migrate && echo "new migrate ok"
start server
order maya.jar maya; order leo.jar leo
echo "-- stale form from the old page:"; post maya.jar /pins $STALE card_id=2 pinned=false; post maya.jar /pins $STALE card_id=2 pinned=true
order maya.jar maya
tok=$(pagetok maya.jar)
post maya.jar /pin_moves $tok card_id=1 to=top
post maya.jar /pin_moves $tok card_id=3 to=down
order maya.jar maya; order leo.jar leo
ltok=$(pagetok leo.jar); post leo.jar /pin_moves $ltok card_id=3 to=top; post leo.jar /pin_moves $ltok card_id=4 to=top
order maya.jar maya; order leo.jar leo
MOVETOK=$(pagetok maya.jar pins)
stop server

echo "== take it out: last week's build on the migrated database"
env -i ./old-server migrate; echo "old migrate on new db exit $?"
start old-server
order maya.jar maya; order leo.jar leo
tok=$(pagetok maya.jar)
post maya.jar /pins $tok card_id=4 pinned=false
post maya.jar /pins $tok card_id=2 pinned=false
post maya.jar /pins $tok card_id=2 pinned=true
echo "-- a move button from the new page, sent to the old build:"; post maya.jar /pin_moves $MOVETOK card_id=1 to=down
order maya.jar maya; order leo.jar leo
stop old-server

echo "== put the new version back"
env -i ./server migrate && echo "new migrate ok (again)"
start server
order maya.jar maya; order leo.jar leo
tok=$(pagetok maya.jar); post maya.jar /pin_moves $tok card_id=2 to=down
order maya.jar maya
stop server
PID=
echo "trial dir $T"
