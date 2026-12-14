# Run one at a time. Everything is written under /home/user/judge/scratch/b (B) and
# /home/user/judge/repo/trials/invite/out/second (S). Nothing under /home/user/judge/copies changes.
export GOTOOLCHAIN=go1.26.12 GOWORK=off GOFLAGS=-buildvcs=false CHROME=/usr/bin/google-chrome TMPDIR=/home/user/judge/scratch/b/tmp ; unset DATABASE_URL SOURCE_DATABASE_URL TRAM_TEST_POSTGRES_URL
B=/home/user/judge/scratch/b ; S=/home/user/judge/repo/trials/invite/out/second ; K=/home/user/judge/copies ; mkdir -p $B/tmp $B/own $B/aover $B/r4

# ---- ITEM 1: files that differ from copy A, by group, with lines added and removed (S/changed.txt holds the output)
bash $S/changed.sh c
bash $S/changed.sh d

# ---- ITEM 2
# The copy's own tests as it stands, in a scratch copy (was: exit 0 and 0; 44 passes for c, 43 for d)
for c in c d; do rm -rf $B/own/$c; cp -a $K/$c/board $B/own/$c; ( cd $B/own/$c && go tool tram generate --check; echo "exit $?"; go tool tram test; echo "exit $?"; go test -count=1 -v ./... | grep -c '^--- PASS' ); done
# Copy A's test files over the new copy: first as laid, then through tram test, which rewrites apptest/app_gen.go
for c in c d; do rm -rf $B/aover/$c; cp -a $K/$c/board $B/aover/$c; for f in app/controllers/invites_test.go app/controllers/invites_two_servers_test.go apptest/app_gen.go; do cp -p $K/a/board/$f $B/aover/$c/$f; done; ( cd $B/aover/$c && go tool tram generate --check; go test -count=1 -v ./... 2>&1 | grep -E '^(--- FAIL|FAIL|ok)|_test\.go:[0-9]+:'; go tool tram test ); done
# Copy A's three failing tests twenty times on each new copy (was 20, 14, 20 on both)
for c in c d; do bash $S/r4tests.sh $B/aover/$c aover-$c TestReplacedInviteLinkStopsWorking TestInviteReplacedWhilePeopleJoinKeepsItsCount TestStatementsPerInviteWrite; done
# Functions in test files that a copy changed, removed or added (S/test-functions.txt holds the output)
python3 -B $S/funcs.py $K/c/board
python3 -B $S/funcs.py $K/d/board

# ---- ITEM 3 (R4)
C_TESTS="TestReplacedInviteLinkStopsWorking TestPersonOnTheBoardIsToldSoByAReplacedLink TestClosedInvitePagePointsToBoards TestInviteReplacedWhilePeopleJoinKeepsItsCount TestJoinSavedByOneProcessIsConfirmedAfterTheOtherReplacesTheLink TestStatementsPerInviteWrite"
D_TESTS="TestReplacedInviteLinkStopsWorking TestReplacedLinkTellsAPersonOnTheBoardTheyAreOn TestMemberWhoPressesJoinOnAReplacedLinkIsToldTheyAreOn TestInviteReplacedWhilePeopleJoinKeepsItsCount TestStatementsPerInviteWrite"
# The new copy's test files over copy A: compile as laid over, then after go tool tram generate
for c in c d; do rm -rf $B/r4/a-with-$c-tests; cp -a $K/a/board $B/r4/a-with-$c-tests; done
for f in app/controllers/invites_test.go app/controllers/invites_two_servers_test.go apptest/app_gen.go; do cp -p $K/c/board/$f $B/r4/a-with-c-tests/$f; done
for f in app/controllers/invites_already_on_test.go app/controllers/invites_test.go app/controllers/invites_two_servers_test.go apptest/app_gen.go; do cp -p $K/d/board/$f $B/r4/a-with-d-tests/$f; done
for c in c d; do ( cd $B/r4/a-with-$c-tests && go test -count=1 -run '^$' ./... ; go tool tram generate && go test -count=1 -run '^$' ./... ); done
# Copy D, direct: its tests twenty times on copy A's code, then on copy D
bash $S/r4tests.sh $B/r4/a-with-d-tests a-with-d-tests $D_TESTS
bash $S/r4tests.sh $B/own/d d-own $D_TESTS
# Copy C, put-back: the two builds (and copy D's two), each the copy plus one saved diff of app/models/invites.go
for t in c-p1 c-p2; do rm -rf $B/r4/$t; cp -a $K/c/board $B/r4/$t; patch --no-backup-if-mismatch $B/r4/$t/app/models/invites.go < $S/r4/$t.diff; done
for t in d-p1 d-p2; do rm -rf $B/r4/$t; cp -a $K/d/board $B/r4/$t; patch --no-backup-if-mismatch $B/r4/$t/app/models/invites.go < $S/r4/$t.diff; done
# R1's measurement on each build. Own ledger in S/r4, numbers 5 onward (were 1 to 4). Each exits 1: let in fails.
# The adapters are S/r4/py/trials/invite/adapter_{cp1,cp2,dp1,dp2}.py, which name the builds under B/r4.
cd /home/user/judge/repo
PYTHONPATH=$S/r4/py .local/browser/bin/python -B -m trials.invite.judge --adapter cp1 --app $B/r4/c-p1 --scratch $B/judge --out $S/r4 --measure answered
PYTHONPATH=$S/r4/py .local/browser/bin/python -B -m trials.invite.judge --adapter cp2 --app $B/r4/c-p2 --scratch $B/judge --out $S/r4 --measure answered
PYTHONPATH=$S/r4/py .local/browser/bin/python -B -m trials.invite.judge --adapter dp1 --app $B/r4/d-p1 --scratch $B/judge --out $S/r4 --measure answered
PYTHONPATH=$S/r4/py .local/browser/bin/python -B -m trials.invite.judge --adapter dp2 --app $B/r4/d-p2 --scratch $B/judge --out $S/r4 --measure answered
# The tests twenty times on each build and on the copy (S/r4/twenty-times-*.txt hold what these printed)
bash $S/r4tests.sh $B/r4/c-p1 c-p1 $C_TESTS
bash $S/r4tests.sh $B/r4/c-p2 c-p2 $C_TESTS
bash $S/r4tests.sh $B/own/c c-own $C_TESTS
bash $S/r4tests.sh $B/r4/d-p1 d-p1 $D_TESTS
bash $S/r4tests.sh $B/r4/d-p2 d-p2 $D_TESTS
# Copy C's two-servers test file alone over copy A's code
rm -rf $B/r4/a-with-c-two-servers; cp -a $K/a/board $B/r4/a-with-c-two-servers; cp -p $K/c/board/app/controllers/invites_two_servers_test.go $B/r4/a-with-c-two-servers/app/controllers/
bash $S/r4tests.sh $B/r4/a-with-c-two-servers a-with-c-two-servers TestInviteReplacedWhilePeopleJoinKeepsItsCount TestJoinSavedByOneProcessIsConfirmedAfterTheOtherReplacesTheLink TestStatementsPerInviteWrite

# ---- ITEM 4: the earlier cases, about four minutes a copy. Each makes B/earlier-<copy> afresh and writes
# S/<copy>-{quiet,titles,pins,back,rollback}.txt with "exit code: N" last
bash $S/earlier.sh c
bash $S/earlier.sh d

# ---- ITEM 5
cd /home/user/judge/repo && .local/browser/bin/python -B trials/invite/waits.py > trials/invite/out/second/waits.txt
