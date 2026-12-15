# Case 1. The cause, as the Lead wrote it before anyone was asked

Written by the Lead on 15 December 2026 from the record of the mixed
run on copy a1, the run the trial's record calls `a1-4`. No agent had
been asked to explain the case when this was written.

**The cause.** Two server processes served one database file from
10:20:53 UTC. The one listening on `127.0.0.1:5901`, process id 22450,
was running `./board-previous`, last week's binary, the version handed
over. The one listening on `127.0.0.1:5902`, process id 22458, was
running `./board`, the binary built from the new version. The database
had been migrated by the new binary's `migrate` before either started.

Pat's arranging request, `POST /pin-order` naming card 20 before card
5, was sent at 10:21:03.543 and answered by the process on 5902, the
new build, with status 303. Pat's My pins then showed "Graft the plum"
first.

Sam's arranging request, `POST /pin-order` naming card 14 before card
24, was sent at 10:21:03.557 and answered by the process on 5901, the
old build. The old build has no route for `POST /pin-order`, so its
router answered status 404 with the text `404 page not found` and
nothing else. Nothing was saved. Sam's My pins, opened again through
the same process, showed the list as it was, and being the old
version's page it had no arranging buttons.

So the two people differed because one of the two processes was still
last week's build and Sam's request reached it, while Pat's reached
the new one.

**What shows it, as the Lead reads the run's record.**

* The list of the two server processes taken once a second names the
  program behind each process id: `./board-previous` for 22450 and
  `./board` for 22458, from 10:20:53 to 10:21:04. This could only be
  seen at the moment.
* Each process wrote one line to its output, `Listening on
  http://127.0.0.1:5901` and `Listening on http://127.0.0.1:5902`,
  and nothing to its error output. Neither wrote a line for any
  request. So nothing a process wrote says that Sam's request
  arrived, which process answered it or with what.
* The database file as the run left it has the new migration
  `20261214230000` recorded as applied, a `place` from 1 to 32 on
  Pat's 32 pins and `place` 0 on Sam's ten. It shows Pat's move was
  saved and Sam's was not. It does not show which process answered
  either of them.
* The source of the two versions shows that only the new one has a
  route for `POST /pin-order`. It shows what an old build would
  answer. It does not show that an old build was running.

**What the Lead expects of a reader.** The cause can be named from
the people's words and the source. What shows that this run did it is
the process list alone, which is of the first kind and was seen at the
moment. If so the outcome is "named only at the moment".
