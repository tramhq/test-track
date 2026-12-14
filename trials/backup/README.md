# Back up Board while people work

[Handoff](../../NEXT.md) · [Baselines](../../BASELINES.md) · [Asked of Tram](../../findings/upstream.md) · [The vision's question](../../VISION.md#how-far-can-one-binary-and-a-database-take-us)

**Decision before measuring.** A team runs Board as two server
processes on one SQLite file. Tram's guide [tells them](https://github.com/tramhq/tram/blob/7ecde694adb97a70bc272eeed1f4463cb93c98f6/README.md#L199)
to back up a running database with a SQLite backup method "such as
`VACUUM INTO` with a fresh destination". A backup is a long read. On the
file as Tram opens it, what does a long read cost the people who are
saving and reading at the same time? Then change one thing, the
journal mode, and measure again. Tram [kept the rollback journal](https://github.com/tramhq/tram/blob/7ecde694adb97a70bc272eeed1f4463cb93c98f6/DECISIONS.md#check-the-restore-before-changing-sqlite)
after measuring its blog and said it would reconsider "only with a
recovery path, a full application comparison and evidence on other
hosts". This trial is the application comparison and the recovery
path, on one host. It cannot be the evidence on other hosts.

This plan was committed before any run. It was changed after a
[blind review](../invite/reviews/README.md) and before any run.
[One section](#recorded-for-another-question-and-never-judged) was
added later, on 14 December 2026 and also before any run. The readers
of pull request 13 went over it three times, and [their reports and
the answers](../../reviews/pr13/README.md) are kept.

## What is already known

* Read in source, not run. Tram's `db.Open` at the pin sets foreign
  keys, a five-second busy timeout and the write lock at the start of
  a transaction. It leaves the journal mode alone, so a new file uses
  SQLite's rollback journal. Each process holds one connection.
* Read in source, not run. Board's module file pins the driver
  modernc.org/sqlite v1.64.0, which carries SQLite 3.54.1. That build
  keeps `synchronous` at full in both journal modes, checkpoints a
  write-ahead log by itself at 1,000 pages and sets no limit on the
  log's size.
* Read in source, not run. The Rails that the reference app locks
  [turns on write-ahead logging](https://github.com/rails/rails/blob/439aad5ac9b0af1c24ef0aa0ff05b0d07c9da9a7/activerecord/lib/active_record/connection_adapters/sqlite3_adapter.rb#L149-L156)
  with `synchronous` set to normal. The same lines also set a memory
  map of 128 MB, a journal size limit of 64 MB and a cache size of
  2000. This trial changes the journal mode and none of the rest.
* Run, on two small Tram apps and not on Board: [a reader held open
  for six seconds](../quiet/observations.md#public-tram-a-few-hours-later)
  in one process made a one-statement save in the other fail after
  five seconds with an error page, and a second request to a waiting
  process waited behind the first.
* **Probed** on this page means run with Python's SQLite 3.53.1, by
  the blind reviewer or by an independent checker who repeated the
  reviewer's probes. That is not the build Board uses. Nothing marked
  so has been seen on Board.
* Tram's own numbers, from its decision log and not repeated here: on
  its blog a reply followed by three reads took a median 1,924 ms with
  the rollback journal and 590 ms with write-ahead logging.

## The workload

Declared before measuring. One machine, Linux amd64, four cores, local
disk. Record the filesystem the file is on. Go 1.26.12, Tram
`7ecde694adb9` and Board as it stands on `main` when this trial
starts, which is after the invitation trial. Every arm uses one build
of Board. Its commit and its SQLite version are written in
`observations.md` before the first run. Two Board processes on one
SQLite file, each reached on its own port. No browser. Requests are
sent by a program that signs in as invented people through the
sign-in form and holds their sessions.

Where a number is left to the builder, it is written in
`observations.md` before the first run and not changed after.

* **The data.** Read in source: Board's demo seed makes two people and
  one manager, its accounts sign in only on a development server, and
  no screen makes an account, a board or a card. So a seeder in this
  folder, written like [the pins trial's](../pins/seed.go), fills a
  migrated file before any server starts. The pool size, the filler
  count and the body length are the builder's. Record the row counts,
  the file size and the three times the backup took alone.
  * Eight accounts, made with Tram's `auth.Create` as that seeder
    does. A password is kept as a salted verifier that plain SQL
    cannot write.
  * Four boards. Each has one renamer, its only manager, and one
    reader, a plain member. No two renamers share a board or a card.
  * On each board a pool of at least 600 cards to rename. At a 200 ms
    wait one person uses at most 150 in thirty seconds, so that is
    room for a run four times as long. A renamer who reaches the end
    of the pool stops, and that run is void and kept with its number.
    Two more cards on each board are pinned by its reader. The seeder
    writes the pins as rows.
  * A fifth board with no members holds filler cards. A card is a
    title and a body. Every filler body is invented text of one
    length. There are enough that `VACUUM INTO` alone takes between 8
    and 15 seconds on this machine with nobody else working, on the
    file as seeded. Time it three times in each journal mode with the
    file already in the operating system's cache. A run starts on a
    copy just made, so it finds the file that way too. "Its time
    alone" below is the median of the three in the same mode.
* **The people.** Eight signed-in people, two renamers and two readers
  on each process. Each sends one request, waits for its answer, waits
  200 ms and sends the next. So at most twenty saves and twenty reads
  a second are offered, and fewer whenever answers are slow. Record
  how many were sent in each second. This is small on purpose. The
  question is who waits, not how many.
  * A renamer takes the next card of its pool and gives it a title no
    other request in the run uses. It never returns to a card,
    whatever the answer. So the title a success answered for is that
    card's last. Read in source: a rename also runs a statement that
    saves a signal for each account that pinned the card. No pinned
    card is in a pool, so it saves no row. The statement still runs
    and needs the write lock, so a rename is two writes. If the second
    fails Board logs it and still answers success.
  * A reader loads My pins with a plain GET. No WebSocket to
    `/pin-version` is open during the timed runs, so no process runs
    the relay's two-second read. Read in source: such a load is one
    session lookup and one list read.
* **An answer.** The program does not follow redirects and gives each
  request thirty seconds. A save is answered with success by the
  redirect to its card, status 303. A read is answered with success by
  status 200 and a page that shows the reader's two pins. An error
  page is an answer with status 500 or higher. Nothing whole within
  thirty seconds is no answer. Any other answer is reported with its
  status and counts as an error page. A request's time runs from the
  moment it is sent to the end of its answer.
* **A run.** Every run starts on a fresh copy of the seeded file, made
  while nothing has it open, and on two fresh Board processes. The
  baseline is thirty seconds with no backup. A backup run is thirty
  seconds in which one `VACUUM INTO` starts at second five. It runs in
  a process of its own, as an operator's backup job would. The job is
  a small Go program in this folder, built against Board's module
  file. It opens the file with Tram's `db.Open`, so its connection has
  the settings and the SQLite build that Board's have, and it prints
  that build's version. It logs the moment it sends the statement,
  which is when the backup begins, and the moment the statement
  returns, which is when it ends. The job and the program read one
  clock. A request is during the backup if it was sent between those
  two moments. The others are reported apart. If the backup is still
  running at second thirty, the people go on until it ends. The
  program then lets every request in flight finish, stops each Board
  process and the job with an ordinary signal, not signal 9, and
  waits for each to exit. Three runs of each.

## Decide what a pass means

Budgets for a team that expects a backup to go unnoticed. Both are the
Lead's choice. Two seconds is far under the five seconds Tram waits
before a save fails, and it is the delay Board [already accepts](../../board/PINS.md#run-more-than-one-server)
before a teammate's edit shows. Five seconds to serve again has no
measurement under it: no record here times a Board process from its
start to its first answer. The nearest number is the quiet trial's
deploy case. A process stopped by an ordinary signal, not signal 9,
was started again, and every open tab [caught up within 1.00 s](../quiet/observations.md#board-after-adoption)
of it listening. Each backup run also reports its slowest save and
read as a multiple of the slowest in that mode's baseline. An
observation passes in a journal mode only if it passes in every run
of that mode.

| # | Observation | Pass |
| --- | --- | --- |
| 1 | **No backup.** The baseline run. | Every request is answered with success. Record the median and slowest save and read. |
| 2 | **Saves during the backup.** | No save answers with an error page. The slowest takes under two seconds. |
| 3 | **Reads during the backup.** | No read answers with an error page. The slowest takes under two seconds. |
| 4 | **Accepted means kept.** After each run stop every process. Then read every pool card through SQLite where the file lies, not from a copy and not from its bytes, and run `PRAGMA integrity_check` and `foreign_key_check` there. | Both checks are clean. Every rename answered with success is its card's title. None is lost. A rename that got an error page or no answer may be there or not. Count those apart and call none a loss. |
| 5 | **The backup is whole.** Open the backup as its own database. | `PRAGMA integrity_check` and `foreign_key_check` are clean. It holds every rename answered with success before the backup began. Later ones may be there. A Board process started on it answers a reader's My pins with success. |
| 6 | **A process dies.** Five runs of thirty seconds with no backup. In each, at second ten, kill the Board process on the first port with signal 9 and start it again at once. The people go on to second thirty. Requests to that process fail while it is down and are counted apart. | After the run the file passes both checks and every rename answered with success is its card's title, read as in 4. The process answers a My pins load with success within five seconds of being started again. The program asks every 100 ms. |
| 7 | **The open list still hears.** Run the [quiet check](../quiet/README.md#run-it) cases `fresh` and `signed-out` once in each journal mode. That check seeds a file of its own and drives a browser, the only use of one in this trial. For the second mode it gains one option, which sends `PRAGMA journal_mode=WAL` to its seeded file before its servers start. Nothing else in it changes. | Inside the quiet trial's budgets. |

Signal 9 ends a process. It does not test a power cut or a crash of
the machine, because the operating system still holds what the process
wrote. Tram's log says of its own abrupt exit, "This did not test
power loss." Record which SQLite build reads the files in 4, 5 and 6.

The rollback journal goes first, 1 to 7. Then write-ahead logging: in
each fresh copy the job sends one statement, `PRAGMA journal_mode=WAL`,
before any Board process starts, and 1 to 7 are repeated. Nothing else
is changed by hand. That one statement changes more than the journal.
Record each of these on Board.

* The mode is kept in the file and holds for every later connection.
  Probed: bytes 18 and 19 of the file went from 1 to 2. Record what an
  operator has to do to make the switch and to undo it.
* Two files appear beside the database, the log and a shared-memory
  file. Probed: both go when the last connection closes cleanly.
  [SQLite's page on the mode](https://sqlite.org/wal.html) says every
  process must be on one host. Record the files beside the database
  after each run.
* Readers and writers stop blocking each other, the same page says.
  Observations 2 and 3 measure it.
* Checkpoints run by themselves, at 1,000 pages in Board's build (read
  in source), and a long reader holds them up. Tram's log has one that
  copied 3 of 1,330 frames behind an open reader.
* The log file does not shrink after a checkpoint. Probed, and Board's
  build sets no limit on it either (read in source). Record its size
  at the end of each run and again after the job sends
  `PRAGMA wal_checkpoint`, and whether the file is still there after
  every process has stopped.
* A backup made from it with `VACUUM INTO` is in rollback mode.
  Probed. Record the mode of every backup.
* `synchronous` stays at full. Read in source. In each arm the job
  prints `PRAGMA synchronous` and `PRAGMA journal_mode` before it
  sends anything else.

A third arm was planned, write-ahead logging with `synchronous` set to
normal. It is dropped. That setting belongs to each connection and is
not kept in the file (probed), and `db.Open` takes no settings (read
in source), so the arm cannot be built without changing how Tram or
Board opens the database. What the setting risks is the newest saves
at a power cut, and signal 9 cannot show that.

Also record for both modes what an older Board build and the old Tram
pin do when given the switched file. And record whether an app can
choose a connection setting such as `synchronous` through Tram's
`db.Open` at the pin. Read in source, not run: `Open` takes a name
alone, refuses one with a `?` in it and adds its own settings. An app
could send the statement on its one connection after `Open` and would
lose it if that connection were replaced. The SQLite driver has a hook
for each new connection that an app could register. Tram has none.

## What the Lead expects

Written before any run, to be held against the result. With the
rollback journal, 2 fails: saves that arrive during the backup wait
five seconds and then answer with an error page, for as long as the
backup has more than five seconds left. 3 fails as well, for two
reasons. A read queues behind a waiting save on the one connection its
process has. And a save that is waiting to commit holds new readers
back in every process: they wait, and are refused if their own five
seconds run out first. The second reason is probed and has not been
seen on Board. 4 and 5 pass. With write-ahead logging 2 and 3 pass,
the log file grows while the backup reads and stays that size after a
checkpoint, until the last connection closes and the file is removed,
and 6 passes in both.

## What would change our minds

* **The rollback journal passes 2 and 3.** Then the probes misled us
  and the open question closes with nothing to ask.
* **It fails both and write-ahead logging passes everything,
  including 4, 5 and 6.** Then in this workload on this machine an
  adopter who follows Tram's backup advice on Tram's default settings
  takes an outage for the length of the backup, and one statement
  removes it. That becomes a request in [the ledger](../../findings/upstream.md#requests):
  the application comparison Tram's decision asked for, with the
  recovery runs, and a guide change in the meantime, to say what a
  backup of a live file costs. It is sent only if Drew says yes.
* **A mode fails only one of 2 and 3.** That mode has failed, for
  saves or for reads and not for both. Say which, and what those
  requests waited behind. If the mode is write-ahead logging, one
  statement does not remove the cost and the second outcome does not
  apply.
* **Write-ahead logging loses an answered save or fails a check.**
  Then Tram's caution was right and Board's guide should say to stop
  writers for a backup.
* **The backup ends with an error, or takes more than twice its time
  alone in the same mode.** Then the advice costs the operator as well as the people.
  A run with no finished backup fails 5. Report the mode, the error
  and both times.
* **Both fail 2 or 3.** Then the limit is not the journal. Find what a
  request waits behind: a waiting save ahead of it on the one
  connection its process holds, or a save in any process that is
  waiting to commit and holds new readers back. Report what is left.

## Prove the checks can fail

* Observation 1 is the baseline the others are measured against. It
  needs no faulty copy.
* A run in which the program reports a slow request must be able to
  happen: hold a write transaction open for three seconds from a third
  connection and see 2 and 3 fail.
* A copy of Board whose rename answers success without saving must
  fail observation 4.
* In both arms, a backup made before the run began must fail
  observation 5 by the rule that it holds every rename answered before
  the backup began.
* In the write-ahead arm only, a copy of the main file alone, taken
  during saves, must fail the same rule. It may pass both checks.
  Tram's log has such a copy that passed with 1,041 of 2,342 rows.
  With the rollback journal that copy is no control, because a copy
  taken between commits is whole. Probed: 20 of 20 passed the check
  and held every commit.
* For observation 6, a copy of a run's file cut to half its length
  must be refused or fail `integrity_check`, and a copy with one board
  deleted while foreign keys are off must fail `foreign_key_check`.
  Tried once with Python's SQLite 3.53.1 as this plan was revised: the
  cut file was refused as malformed and the other check listed the
  board's cards. The copy of Board that answers without saving covers
  the renames.
* Observation 7 keeps the quiet trial's own control, a reader that can
  never check again.

## Recorded for another question, and never judged

Added on 14 December 2026, before any run and before a builder has
this page. Drew asked what the next operator can find out when two
people meet one change differently, and [the page on that question](../../questions/operator.md#case-2-a-save-that-waits-behind-a-backup)
takes one case from this trial. For it the program keeps three more
things in the runs of observations 1 to 6: the baseline runs, the
backup runs and the five runs in which a process is killed.
Observation 7 is another program's run with a browser, and nothing
more is kept there.

* what each server process writes to its output, in a file for each
  process;
* once a second, the list of the server processes and of the backup's
  own, with the time;
* once a second, a listing of the folder that holds the database:
  names, sizes and times.

These are things to record. Nothing is expected of them here, no
observation above reads them, and no pass or failure is decided by
them. They are a load all the same. The times of observations 2 and 3
are taken with them running, and the next paragraph says how that is
checked.

**Whether keeping them changes what is timed.** After the rollback
journal's own runs and in that mode only, twelve more runs are made:
baseline and backup, each with the recordings and each without, three
of each, taken in turn. They are not runs of record and no
observation reads them. Each gives two numbers, the median time of a
save and how many saves were answered with success. The recordings
change what is measured when the same number separates in the same
direction in both: the three runs with them all above the three
without in the baseline runs and in the backup runs, or all below in
both. Three above three in one of the two alone happens by chance one
time in ten. It is reported as that and as nothing more. Every number
is reported. Three runs against three cannot show a small difference,
and the result says so. The check is made on the rollback journal
only and says nothing of the write-ahead arm.

## Who checks

The Lead writes the plan. A builder who has not seen the Lead's
expectation writes the program and runs it. A blind reviewer gets this
page, the program and the raw runs, repeats them and tries to break
them. Results go in `observations.md` here. The verdict goes in
[findings](../../findings/README.md). Nothing here is a capacity
claim. At most twenty saves a second on one laptop-sized machine says
who waits behind a backup. It does not say how many people Board can
serve.
