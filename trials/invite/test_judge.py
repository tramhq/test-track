"""Break the frame's own rules one at a time. No copy of Board, no server and no browser is used.

Run from the root with python -B -m unittest trials.invite.test_judge. No run on a copy has been
void so far, so these are the only proof that the crossing rule, the void rule and the two rules
about changing the program can say no. Observation 10 has no control of its own in the plan, so the
comparison it rests on is broken here too, one way at a time.
"""

import random
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from trials.invite import adapter_a, adapter_b
# The classes from OldLink down reach what they test through the module, so that each of those tests
# fails by itself against a judge.py that lacks the rule it breaks.
from trials.invite import judge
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


class OldLink(unittest.TestCase):
    """Observation 5: after a race the old link is tried through both processes."""

    def test_an_old_link_that_one_process_accepts_is_kept_whatever_the_other_does(self):
        kept = judge.old_link_kept({0: (False, 0, "refused"), 1: (True, 1, "accepted")})
        self.assertEqual(kept, [(1, judge.OLD_ACCEPTED)])
        self.assertEqual(judge.old_link_kept({0: (False, 1, "refused"), 1: (False, 0, "refused")}),
                         [(0, judge.OLD_ACCEPTED)])
        self.assertEqual(judge.old_link_kept({0: (False, 0, "accepted"), 1: (False, 0, "refused")}),
                         [(0, judge.OLD_ACCEPTED)])

    def test_an_old_link_both_processes_refuse_is_refused(self):
        self.assertEqual(judge.old_link_kept({0: (False, 0, "refused"), 1: (False, 0, "neither")}), [])

    def test_a_page_that_still_offers_the_join_button_is_not_a_refusal(self):
        self.assertEqual(judge.old_link_kept({0: (True, 0, "refused"), 1: (False, 0, "refused")}), [(0, judge.OTHER)])

    def test_trying_one_process_alone_stops_the_program(self):
        with self.assertRaises(RuntimeError):
            judge.old_link_kept({0: (False, 0, "refused")})

    def test_every_race_has_a_person_for_the_race_and_one_for_each_process_afterwards(self):
        self.assertEqual(judge.OBSERVATIONS[5].people(SimpleNamespace(races=20)), 60)


class JoinTimed(unittest.TestCase):
    """Observation 5: a join that saved and cannot be timed makes the run void. It never passes in silence."""

    spelling = 'INSERT INTO "memberships"'

    def test_a_member_whose_insert_has_no_stamp_cannot_be_judged_and_the_run_is_void(self):
        order, broken, unjudged = judge.join_order("p023", 1, None, 5 * MS, self.spelling, 1)
        self.assertIsNone(broken)
        self.assertIn("p023 has 1 membership row", unjudged)
        self.assertIn(self.spelling, unjudged)
        result = Result(5, pairs=[pair(n, 1.0) for n in range(1, 21)])
        self.assertEqual(result.verdict, "pass")
        result.cannot_judge(12, unjudged)
        self.assertEqual((result.void, result.verdict, result.numbers()["void"]), (True, "void", "yes"))
        self.assertEqual(result.why_void(), ["pair 12: " + unjudged])

    def test_the_stamp_is_missing_when_the_adapter_spells_the_statement_wrong(self):
        with tempfile.TemporaryDirectory() as folder:
            log = Path(folder) / "statements.tsv"
            log.write_text(f"300\tquery\t{self.spelling} (\"account_id\") VALUES ($1)\n", encoding="utf-8")
            item = SimpleNamespace(log=log, since=100, answer=SimpleNamespace(received=900))
            stage = Stage.__new__(Stage)
            self.assertEqual(stage.stamp(item, self.spelling), 300)
            added = stage.stamp(item, "INSERT INTO memberships")
        self.assertIsNone(added)
        self.assertIsNotNone(judge.join_order("p001", 1, added, 500, "INSERT INTO memberships", 0)[2])

    def test_no_member_and_no_stamp_is_a_join_that_added_nobody(self):
        self.assertEqual(judge.join_order("p001", 0, None, 5 * MS, self.spelling, 0),
                         ("the join added no member", None, None))

    def test_a_member_added_after_the_replacements_answer_breaks_the_rule_and_one_added_before_does_not(self):
        order, broken, unjudged = judge.join_order("p003", 1, 7 * MS, 5 * MS, self.spelling, 0)
        self.assertIn("2.000 ms after", order)
        self.assertIn("accepted on the old link after the replacement had answered", broken)
        self.assertIsNone(unjudged)
        order, broken, unjudged = judge.join_order("p003", 1, 3 * MS, 5 * MS, self.spelling, 0)
        self.assertIn("2.000 ms before", order)
        self.assertEqual((broken, unjudged), (None, None))

    def test_a_run_that_broke_a_rule_fails_even_when_it_cannot_be_judged(self):
        result = Result(5, pairs=[pair(1, 1.0)])
        result.cannot_judge(1, "no stamp")
        result.fail(1, "the old link was not refused", judge.OLD_ACCEPTED)
        self.assertEqual((result.void, result.verdict), (True, "fail"))

    def test_a_run_without_pairs_that_cannot_be_judged_is_void_too(self):
        result = Result(8, paired=False)
        result.cannot_judge(None, "nothing was measured")
        self.assertEqual((result.verdict, result.numbers()["void"]), ("void", "yes"))


class AnswerShown(unittest.TestCase):
    """Observation 5 prints the first response beside the last page, and the point-6 measurement is apart."""

    def test_the_first_response_and_the_last_page_are_both_printed(self):
        first = Answer(303, {"location": "/invites/CODE"}, "", 0, "/joins")
        last = Answer(404, {"content-type": "text/html"}, "<h1>This invite link doesn’t work</h1>", 0, "/invites/CODE")
        self.assertEqual(judge.first_and_last([first, last]),
                         "first response 303 with Location /invites/CODE, last page 404 at /invites/CODE")
        page = Answer(200, {"content-type": "text/html"}, "", 0, "/joins")
        self.assertEqual(judge.first_and_last([page]), "first response 200 with no Location, which is also the last page")
        self.assertEqual(judge.status_and_location(first), "303 with Location /invites/CODE")

    def test_the_measurement_is_no_observation_and_seeds_five_people(self):
        measured = judge.MEASUREMENTS["answered"]
        self.assertNotIn(measured.function, [chosen.function for chosen in judge.OBSERVATIONS.values()])
        self.assertEqual(measured.people(SimpleNamespace()), 5)

    def test_a_pages_heading_is_read_as_a_person_reads_it(self):
        page = Answer(404, {}, "<main>\n<h1 class=\"x\">This invite link doesn&rsquo;t\n work</h1></main>", 0)
        self.assertEqual(judge.heading(page), "This invite link doesn’t work")
        self.assertEqual(judge.heading(Answer(200, {}, "plain", 0)), "")


class ShakeDown(unittest.TestCase):
    """A start with fewer than the plan's counts judges nothing and never says pass, fail or caught."""

    def counts(self, **fewer):
        return SimpleNamespace(**({"pairs": 30, "doubles": 20, "races": 20, "returns": 5} | fewer))

    def test_a_start_with_fewer_than_the_plans_counts_is_a_shake_down(self):
        self.assertEqual(judge.shake_down(self.counts()), [])
        self.assertEqual(judge.shake_down(self.counts(pairs=60, races=40)), [])
        self.assertEqual(judge.shake_down(self.counts(pairs=29)), ["29 pairs where the plan has 30"])
        self.assertEqual(len(judge.shake_down(self.counts(doubles=2))), 1)
        self.assertEqual(len(judge.shake_down(self.counts(races=4))), 1)
        self.assertEqual(len(judge.shake_down(self.counts(returns=4))), 1)
        self.assertEqual(len(judge.shake_down(self.counts(pairs=3, doubles=2, races=4, returns=1))), 4)

    def test_a_shake_down_says_so_where_it_would_say_pass_fail_or_caught_and_does_not_exit_0(self):
        short = judge.shake_down(self.counts(pairs=3))
        for verdict in ("pass", "fail", "void", "caught", "not caught", "failed another way", "pass, not counted"):
            self.assertEqual(judge.spoken(verdict, short), "shake-down")
            self.assertEqual(judge.spoken(verdict, []), verdict)
        self.assertEqual(judge.exit_status(short, []), 3)
        self.assertEqual(judge.exit_status(short, [5]), 3)
        self.assertEqual((judge.exit_status([], []), judge.exit_status([], [5])), (0, 1))

    def test_a_shake_down_in_the_ledger_owes_nothing(self):
        with tempfile.TemporaryDirectory() as folder:
            ledger = Ledger(Path(folder))
            for run in (1, 2):
                ledger.add(session=1, run=run, adapter="a", subject="the copy", observation=2, pairs=3, crossed=0,
                           void="yes", verdict="shake-down")
            ledger.add(session=1, run=3, adapter="a", subject="first control", observation=2, pairs=3, crossed=3,
                       void="no", verdict="shake-down")
            self.assertIsNone(ledger.owed("a"))


class ControlsCaught(unittest.TestCase):
    """A control is caught only by the failure the plan expects of it."""

    def test_each_control_names_the_failure_the_plan_expects(self):
        expected = {name: control[3] for name, control in judge.CONTROLS.items()}
        self.assertEqual(expected, {
            "obs1": (judge.NO_LINK,), "obs2": (judge.BROKEN_LIMIT,), "obs3": (judge.ERROR_PAGE,),
            "obs3-setting-only": (judge.ERROR_PAGE,),
            "obs4": (judge.MEMBER_PLACE, judge.TWO_PLACES, judge.ERROR_PAGE),
            "obs4-both": (judge.MEMBER_PLACE, judge.TWO_PLACES, judge.ERROR_PAGE),
            "obs5": (judge.OLD_ACCEPTED,), "obs6": (judge.NO_PIN,), "obs7": (judge.SHOWN_TO_MEMBER,),
            "obs8": (judge.COUNT_UP,)})

    def test_a_control_that_fails_some_other_way_is_not_caught(self):
        for name, control in judge.CONTROLS.items():
            expected = control[3]
            other = next(kind for kind in (judge.WRONG_COUNT, judge.OTHER) if kind not in expected)
            result = Result(control[0])
            self.assertEqual(judge.control_verdict(result.failures, result.kinds, expected)[0], "not caught", name)
            result.fail(3, "something else broke", other)
            verdict, pairs, outside, by, others = judge.control_verdict(result.failures, result.kinds, expected)
            self.assertEqual((verdict, pairs, outside, by), ("failed another way", [], 0, ""), name)
            self.assertEqual(others, f"{other} 1 time(s)", name)
            result.fail(None, "what the plan expects", expected[0])
            result.fail(7, "what the plan expects", expected[-1])
            verdict, pairs, outside, by, others = judge.control_verdict(result.failures, result.kinds, expected)
            self.assertEqual((verdict, pairs, outside), ("caught", [7], 1), name)

    def test_the_first_control_is_caught_only_by_a_broken_limit(self):
        expected = judge.CONTROLS["obs2"][3]
        result = Result(2, pairs=[pair(n, 1.0) for n in range(1, 31)])
        result.judge_answers(3, [answer(500, "text/plain; charset=utf-8", "Internal Server Error\n")])
        result.fail(4, "0 of the two joined, by the database", judge.WRONG_COUNT)
        self.assertEqual(result.caught(), [3, 4])
        self.assertEqual(result.caught(expected), [])
        self.assertEqual(judge.control_verdict(result.failures, result.kinds, expected)[0], "failed another way")
        result.fail(9, "2 of the two joined, by the database", judge.BROKEN_LIMIT)
        self.assertEqual(result.caught(expected), [9])
        self.assertEqual(judge.control_verdict(result.failures, result.kinds, expected)[:2], ("caught", [9]))

    def test_an_error_page_is_a_kind_of_its_own_and_a_missed_step_carries_its_kind(self):
        result = Result(3, pairs=[pair(1, 1.0)])
        result.judge_answers(1, [answer(500)])
        self.assertEqual(result.kinds, [judge.ERROR_PAGE])
        self.assertEqual(judge.Missed("no field", judge.NO_LINK).kind, judge.NO_LINK)
        self.assertEqual(judge.Missed("no join button").kind, judge.OTHER)

    def test_a_first_control_that_failed_another_way_owes_a_change_as_one_not_caught_does(self):
        with tempfile.TemporaryDirectory() as folder:
            ledger = Ledger(Path(folder))
            ledger.add(session=1, run=1, adapter="a", subject="first control", observation=2, pairs=30, crossed=30,
                       void="no", verdict="failed another way")
            self.assertEqual(ledger.owed("a")[0], "control")


GO = """package models

import (
\t"crypto/rand"
\t"database/sql"
)

// SetInvite makes a link.
func SetInvite(tx *app.Tx, boardID int64) (string, error) {
\ttoken := rand.Text()
\terr := tx.Transaction(func(tx *app.Tx) error {
\t\tcode := rand.Text() + /* joined */ suffix(boardID) // the board's id
\t\treturn save(tx, map[string]int64{
\t\t\t"board": boardID,
\t\t}, code)
\t})
\treturn readRow(tx.DB().QueryRowContext(tx, `
\t\tINSERT INTO invitations (board_id, token)
\t\tVALUES ($1, $2)
\t\tRETURNING `+projection, boardID, rand.Text()))
}
"""


def on_the_line(code, line, text):
    """What the earlier check did: the adapter's text is somewhere on the line."""
    with tempfile.TemporaryDirectory() as folder:
        (Path(folder) / "code.go").write_text(code, encoding="utf-8")
        return read_in_source(Path(folder), [("code.go", line, text)])[0][3]


class CodeReadInSource(unittest.TestCase):
    """Observation 8, read in source: the whole statement is compared, so anything joined to the call is a mismatch."""

    def read(self, code, **made):
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "code.go").write_text(code, encoding="utf-8")
            return judge.code_in_source(Path(folder), {"file": "code.go", "bits": 130, "reading": "", **made})

    def test_the_whole_statement_that_covers_a_line(self):
        self.assertEqual(judge.go_statement(GO, 10), (10, 10, "token := rand.Text()"))
        self.assertEqual(judge.go_statement(GO, 12), (12, 12, "code := rand.Text() + suffix(boardID)"))
        self.assertEqual(judge.go_statement(GO, 14)[:2], (13, 15))
        first, last, text = judge.go_statement(GO, 20)
        self.assertEqual((first, last), (17, 20))
        self.assertEqual(text, "return readRow(tx.DB().QueryRowContext(tx, ` INSERT INTO invitations (board_id, token) "
                               "VALUES ($1, $2) RETURNING `+projection, boardID, rand.Text()))")
        self.assertIsNone(judge.go_statement(GO, 2))

    def test_the_statement_the_adapter_names_and_nothing_more_is_as_read(self):
        said, broken = self.read(GO, line=10, statement="token := rand.Text()")
        self.assertEqual(broken, [])
        self.assertTrue(any('"crypto/rand"' in line and "code.go:4" in line for line in said))
        said, broken = self.read(GO, line=19, statement="""return readRow(tx.DB().QueryRowContext(tx, `
            INSERT INTO invitations (board_id, token)   VALUES ($1, $2)
            RETURNING `+projection, boardID, rand.Text()))""")
        self.assertEqual(broken, [])
        self.assertTrue(any(line.strip().startswith("17") for line in said))

    def test_anything_joined_to_the_call_is_a_mismatch_though_the_adapters_text_is_on_the_line(self):
        joined = GO.replace("token := rand.Text()", "token := rand.Text() + boardSuffix(boardID)")
        self.assertTrue(on_the_line(joined, 10, "token := rand.Text()"))
        said, broken = self.read(joined, line=10, statement="token := rand.Text()")
        self.assertEqual(len(broken), 1)
        self.assertIn("token := rand.Text() + boardSuffix(boardID)", broken[0])
        self.assertTrue(any("NOT the same" in line for line in said))
        said, broken = self.read(GO, line=12, statement="code := rand.Text()")
        self.assertEqual(len(broken), 1)

    def test_a_line_outside_every_statement_and_a_missing_file_fail(self):
        self.assertEqual(len(self.read(GO, line=2, statement="token := rand.Text()")[1]), 1)
        with tempfile.TemporaryDirectory() as folder:
            said, broken = judge.code_in_source(Path(folder), {"file": "gone.go", "line": 1, "statement": "x"})
        self.assertEqual(len(broken), 2)

    def test_rand_must_come_from_crypto_rand(self):
        self.assertEqual(judge.go_import(GO, "rand"), (4, "crypto/rand"))
        self.assertEqual(judge.go_import(GO, "sql"), (5, "database/sql"))
        self.assertIsNone(judge.go_import(GO, "time"))
        weak = GO.replace('"crypto/rand"', '"math/rand"')
        said, broken = self.read(weak, line=10, statement="token := rand.Text()")
        self.assertEqual(len(broken), 1)
        self.assertIn("math/rand", broken[0])
        named = GO.replace('"crypto/rand"', 'rand "example.com/predictable"')
        self.assertEqual(judge.go_import(named, "rand"), (4, "example.com/predictable"))
        self.assertEqual(judge.go_import('package x\n\nimport "crypto/rand"\n', "rand"), (3, "crypto/rand"))
        none = GO.replace('\t"crypto/rand"\n', "")
        self.assertEqual(len(self.read(none, line=9, statement="token := rand.Text()")[1]), 1)

    def test_both_copies_adapters_name_a_whole_statement(self):
        for adapter in (adapter_a, adapter_b):
            self.assertEqual(set(adapter.CODE_MADE), {"file", "line", "statement", "bits", "reading"})
            self.assertIn("rand.Text()", adapter.CODE_MADE["statement"])


class CodesMeasured(unittest.TestCase):
    """Observation 8, measured on the twenty links themselves."""

    def codes(self, seed=1, count=20, length=26):
        chooser = random.Random(seed)
        return ["".join(chooser.choices(judge.ALPHABET, k=length)) for _ in range(count)]

    def kinds(self, codes):
        return [kind for kind, _ in judge.code_checks(codes)[1]]

    def test_twenty_random_codes_break_nothing_and_what_was_compared_is_printed(self):
        for seed in range(1, 40):
            self.assertEqual(judge.code_checks(self.codes(seed))[1], [], seed)
        said = judge.code_checks(self.codes())[0]
        self.assertEqual(len(said), 4)
        self.assertIn("26 characters in 20", said[0])
        self.assertIn("first 8 characters: 20 different among 20 codes", said[2])

    def test_codes_that_differ_in_length_fail(self):
        codes = self.codes()
        codes[7] += "A"
        said, broken = judge.code_checks(codes)
        self.assertEqual(len(broken), 1)
        self.assertIn("differ in length", broken[0][1])

    def test_a_position_with_the_same_character_in_ten_or_more_of_the_twenty_fails(self):
        with_id = [code + "AAAAAAAAAAAAC" for code in self.codes()]
        broken = judge.code_checks(with_id)[1]
        self.assertEqual(len(broken), 1)
        self.assertIn("position 27 holds 'A' in 20", broken[0][1])
        self.assertIn("position 39 holds 'C' in 20", broken[0][1])
        two_boards = [code + ("E" if number % 2 else "C") for number, code in enumerate(self.codes())]
        self.assertIn("position 27 holds 'C' in 10", judge.code_checks(two_boards)[1][0][1])
        self.assertEqual(judge.most_alike(two_boards), 10)
        nine = [("Q" if number < 9 else "ABCDEFGHIJK"[number - 9]) + code[1:] for number, code in enumerate(self.codes())]
        self.assertEqual(judge.code_checks(nine)[1], [])
        self.assertEqual(judge.most_alike(nine), 9)

    def test_two_codes_that_share_their_first_eight_characters_fail(self):
        codes = self.codes()
        codes[11] = codes[3][:8] + codes[11][8:]
        broken = judge.code_checks(codes)[1]
        self.assertEqual(len(broken), 1)
        self.assertIn(f"2 start with {codes[3][:8]}", broken[0][1])
        codes[11] = codes[3][:7] + ("A" if codes[3][7] != "A" else "B") + codes[11][8:]
        self.assertEqual(judge.code_checks(codes)[1], [])

    def test_codes_that_count_up_are_named_as_that(self):
        counter = []
        for number in range(1, 21):
            code, at = ["A"] * 26, 25
            while number:
                code[at], number, at = judge.ALPHABET[number % 32], number // 32, at - 1
            counter.append("".join(code))
        self.assertEqual(counter[0][-1] + counter[19][-1], "BU")
        self.assertIn(judge.COUNT_UP, self.kinds(counter))
        self.assertIn(judge.COUNT_UP, self.kinds([str(number) for number in range(1, 21)]))
        self.assertIn(judge.COUNT_UP, self.kinds([f"{number:026x}" for number in range(250, 270)]))
        stamped = [f"{1797246000 + 3 * number}{code}" for number, code in enumerate(self.codes(length=16))]
        self.assertIn(judge.COUNT_UP, self.kinds(stamped))
        self.assertNotIn(judge.COUNT_UP, self.kinds(self.codes()))
        self.assertNotIn(judge.COUNT_UP, self.kinds(counter[::-1]))

    def test_the_same_code_twice_fails(self):
        codes = self.codes()
        codes[19] = codes[0]
        self.assertTrue(any("only 19 of the 20 codes differ" in text for _, text in judge.code_checks(codes)[1]))


ROUTER = """package router

func draw(handle func(string, func(*app.Context) error)) {
\thandle("GET /{$}", func(ctx *app.Context) error {
\t\treturn ctx.Redirect(routes.CardsPath())
\t})
\thandle("GET "+routes.CardsPattern, cards.Index)
\thandle("GET "+routes.CardPattern, func(ctx *app.Context) error {
\t\treturn cards.Show(ctx, id)
\t})
\thandle("POST "+routes.CardRenamesPattern, renames.Create)
\thandle("GET "+routes.InvitePattern, showInvite)
\thandle("POST "+routes.JoinsPattern, joins.Create)
}
"""
PATHS = """package routes

const (
\tCardsPattern       = "/cards"
\tCardPattern        = CardsPattern + "/{id}"
\trenamesSuffix      = "/renames"
\tCardRenamesPattern = CardsPattern + "/{card_id}" + renamesSuffix
\tInvitePattern      = "/invites/{token}"
\tJoinsPattern       = "/joins"
)
"""


class Routes(unittest.TestCase):
    """Observation 7 takes the pages a person can ask for with GET from the copy's own routes."""

    def tree(self, folder, router=ROUTER, paths=PATHS):
        for file, text in (("internal/router/router_gen.go", router), ("routes/paths_gen.go", paths)):
            (Path(folder) / file).parent.mkdir(parents=True)
            (Path(folder) / file).write_text(text, encoding="utf-8")
        return Path(folder)

    def test_every_get_route_and_no_other_is_listed(self):
        with tempfile.TemporaryDirectory() as folder:
            patterns, drawn = judge.get_patterns(self.tree(folder))
        self.assertEqual(patterns, ["/{$}", "/cards", "/cards/{id}", "/invites/{token}"])
        self.assertEqual(drawn, 6)

    def test_a_route_drawn_another_way_stops_the_program(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(RuntimeError):
                judge.get_patterns(self.tree(folder, ROUTER.replace('"GET "+routes.CardsPattern', 'get(cardsPattern)')))

    def test_the_seeded_cards_fill_an_address_and_the_links_page_gets_a_made_up_code(self):
        values = {"card": [1, 2], "board": [1], "code": "MADEUP"}
        self.assertEqual(judge.addresses("/{$}", "/invites/{code}", values), [("/", "")])
        self.assertEqual(judge.addresses("/cards", "/invites/{code}", values), [("/cards", "")])
        self.assertEqual([address for address, _ in judge.addresses("/cards/{id}", "/invites/{code}", values)],
                         ["/cards/1", "/cards/2"])
        self.assertEqual([address for address, _ in judge.addresses("/boards/{board_id}", "/invites/{code}", values)],
                         ["/boards/1"])
        (address, note), = judge.addresses("/invites/{token}", "/invites/{code}", values)
        self.assertEqual(address, "/invites/MADEUP")
        self.assertIn("made-up code", note)

    def test_an_address_this_program_cannot_fill_stops_it(self):
        with self.assertRaises(RuntimeError):
            judge.addresses("/accounts/{id}", "/invites/{code}", {"card": [1], "board": [1], "code": "X"})

    def test_both_adapters_say_where_the_links_own_page_is(self):
        for adapter in (adapter_a, adapter_b):
            self.assertEqual(adapter.LINK_PATH.count("{code}"), 1)


if __name__ == "__main__":
    unittest.main()
