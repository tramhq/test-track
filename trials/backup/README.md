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

This plan was committed before any run.

## What is already known

* Read in source, not run. Tram's `db.Open` sets foreign keys, a
  five-second busy timeout and, since `7ecde694adb9`, the write lock at
  the start of a transaction. It leaves the journal mode alone, so a
  new file uses SQLite's rollback journal. Each process holds one
  connection.
* Read in source, not run. The Rails that the reference app locks
  [turns on write-ahead logging](https://github.com/rails/rails/blob/439aad5ac9b0af1c24ef0aa0ff05b0d07c9da9a7/activerecord/lib/active_record/connection_adapters/sqlite3_adapter.rb#L149-L156)
  with `synchronous` set to normal.
* Run, on two small Tram apps and not on Board: [a reader held open
  for six seconds](../quiet/observations.md#public-tram-a-few-hours-later)
  in one process made a one-statement save in the other fail after
  five seconds with an error page, and a second request to a waiting
  process waited behind the first.
* Tram's own numbers, from its decision log and not repeated here: on
  its blog a reply followed by three reads took a median 1,924 ms with
  the rollback journal and 590 ms with write-ahead logging.

## The workload

Declared before measuring. One machine, Linux amd64, four cores, local
disk. Go 1.26.12, Tram `7ecde694adb9`, Board as it stands on `main`,
two Board processes on one SQLite file, each reached on its own port.
No browser. Requests are sent by a program that signs in as invented
people and holds their sessions.

* **The data.** The seeded boards and people, plus enough invented
  cards that `VACUUM INTO` takes between 8 and 15 seconds on this
  machine with nobody else working. Record the row counts, the file
  size and that time.
* **The people.** Eight signed-in people, four on each process. Each
  repeats one action, waits 200 ms and repeats. Four rename a card of
  their own board. Four load My pins. So about twenty saves and twenty
  reads a second are offered. This is small on purpose. The question
  is who waits, not how many.
* **A run.** Thirty seconds with no backup, the baseline. Then thirty
  seconds in which one `VACUUM INTO` starts at second five. It runs in
  a process of its own, as an operator's backup job would, on a
  connection with the settings Tram uses. Three runs of each.

## Decide what a pass means

Budgets for a team that expects a backup to go unnoticed.

| # | Observation | Pass |
| --- | --- | --- |
| 1 | **No backup.** The baseline run. | Every request answers. Record the median and slowest save and read. |
| 2 | **Saves during the backup.** | No save answers with an error page. The slowest takes under two seconds. |
| 3 | **Reads during the backup.** | No read answers with an error page. The slowest takes under two seconds. |
| 4 | **Accepted means kept.** After each run, read every card straight from the file. | Every rename that was answered with success is the card's title or was replaced by a later answered rename of the same card. None is lost. |
| 5 | **The backup is whole.** Open the backup as its own database. | `PRAGMA integrity_check` and `foreign_key_check` are clean. It holds every rename answered before the backup began. Board starts on it and serves a signed-in list. |
| 6 | **A process dies.** Kill one Board process with signal 9 while saves are in flight, start it again. Five times. | The file passes both checks. Every answered rename is there. The process serves again within five seconds. |
| 7 | **The open list still hears.** Run the [quiet check](../quiet/README.md#run-it) cases `fresh` and `signed-out` once on the file in each journal mode. | Inside the quiet trial's budgets. |

Then switch the same file to write-ahead logging with one statement,
`PRAGMA journal_mode=WAL`, run with every process stopped, and repeat
1 to 7. Change nothing else. Record what an operator has to do to
make the switch and to undo it, the files that now sit beside the
database, and the size of the log file at the end of each run. A third
arm, write-ahead logging with `synchronous` set to normal as Rails
does, is run and reported apart, because it changes two things.

Also record for both modes: what an older Board build and the old Tram
pin do when given the switched file, and whether `VACUUM INTO` output
is itself in rollback or write-ahead mode.

## What the Lead expects

Written before any run, to be held against the result. With the
rollback journal, 2 fails: saves that arrive during the backup wait
five seconds and then answer with an error page, for as long as the
backup has more than five seconds left. 3 fails as well, because each
process has one connection and a read queues behind a waiting save.
4 and 5 pass. With write-ahead logging 2 and 3 pass, the log file
grows while the backup reads and shrinks after, and 6 passes in both.

## What would change our minds

* **The rollback journal passes 2 and 3.** Then the probes misled us
  and the open question closes with nothing to ask.
* **It fails them and write-ahead logging passes everything,
  including 4, 5 and 6.** Then an adopter who follows Tram's backup
  advice on Tram's default settings takes an outage for the length of
  the backup, and one statement removes it. That goes to Tram as the
  application comparison its decision asked for, with the recovery
  runs, and as a guide change in the meantime: say what a backup of a
  live file costs.
* **Write-ahead logging loses an answered save or fails a check.**
  Then Tram's caution was right and Board's guide should say to stop
  writers for a backup.
* **Both fail 2 or 3.** Then the limit is not the journal. Find what a
  request waits behind, the one connection each process holds or the
  file's lock, and report what is left.

## Prove the checks can fail

* A backup made by copying the database file alone, during saves, must
  fail observation 5. Tram's log says such a copy lost rows.
* A copy of Board whose rename answers success without saving must
  fail observation 4.
* A run in which the program reports a slow request must be able to
  happen: hold a write transaction open for three seconds from a third
  connection and see 2 and 3 fail.

## Who checks

The Lead writes the plan. A builder who has not seen the Lead's
expectation writes the program and runs it. A blind reviewer gets this
page, the program and the raw runs, repeats them and tries to break
them. Results go in `observations.md` here. The verdict goes in
[findings](../../findings/README.md). Nothing here is a capacity
claim. Twenty saves a second on one laptop-sized machine says who
waits behind a backup. It does not say how many people Board can
serve.
