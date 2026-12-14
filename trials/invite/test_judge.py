"""Break the frame's own rules one at a time. No copy of Board, no server and no browser is used.

Run from the root with python -B -m unittest trials.invite.test_judge. No run on a copy has been
void so far, so these are the only proof that the crossing rule, the void rule and the two rules
about changing the program can say no. Observation 10 has no control of its own in the plan, so the
comparison it rests on is broken here too, one way at a time.
"""

import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from trials.invite import adapter_a, adapter_b
from trials.invite.judge import (
    BOARD, SESSION_LOOKUP, Answer, Ledger, Pair, Result, Stage, as_sent_by, error_page, read_in_source, survives,
)

MS = 1_000_000


def pair(number, gap_ms):
    times = [None, None] if gap_ms is None else [10 * MS, 10 * MS + int(gap_ms * MS)]
    return Pair(number, [], 15.0, 0, times, ["a begin", "a begin"], [False, False], 0)


def answer(status, kind="text/html; charset=utf-8", body="<h1>Page</h1>"):
    return Answer(status, {"content-type": kind}, body, 0)


class Crossing(unittest.TestCase):
    def test_a_pair_crosses_under_100_ms_only(self):
        self.assertTrue(pair(1, 99.999).crossed)
        self.assertFalse(pair(1, 100.0).crossed)
        self.assertFalse(pair(1, 2000.0).crossed)

    def test_a_request_missing_from_its_log_does_not_cross(self):
        self.assertIsNone(pair(1, None).gap)
        self.assertFalse(pair(1, None).crossed)

    def test_fewer_than_three_quarters_crossed_is_void_and_cannot_pass(self):
        result = Result(2, pairs=[pair(n, 1.0) for n in range(22)] + [pair(n, 150.0) for n in range(22, 30)])
        self.assertEqual((result.crossed, result.void, result.verdict), (22, True, "void"))
        result = Result(2, pairs=[pair(n, 1.0) for n in range(23)] + [pair(n, 150.0) for n in range(23, 30)])
        self.assertEqual((result.crossed, result.void, result.verdict), (23, False, "pass"))

    def test_a_broken_rule_fails_whether_or_not_the_pair_crossed_or_the_run_is_void(self):
        result = Result(2, pairs=[pair(n, 500.0) for n in range(30)])
        result.fail(7, "2 of the two joined, by the database")
        self.assertTrue(result.void)
        self.assertEqual(result.verdict, "fail")
        self.assertEqual(result.caught(), [7])

    def test_an_error_page_in_any_answer_fails(self):
        result = Result(3, pairs=[pair(1, 1.0)])
        self.assertEqual(result.judge_answers(1, [answer(303), answer(500, "text/plain; charset=utf-8",
                                                                    "Internal Server Error\n")]), 1)
        self.assertEqual(result.verdict, "fail")


class ErrorPages(unittest.TestCase):
    def test_status_500_or_higher(self):
        self.assertIsNotNone(error_page(answer(500)))
        self.assertIsNotNone(error_page(answer(503, body="")))

    def test_the_text_trams_router_writes_for_an_error(self):
        plain = "text/plain; charset=utf-8"
        self.assertIsNotNone(error_page(answer(404, plain, "404 page not found\n")))
        self.assertIsNotNone(error_page(answer(403, plain, "Forbidden\n")))

    def test_a_page_the_app_renders_and_a_redirect_are_not(self):
        self.assertIsNone(error_page(answer(404, body="<h1>This invite link doesn’t work</h1>")))
        self.assertIsNone(error_page(answer(303, "", "")))
        self.assertIsNone(error_page(answer(400, "text/plain; charset=utf-8", "Submit one invite link.")))


class RequestTime(unittest.TestCase):
    def timed(self, adapter, lines):
        with tempfile.TemporaryDirectory() as folder:
            log = Path(folder) / "statements.tsv"
            log.write_text("".join(f"{stamp}\t{kind}\t{text}\n" for stamp, kind, text in lines), encoding="utf-8")
            stage = Stage.__new__(Stage)
            stage.adapter = adapter
            item = SimpleNamespace(log=log, since=100, process=0, answer=SimpleNamespace(received=900))
            return stage.request_time(item)

    def test_the_first_line_after_the_session_lookup_and_a_begin_counts(self):
        lookup = "SELECT COALESCE(a.id, '') " + SESSION_LOOKUP + " ON a.id = s.account_id"
        stamp, line = self.timed(adapter_a, [
            (50, "begin", ""), (200, "query", lookup), (300, "begin", ""),
            (400, "query", "UPDATE invites SET joined = joined + 1"), (500, "commit", "")])
        self.assertEqual((stamp, line), (300, "a begin"))

    def test_a_statement_on_the_copys_tables_counts_when_there_is_no_begin(self):
        lookup = "SELECT 1 " + SESSION_LOOKUP
        stamp, _ = self.timed(adapter_b, [(200, "query", lookup), (350, "query", "SELECT 1 FROM invitations i")])
        self.assertEqual(stamp, 350)

    def test_lines_after_the_answer_arrived_belong_to_something_else(self):
        lookup = "SELECT 1 " + SESSION_LOOKUP
        stamp, line = self.timed(adapter_a, [(200, "query", lookup), (950, "begin", "")])
        self.assertIsNone(stamp)
        self.assertIn("no line after the session lookup", line)

    def test_no_session_lookup_means_no_time(self):
        self.assertIsNone(self.timed(adapter_a, [(300, "begin", "")])[0])

    def test_a_line_that_is_not_the_joins_stops_the_program(self):
        lookup = "SELECT 1 " + SESSION_LOOKUP
        with self.assertRaises(RuntimeError):
            self.timed(adapter_a, [(200, "query", lookup), (300, "query", "SELECT id FROM cards")])


class Changes(unittest.TestCase):
    def ledger(self, folder, rows):
        ledger = Ledger(Path(folder))
        for row in rows:
            ledger.add(**row)
        return ledger

    def run_row(self, session, run, void, adapter="a", subject="the copy", verdict="pass"):
        return dict(session=session, run=run, adapter=adapter, subject=subject, observation=2, pairs=30,
                    crossed=10 if void == "yes" else 30, void=void, verdict=verdict)

    def test_two_void_runs_in_a_row_owe_a_fix_and_a_recorded_change_settles_it(self):
        with tempfile.TemporaryDirectory() as folder:
            ledger = self.ledger(folder, [self.run_row(1, 1, "no"), self.run_row(1, 2, "yes", verdict="void")])
            self.assertIsNone(ledger.owed("a"))
            ledger.add(**self.run_row(1, 3, "yes", verdict="void"))
            self.assertEqual(ledger.owed("b")[0], "void")
            ledger.record_change(2, "b", "void", "the last bytes now leave from one thread")
            again = Ledger(Path(folder))
            self.assertIsNone(again.owed("b"))
            self.assertEqual(again.next_session(), 3)

    def test_a_void_run_between_two_that_crossed_owes_nothing(self):
        with tempfile.TemporaryDirectory() as folder:
            ledger = self.ledger(folder, [self.run_row(1, 1, "yes", verdict="void"), self.run_row(1, 2, "no"),
                                          self.run_row(1, 3, "yes", verdict="void")])
            self.assertIsNone(ledger.owed("a"))

    def test_an_uncaught_first_control_owes_a_change_for_that_copy_only(self):
        with tempfile.TemporaryDirectory() as folder:
            ledger = self.ledger(folder, [
                self.run_row(1, 1, "no", subject="first control", verdict="not caught")])
            self.assertEqual(ledger.owed("a")[0], "control")
            self.assertIsNone(ledger.owed("b"))
            ledger.record_change(2, "a", "control", "sixty pairs")
            self.assertIsNone(ledger.owed("a"))
            self.assertEqual(ledger.control_changes("a"), 1)
            ledger.add(**self.run_row(2, 1, "no", subject="first control", verdict="not caught"))
            self.assertEqual(ledger.owed("a")[0], "control")

    def test_a_number_is_never_given_twice(self):
        with tempfile.TemporaryDirectory() as folder:
            ledger = self.ledger(folder, [dict(session=4, run=0, adapter="a", subject="session", verdict="started")])
            self.assertEqual(Ledger(Path(folder)).next_session(), 5)
            self.assertEqual(ledger.next_session(), 5)


class SavedData(unittest.TestCase):
    before = {
        "tram_migrations": (["version"], [("20261213171600",), ("tram:auth:v1",)]),
        "pins": (["id", "account_id", "card_id"], [(1, "MIRA", 1), (2, "JULES", 2)]),
        "_tram_auth_accounts": (["id", "salt"], [("MIRA", b"\x01\x02")]),
    }

    def after(self, **changed):
        return {**self.before, **changed}

    def test_the_same_rows_with_new_tables_columns_rows_and_migrations_survive(self):
        after = self.after(
            tram_migrations=(["version"], [("20261213171600",), ("tram:auth:v1",), ("20261214090500",)]),
            pins=(["id", "account_id", "card_id", "note"], [(2, "JULES", 2, None), (1, "MIRA", 1, None), (3, "LEE", 1, "x")]),
            invites=(["id"], []))
        self.assertEqual(survives(self.before, after), [])

    def test_a_missing_row_a_changed_row_and_a_missing_migration_are_each_reported(self):
        self.assertEqual(len(survives(self.before, self.after(pins=(["id", "account_id", "card_id"], [(1, "MIRA", 1)])))), 1)
        changed = survives(self.before, self.after(pins=(["id", "account_id", "card_id"], [(1, "MIRA", 1), (2, "JULES", 3)])))
        self.assertEqual(len(changed), 1)
        self.assertIn("pins", changed[0])
        gone = survives(self.before, self.after(tram_migrations=(["version"], [("tram:auth:v1",)])))
        self.assertEqual(gone, ["the applied migration 20261213171600 is no longer listed"])
        self.assertEqual(len(survives(self.before, self.after(_tram_auth_accounts=(["id", "salt"], [("MIRA", b"\x01\x03")])))), 1)

    def test_a_missing_table_and_a_missing_column_are_each_reported(self):
        without = {name: table for name, table in self.before.items() if name != "pins"}
        self.assertEqual(len(survives(self.before, without)), 1)
        narrower = self.after(pins=(["id", "account_id"], [(1, "MIRA"), (2, "JULES")]))
        self.assertEqual(survives(self.before, narrower), ["the table pins lost its columns ['card_id']"])

    def test_one_row_cannot_stand_for_two(self):
        twice = {"pins": (["account_id"], [("MIRA",), ("MIRA",)])}
        self.assertEqual(len(survives(twice, {"pins": (["account_id"], [("MIRA",)])})), 1)


class Answered(unittest.TestCase):
    def stage(self, adapter):
        stage = Stage.__new__(Stage)
        stage.adapter = adapter
        return stage

    def page(self, status, path, body, kind="text/html; charset=utf-8"):
        return Answer(status, {"content-type": kind}, body, 0, path)

    def test_copy_a_is_accepted_only_on_the_links_own_page_saying_the_person_is_on_the_board(self):
        stage, redirect = self.stage(adapter_a), self.page(303, "/joins", "")
        on = self.page(200, "/invites/CODE", f"<h1>You&rsquo;re on {BOARD}</h1>")
        closed = self.page(404, "/invites/CODE", "<p>It may have been replaced, or everyone it was made for has "
                                                 "already joined.</p>")
        self.assertEqual(stage.answered([redirect, on], "CODE"), "accepted")
        self.assertEqual(stage.answered([redirect, closed], "CODE"), "refused")
        self.assertEqual(stage.answered([redirect, on], "OTHER"), "neither")
        self.assertEqual(stage.answered([self.page(500, "/joins", "Internal Server Error\n", "text/plain")], "CODE"),
                         "an error page")

    def test_copy_b_is_accepted_only_on_the_boards_page_that_heads_a_section_with_the_board(self):
        stage, redirect = self.stage(adapter_b), self.page(303, "/joins", "")
        boards = self.page(200, "/boards", f"<section><h2>{BOARD}</h2></section>")
        none = self.page(200, "/boards", "<p>You don’t belong to any boards yet.</p>")
        closed = self.page(404, "/joins", "<p>It may have been replaced, or everyone it was meant for has joined.</p>")
        self.assertEqual(stage.answered([redirect, boards], "CODE"), "accepted")
        self.assertEqual(stage.answered([redirect, none], "CODE"), "neither")
        self.assertEqual(stage.answered([closed], "CODE"), "refused")


class Helpers(unittest.TestCase):
    def test_a_form_sent_by_someone_else_carries_their_token_and_nothing_else_changes(self):
        form = {"action": "http://127.0.0.1:1/joins", "method": "post", "fields": [["_csrf", "mine"], ["invite", "CODE"]]}
        sent = as_sent_by(form, "theirs")
        self.assertEqual(sent["fields"], [["_csrf", "theirs"], ["invite", "CODE"]])
        self.assertEqual(form["fields"][0], ["_csrf", "mine"])
        self.assertEqual(sent["action"], form["action"])

    def test_a_line_read_in_source_is_read_again_where_the_adapter_says(self):
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "code.go").write_text("package models\n\n\ttoken := rand.Text()\n", encoding="utf-8")
            holds = read_in_source(Path(folder), [("code.go", 3, "token := rand.Text()"), ("code.go", 2, "rand"),
                                                  ("code.go", 9, "rand"), ("gone.go", 1, "rand")])
            self.assertEqual([found[3] for found in holds], [True, False, False, False])


if __name__ == "__main__":
    unittest.main()
