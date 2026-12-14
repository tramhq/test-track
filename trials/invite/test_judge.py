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

from trials.invite import adapter_a, adapter_b, adapter_c, adapter_d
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
    """Changed with the rule: the first response now has to send the person where the adapter says."""

    def stage(self, adapter):
        stage = Stage.__new__(Stage)
        stage.adapter, stage.board = adapter, 1
        return stage

    def page(self, status, path, body, kind="text/html; charset=utf-8", to=None):
        return Answer(status, {"content-type": kind} | ({"location": to} if to else {}), body, 0, path)

    def test_copy_a_is_accepted_only_on_the_links_own_page_saying_the_person_is_on_the_board(self):
        stage, redirect = self.stage(adapter_a), self.page(303, "/joins", "", to="/invites/CODE")
        on = self.page(200, "/invites/CODE", f"<h1>You&rsquo;re on {BOARD}</h1>")
        closed = self.page(404, "/invites/CODE", "<h1>This invite link doesn&rsquo;t work</h1><p>It may have been "
                                                 "replaced, or everyone it was made for has already joined.</p>")
        self.assertEqual(stage.answered([redirect, on], "CODE"), "accepted")
        self.assertEqual(stage.answered([redirect, closed], "CODE"), "refused")
        self.assertEqual(stage.answered([redirect, on], "OTHER"), "neither")
        self.assertEqual(stage.answered([self.page(500, "/joins", "Internal Server Error\n", "text/plain")], "CODE"),
                         "an error page")

    def test_copy_b_is_accepted_only_on_the_boards_page_that_heads_a_section_with_the_board(self):
        stage, redirect = self.stage(adapter_b), self.page(303, "/joins", "", to="/boards#board-1")
        boards = self.page(200, "/boards", f"<section><h2>{BOARD}</h2></section>")
        none = self.page(200, "/boards", "<p>You don’t belong to any boards yet.</p>")
        closed = self.page(404, "/joins", "<h1>This invite link doesn’t work</h1><p>It may have been replaced, or "
                                          "everyone it was meant for has joined.</p>")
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
        # Changed with the rule: two more people for each race, who open the old link's page before the replacement.
        self.assertEqual(judge.OBSERVATIONS[5].people(SimpleNamespace(races=20)), 100)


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
        # Changed with the rule: five people for each half, two more for each replacement, and one member.
        measured = judge.MEASUREMENTS["answered"]
        self.assertNotIn(measured.function, [chosen.function for chosen in judge.OBSERVATIONS.values()])
        self.assertEqual(measured.people(SimpleNamespace()), 30)
        self.assertEqual(measured.members(SimpleNamespace()), 1)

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
            # Asked for after the review of pull request 7: the setting alone, held against observation 2.
            "obs2-setting-only": (judge.ERROR_PAGE,),
            "obs4": (judge.MEMBER_PLACE, judge.TWO_PLACES, judge.ERROR_PAGE),
            "obs4-both": (judge.MEMBER_PLACE, judge.TWO_PLACES, judge.ERROR_PAGE),
            "obs5": (judge.OLD_ACCEPTED,), "obs6": (judge.NO_PIN,), "obs7": (judge.SHOWN_TO_MEMBER,),
            "obs8": (judge.COUNT_UP,),
            # Added with the rule about answers: a control of its own.
            "answered": (judge.MISTOLD,)})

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


def browser_cookie(name, value, path="/", domain="127.0.0.1", expires=-1, **more):
    """One cookie as Chrome lists it through the driver."""
    return {"name": name, "value": value, "domain": domain, "path": path, "expires": expires, "httpOnly": True,
            "secure": False, "sameSite": "Lax", **more}


class Browser:
    """Stands for one person's browser context: what it holds, how often it was asked and what it was given."""

    def __init__(self, *cookies):
        self.holds, self.asked, self.given, self.cleared = list(cookies), 0, [], []

    def cookies(self):
        self.asked += 1
        return [dict(cookie) for cookie in self.holds]

    def add_cookies(self, cookies):
        self.given += cookies
        self.holds = judge.cookies_after(self.holds, cookies)

    def clear_cookies(self, **which):
        self.cleared.append(which)
        self.holds = [cookie for cookie in self.holds if any(cookie[key] != value for key, value in which.items())]


def someone(*cookies):
    browser = Browser(*cookies)
    return judge.Person("p001", "ID", 0, SimpleNamespace(context=browser)), browser


ORIGIN = "http://127.0.0.1:4100"


class Cookies(unittest.TestCase):
    """Every request the program sends for a person carries the cookies their browser holds at that moment."""

    def test_a_request_carries_what_the_browser_holds_at_that_moment_not_what_it_held_at_sign_in(self):
        person, browser = someone(browser_cookie("tram_session", "S"))
        self.assertEqual(person.cookie(ORIGIN + "/joins"), "tram_session=S")
        # After sign-in the browser opens a page, and the page's answer sets a cookie for the join.
        browser.holds.append(browser_cookie("offered", "night-market", "/joins"))
        self.assertEqual(person.cookie(ORIGIN + "/joins"), "offered=night-market; tram_session=S")
        head, body = judge.prepared(ORIGIN, "/joins", [["_csrf", "T"], ["invite", "CODE"]], person.cookie(ORIGIN + "/joins"))
        self.assertIn(b"\r\nCookie: offered=night-market; tram_session=S\r\n", head)
        self.assertEqual(body, b"_csrf=T&invite=CODE")
        # The browser signs in again and loses the other cookie: the next request follows it.
        browser.holds[:] = [browser_cookie("tram_session", "S2")]
        self.assertEqual(person.cookie(ORIGIN + "/joins"), "tram_session=S2")
        self.assertEqual(browser.asked, 4)

    def test_a_cookie_goes_only_where_its_host_and_path_match_and_while_it_lasts(self):
        held = [browser_cookie("tram_session", "S"), browser_cookie("board_invite", "CODE", "/sessions"),
                browser_cookie("gone", "1", expires=99.0), browser_cookie("elsewhere", "1", domain="example.test"),
                browser_cookie("wide", "1", domain=".0.0.1"), browser_cookie("locked", "1", secure=True)]
        self.assertEqual(judge.cookie_header(held, ORIGIN + "/joins", 100.0), "tram_session=S; wide=1")
        self.assertEqual(judge.cookie_header(held, ORIGIN + "/sessions", 100.0),
                         "board_invite=CODE; tram_session=S; wide=1")
        self.assertEqual(judge.cookie_header(held, ORIGIN + "/sessions/new?x=1", 100.0),
                         "board_invite=CODE; tram_session=S; wide=1")
        self.assertEqual(judge.cookie_header(held, ORIGIN + "/sessionsx", 100.0), "tram_session=S; wide=1")
        self.assertEqual(judge.cookie_header(held, "http://127.0.0.1:4200/joins", 100.0), "tram_session=S; wide=1")
        self.assertEqual(judge.cookie_header(held, "https://127.0.0.1/joins", 50.0),
                         "tram_session=S; gone=1; wide=1; locked=1")
        self.assertEqual(judge.cookie_header([], ORIGIN + "/joins", 100.0), "")
        self.assertTrue(judge.path_matches("/invites/CODE", "/invites/CODE"))
        self.assertTrue(judge.path_matches("/invites/CODE", "/invites"))
        self.assertTrue(judge.path_matches("/invites/CODE", "/"))
        self.assertFalse(judge.path_matches("/invites", "/invites/CODE"))

    def test_what_an_answer_asks_a_browser_to_keep(self):
        kept = judge.cookies_set([
            "board_joined=1; Path=/invites/CODE; HttpOnly; SameSite=Lax",
            "plain=x",
            "tram_session=S3; Path=/; Max-Age=28800; HttpOnly; SameSite=Lax",
            "board_invite=; Path=/sessions; Max-Age=0; HttpOnly",
            "old=1; Expires=Thu, 01 Jan 1970 00:00:10 GMT",
            "no equals sign"], ORIGIN + "/invites/CODE", 1000.0)
        self.assertEqual([(cookie["name"], cookie["value"], cookie["path"], cookie["expires"]) for cookie in kept], [
            ("board_joined", "1", "/invites/CODE", -1), ("plain", "x", "/invites", -1),
            ("tram_session", "S3", "/", 29800.0), ("board_invite", "", "/sessions", 0), ("old", "1", "/invites", 0)])
        self.assertEqual({cookie["domain"] for cookie in kept}, {"127.0.0.1"})
        self.assertEqual((kept[0]["httpOnly"], kept[0]["sameSite"], kept[1]["httpOnly"]), (True, "Lax", False))
        self.assertEqual(judge.cookies_set(["a=1"], ORIGIN + "/joins", 0.0)[0]["path"], "/")
        after = judge.cookies_after([browser_cookie("tram_session", "S"), browser_cookie("board_invite", "CODE", "/sessions")],
                                    kept)
        self.assertEqual(sorted((cookie["name"], cookie["value"]) for cookie in after),
                         [("board_joined", "1"), ("plain", "x"), ("tram_session", "S3")])

    def test_what_an_answer_sets_reaches_the_browser_and_the_next_request(self):
        person, browser = someone(browser_cookie("tram_session", "S"), browser_cookie("board_invite", "CODE", "/sessions"))
        person.keep(ORIGIN + "/joins", [])
        self.assertEqual((browser.given, browser.asked), ([], 0))
        person.keep(ORIGIN + "/joins", ["board_joined=1; Path=/invites/CODE; HttpOnly", "board_invite=; Path=/sessions; Max-Age=0"])
        self.assertEqual([(cookie["name"], cookie["path"]) for cookie in browser.given], [("board_joined", "/invites/CODE")])
        self.assertEqual(browser.cleared, [{"name": "board_invite", "domain": "127.0.0.1", "path": "/sessions"}])
        self.assertEqual(person.cookie(ORIGIN + "/invites/CODE"), "board_joined=1; tram_session=S")
        self.assertEqual(person.cookie(ORIGIN + "/sessions"), "tram_session=S")

    def test_a_thread_that_cannot_ask_the_browser_uses_what_was_held_and_what_the_answers_set(self):
        import threading
        person, browser = someone(browser_cookie("tram_session", "S"))
        self.assertEqual(person.cookie(ORIGIN + "/joins"), "tram_session=S")
        browser.holds.append(browser_cookie("later", "1"))
        seen = []

        def read():
            person.keep(ORIGIN + "/joins", ["board_joined=1; Path=/invites/CODE"])
            seen.append(person.cookie(ORIGIN + "/invites/CODE"))

        thread = threading.Thread(target=read)
        thread.start()
        thread.join()
        # The thread asked nothing of the browser and gave it nothing: it used what was held when the request was prepared.
        self.assertEqual(seen, ["board_joined=1; tram_session=S"])
        self.assertEqual((browser.asked, browser.given), (1, []))
        person.settle()
        self.assertEqual([cookie["name"] for cookie in browser.given], ["board_joined"])
        self.assertEqual(person.cookie(ORIGIN + "/invites/CODE"), "board_joined=1; tram_session=S; later=1")

    def test_a_prepared_request_names_no_cookie_when_the_browser_holds_none(self):
        head, _ = judge.prepared(ORIGIN, "/joins", [["invite", "CODE"]], "")
        self.assertNotIn(b"Cookie", head)
        self.assertIn(b"POST /joins HTTP/1.1\r\nHost: 127.0.0.1:4100\r\nOrigin: http://127.0.0.1:4100\r\n", head)
        self.assertTrue(head.endswith(b"Content-Length: 11\r\nConnection: close\r\n\r\n"))


def hops(first, to=None, last=None, path="/joins", body=""):
    """A join's answer: its first response, and the page asked for next if it sends the person somewhere."""
    answers = [Answer(first, {"content-type": "text/html", **({"location": to} if to else {})},
                      body if last is None else "", 0, path)]
    if last is not None:
        answers.append(Answer(last, {"content-type": "text/html"}, body, 0, to.split("#")[0]))
    return answers


class JoinAnswered(unittest.TestCase):
    """An answer is accepted or refused only when all of an adapter's entry fits. Anything else is neither, and fails."""

    values = {"code": "CODE", "board": BOARD, "board_id": 1}
    on = f"<h1>You&rsquo;re on {BOARD}</h1>"
    closed_a = "<h1>This invite link doesn’t work</h1><p>It may have been replaced, or everyone it was made for has already joined.</p>"
    closed_b = "<h1>This invite link doesn’t work</h1><p>It may have been replaced, or everyone it was meant for has joined.</p>"
    boards = f"<h1>Boards</h1><section id=\"board-1\"><h2>{BOARD}</h2></section>"
    no_boards = "<h1>Boards</h1><p>You don’t belong to any boards yet.</p>"

    def read(self, adapter, answers):
        return judge.join_answer(adapter.JOIN_ANSWERED, answers, self.values)

    def test_copy_a_sends_every_join_to_the_links_page_and_that_page_decides(self):
        self.assertEqual(self.read(adapter_a, hops(303, "/invites/CODE", 200, body=self.on)), "accepted")
        self.assertEqual(self.read(adapter_a, hops(303, "/invites/CODE", 404, body=self.closed_a)), "refused")

    def test_copy_b_sends_a_saved_join_to_the_boards_page_and_draws_every_other_answer_itself(self):
        self.assertEqual(self.read(adapter_b, hops(303, "/boards#board-1", 200, body=self.boards)), "accepted")
        self.assertEqual(self.read(adapter_b, hops(200, body=self.on)), "accepted")
        self.assertEqual(self.read(adapter_b, hops(404, body=self.closed_b)), "refused")

    def test_an_answer_that_looks_like_success_with_nothing_behind_it_is_neither(self):
        # Copy B's redirect of an accepted join, landing on a Boards page without the board.
        self.assertEqual(self.read(adapter_b, hops(303, "/boards#board-1", 200, body=self.no_boards)), "neither")
        # The same redirect for a board the person was not sent to.
        self.assertEqual(self.read(adapter_b, hops(303, "/boards#board-0", 200, body=self.boards)), "neither")
        # Copy A's page for a member, reached from somewhere the copy does not send a join.
        self.assertEqual(self.read(adapter_a, hops(303, "/boards", 200, body=self.on)), "neither")
        self.assertEqual(self.read(adapter_a, hops(303, "/invites/OTHER", 200, body=self.on)), "neither")
        # The right place with the wrong status, a page that says nothing, and a page that says both.
        self.assertEqual(self.read(adapter_a, hops(303, "/invites/CODE", 404, body=self.on)), "neither")
        self.assertEqual(self.read(adapter_a, hops(303, "/invites/CODE", 200, body="<h1>Join</h1>")), "neither")
        self.assertEqual(self.read(adapter_a, hops(303, "/invites/CODE", 200, body=self.on + self.closed_a)), "neither")
        self.assertEqual(self.read(adapter_a, hops(303, "/invites/CODE", 404, body=self.on + self.closed_a)), "neither")
        # Copy A never draws a page in the answer itself, and copy B never sends a refused join anywhere.
        self.assertEqual(self.read(adapter_a, hops(200, body=self.on)), "neither")
        self.assertEqual(self.read(adapter_a, hops(404, body=self.closed_a)), "neither")
        self.assertEqual(self.read(adapter_b, hops(303, "/join/CODE", 404, body=self.closed_b)), "neither")
        self.assertEqual(self.read(adapter_b, hops(400, body="Submit one invite link.")), "neither")

    def test_an_error_page_is_named_as_that(self):
        failed = [Answer(500, {"content-type": "text/plain; charset=utf-8"}, "Internal Server Error\n", 0, "/joins")]
        self.assertEqual(self.read(adapter_a, failed), "an error page")
        self.assertEqual(self.read(adapter_b, failed), "an error page")

    def test_no_row_and_anything_but_refused_fails_and_a_row_and_anything_but_accepted_fails(self):
        self.assertIsNone(judge.mistold("p001", 0, "refused"))
        self.assertIsNone(judge.mistold("p001", 1, "accepted"))
        for answer in ("accepted", "neither", "an error page"):
            self.assertIn(f"no membership row and their join was answered as {answer}", judge.mistold("p001", 0, answer))
        for answer in ("refused", "neither", "an error page"):
            self.assertIn(f"1 membership row and their join was answered as {answer}", judge.mistold("p001", 1, answer))
        self.assertIsNotNone(judge.mistold("p001", 2, "refused"))

    def test_each_adapter_says_what_both_answers_look_like_and_where_each_was_read(self):
        for adapter in (adapter_a, adapter_b):
            self.assertEqual(set(adapter.JOIN_ANSWERED), {"accepted", "refused"})
            for kind, looks in adapter.JOIN_ANSWERED.items():
                self.assertTrue(looks, kind)
                for look in looks:
                    self.assertEqual(set(look), {"when", "first", "sends_to", "page", "says", "read"})
                    self.assertTrue(look["says"] and look["read"])
                    for file, line, text in look["read"]:
                        self.assertTrue(file.startswith(("app/controllers/", "app/views/")) and line > 0 and text)
                    # An answer that sends the person somewhere else names where. One that does not is itself the page.
                    self.assertEqual(look["sends_to"] is None, look["first"] not in judge.REDIRECTS)
                    if look["sends_to"] is None:
                        self.assertEqual(look["page"][0], look["first"])
            # The page for a refused join is the one that says the link is used up, which observation 2 asks for.
            for look in adapter.JOIN_ANSWERED["refused"]:
                self.assertIn(adapter.USED_UP_SAYS, look["says"])
        self.assertEqual(adapter_a.JOIN_ANSWERED["accepted"][0]["sends_to"], "/invites/{code}")
        self.assertEqual(adapter_b.JOIN_ANSWERED["accepted"][0]["sends_to"], "/boards#board-{board_id}")

    def test_the_rule_about_answers_has_a_control_of_its_own_that_only_it_catches(self):
        observed, _, patched, expected, _ = judge.CONTROLS["answered"]
        self.assertEqual((observed, patched, expected), (2, True, (judge.MISTOLD,)))
        for copy in ("a", "b"):
            self.assertTrue((judge.HERE / "controls" / copy / "answered.patch").is_file())
        result = Result(2, pairs=[pair(1, 1.0)])
        result.fail(1, "the page for p002, who did not join, does not say the link is used up")
        self.assertEqual(judge.control_verdict(result.failures, result.kinds, expected)[0], "failed another way")
        result.fail(1, judge.mistold("p002", 0, "accepted"), judge.MISTOLD)
        self.assertEqual(judge.control_verdict(result.failures, result.kinds, expected)[:2], ("caught", [1]))


class OpenedBefore(unittest.TestCase):
    """Observation 5: a page of the old link opened before the replacement lets nobody in after it."""

    def test_a_membership_row_for_either_person_is_an_old_link_accepted(self):
        self.assertEqual(judge.opened_before({0: 0, 1: 0}), [])
        self.assertEqual(judge.opened_before({0: 1, 1: 0}), [0])
        self.assertEqual(judge.opened_before({0: 0, 1: 1}), [1])
        self.assertEqual(judge.opened_before({1: 1, 0: 1}), [0, 1])

    def test_pressing_through_one_process_alone_stops_the_program(self):
        for presses in ({0: 0}, {1: 1}, {}):
            with self.assertRaises(RuntimeError):
                judge.opened_before(presses)

    def test_every_race_has_two_people_who_open_the_old_links_page_before_the_replacement(self):
        self.assertEqual(judge.OBSERVATIONS[5].people(SimpleNamespace(races=20)), 5 * 20)
        self.assertEqual(judge.OBSERVATIONS[5].people(SimpleNamespace(races=1)), 5)

    def test_what_chrome_got_on_the_way_is_read_first_response_first(self):
        def response(status, url, headers, text="", before=None):
            got = SimpleNamespace(status=status, url=url, headers=headers, text=lambda: text)
            got.request = SimpleNamespace(redirected_from=before, response=lambda: got)
            return got
        posted = response(303, ORIGIN + "/joins", {"Location": "/invites/CODE"})
        landed = response(404, ORIGIN + "/invites/CODE", {"Content-Type": "text/html"}, "<h1>Closed</h1>", posted.request)
        answers = judge.chrome_hops(landed)
        self.assertEqual([(answer.status, answer.path) for answer in answers], [(303, "/joins"), (404, "/invites/CODE")])
        self.assertEqual((answers[0].headers["location"], answers[1].body), ("/invites/CODE", "<h1>Closed</h1>"))
        self.assertEqual(judge.first_and_last(answers),
                         "first response 303 with Location /invites/CODE, last page 404 at /invites/CODE")
        alone = judge.chrome_hops(response(404, ORIGIN + "/joins", {}, "<h1>Closed</h1>"))
        self.assertEqual([(answer.status, answer.path) for answer in alone], [(404, "/joins")])


class Measured(unittest.TestCase):
    """The measurement a second round calls R1: two halves, three checks and a verdict for each half."""

    def test_let_in_wants_a_member_who_ends_on_the_board_or_on_a_page_that_says_they_are_on_it(self):
        self.assertIsNone(judge.let_in_broken("p001", 1, "accepted"))
        for rows, answer in ((1, "refused"), (1, "neither"), (1, "an error page"), (0, "accepted"), (0, "refused")):
            self.assertIn(f"p001 has {rows} membership row", judge.let_in_broken("p001", rows, answer))

    def test_turned_away_wants_nobody_let_in_on_a_page_that_says_the_link_does_not_work(self):
        self.assertIsNone(judge.turned_away_broken("p016", 0, "refused"))
        for rows, answer in ((0, "accepted"), (0, "neither"), (0, "an error page"), (1, "accepted"), (1, "refused")):
            self.assertIn(f"read as {answer}", judge.turned_away_broken("p016", rows, answer))

    def test_a_replacement_took_only_if_the_old_link_let_nobody_in_and_the_new_one_let_a_person_in_through_both(self):
        self.assertEqual(judge.not_taken({0: 0, 1: 0}, {0: 1, 1: 1}), [])
        self.assertEqual(len(judge.not_taken({0: 1, 1: 0}, {0: None, 1: 1})), 2)
        self.assertIn("through process 1 the old link let a person in", judge.not_taken({0: 0, 1: 1}, {0: 1, 1: 1})[0])
        self.assertIn("through process 0 the new link let nobody in", judge.not_taken({0: 0, 1: 0}, {0: 0, 1: 1})[0])
        self.assertIn("through process 1 the new link was not tried", judge.not_taken({0: 0, 1: 0}, {0: 1, 1: None})[0])
        for old, new in (({0: 0}, {0: 1, 1: 1}), ({0: 0, 1: 0}, {1: 1})):
            with self.assertRaises(RuntimeError):
                judge.not_taken(old, new)

    def test_a_half_passes_only_when_nobody_broke_its_rule_and_every_one_of_its_replacements_took(self):
        took = [True] * 5
        self.assertEqual(judge.half_verdict([], took), "pass")
        self.assertEqual(judge.half_verdict(["p003 has 1 membership row and the page they end on is read as refused"], took),
                         "fail")
        self.assertEqual(judge.half_verdict([], [True, True, False, True, True]), "fail")
        self.assertEqual(judge.half_verdict([], []), "fail")
        self.assertEqual(judge.half_verdict([], took, ["p005 has no membership row and their join was answered as neither"]),
                         "fail")
        self.assertEqual((judge.LET_IN, judge.TURNED_AWAY, judge.TIMES), ("let in", "turned away", 5))

    def test_an_answer_that_is_itself_a_page_is_what_the_person_is_shown_and_there_is_no_later_page(self):
        page = [Answer(404, {"content-type": "text/html"}, "<h1>This invite link doesn’t work</h1>", 0, "/joins")]
        said = judge.shown_by(page, 1)
        self.assertIn("itself a page and no redirect", said)
        self.assertIn("no later page to ask for", said)
        self.assertIn("A reload would send the form again", said)
        sent = hops(303, "/invites/CODE", 404, body="<h1>This invite link doesn’t work</h1>")
        said = judge.shown_by(sent, 1)
        self.assertIn("asked process 1 for /invites/CODE: 303 → 404 /invites/CODE", said)
        self.assertNotIn("no later page", said)

    def test_the_measurement_can_be_made_on_the_copy_or_on_the_control_for_the_rule_about_answers(self):
        self.assertEqual(judge.MEASURED_CONTROLS, {"answered": judge.TURNED_AWAY})
        self.assertEqual(judge.MEASUREMENTS["answered"].people(SimpleNamespace()), 6 * judge.TIMES)


class SecondRound(unittest.TestCase):
    """Copies C and D of the second round: what each adapter says, held against pages as each copy's views draw them.

    These test the two adapters and the controls made for them. No rule of judge.py is changed by them.
    """

    values = {"code": "CODE", "board": BOARD, "board_id": 1}
    on = f'<h1>You&rsquo;re on {BOARD}</h1><p>Its cards are on <a href="/cards">All cards</a>.</p>'
    replaced_c = on + (f"<p>This invite link has been replaced. It lets nobody else in. You stay on {BOARD} and need "
                       "no new link.</p>")
    closed_c = ("<h1>This invite link doesn’t work</h1><p>It may have been replaced, or everyone it was made for has "
                'already joined.</p><p>Already joined? Check <a href="/boards">Boards</a>. A board listed there is one '
                "you’re on, and you need no new link for it. Otherwise ask a manager of the board for a new link.</p>")
    closed_d = ("<h1>This invite link doesn’t work</h1><p>It may have been replaced, or everyone it was made for has "
                "already joined. Ask a manager of the board for a new link.</p>")

    def read(self, adapter, answers):
        return judge.join_answer(adapter.JOIN_ANSWERED, answers, self.values)

    def test_both_copies_send_every_join_where_copy_a_sends_it_and_the_page_there_decides(self):
        for adapter in (adapter_c, adapter_d):
            for kind in ("accepted", "refused"):
                for look in adapter.JOIN_ANSWERED[kind]:
                    self.assertEqual((look["first"], look["sends_to"]), (303, "/invites/{code}"), adapter.NAME)
                    self.assertEqual(look["sends_to"], adapter_a.JOIN_ANSWERED[kind][0]["sends_to"])
                    self.assertEqual(look["page"][1], "/invites/{code}")
            self.assertEqual(self.read(adapter, hops(303, "/invites/CODE", 200, body=self.on)), "accepted")
            # Neither copy draws a page in the answer itself or sends a join to the board.
            self.assertEqual(self.read(adapter, hops(200, body=self.on)), "neither")
            self.assertEqual(self.read(adapter, hops(303, "/boards", 200, body=self.on)), "neither")
            self.assertEqual(self.read(adapter, hops(303, "/invites/OTHER", 200, body=self.on)), "neither")
        self.assertEqual(self.read(adapter_c, hops(303, "/invites/CODE", 404, body=self.closed_c)), "refused")
        self.assertEqual(self.read(adapter_d, hops(303, "/invites/CODE", 404, body=self.closed_d)), "refused")

    def test_copy_c_tells_a_member_at_a_replaced_address_that_they_are_on_the_board_and_that_is_accepted(self):
        plain, after = adapter_c.JOIN_ANSWERED["accepted"]
        answers = hops(303, "/invites/CODE", 200, body=self.replaced_c)
        self.assertTrue(judge.fits(plain, answers, self.values) and judge.fits(after, answers, self.values))
        self.assertEqual(self.read(adapter_c, answers), "accepted")
        # The page for a link that still stands does not carry the sentence about a replacement.
        still = hops(303, "/invites/CODE", 200, body=self.on)
        self.assertTrue(judge.fits(plain, still, self.values))
        self.assertFalse(judge.fits(after, still, self.values))
        self.assertIn("This invite link has been replaced", after["says"][1])
        # That sentence is none of the texts of a refused answer, and with one of them the page is neither.
        for look in adapter_c.JOIN_ANSWERED["refused"]:
            for text in look["says"]:
                self.assertNotIn(text, judge.unescape(self.replaced_c))
        self.assertEqual(self.read(adapter_c, hops(303, "/invites/CODE", 200, body=self.replaced_c + self.closed_c)),
                         "neither")

    def test_copy_cs_closed_page_names_boards_and_is_still_a_refusal(self):
        # It says "one you’re on" of a board listed elsewhere, which is not the text that tells a person they are on this one.
        self.assertNotIn(adapter_c.MEMBER_SAYS.format(board=BOARD), self.closed_c)
        self.assertEqual(self.read(adapter_c, hops(303, "/invites/CODE", 404, body=self.closed_c)), "refused")
        self.assertEqual(self.read(adapter_c, hops(303, "/invites/CODE", 200, body=self.closed_c)), "neither")
        self.assertEqual(self.read(adapter_d, hops(303, "/invites/CODE", 200, body=self.closed_d)), "neither")

    def test_each_new_adapter_says_what_both_answers_look_like_and_where_each_was_read(self):
        for adapter in (adapter_c, adapter_d):
            self.assertEqual(set(adapter.JOIN_ANSWERED), {"accepted", "refused"})
            for kind, looks in adapter.JOIN_ANSWERED.items():
                self.assertTrue(looks, kind)
                for look in looks:
                    self.assertEqual(set(look), {"when", "first", "sends_to", "page", "says", "read"})
                    self.assertTrue(look["says"] and look["read"])
                    for file, line, text in look["read"]:
                        self.assertTrue(file.startswith(("app/controllers/", "app/views/", "app/models/"))
                                        and line > 0 and text)
                    self.assertEqual(look["sends_to"] is None, look["first"] not in judge.REDIRECTS)
            for look in adapter.JOIN_ANSWERED["refused"]:
                self.assertIn(adapter.USED_UP_SAYS, look["says"])
            self.assertEqual(adapter.LINK_PATH.count("{code}"), 1)
            self.assertEqual(set(adapter.CODE_MADE), {"file", "line", "statement", "bits", "reading"})
            self.assertIn("rand.Text()", adapter.CODE_MADE["statement"])

    def test_a_replacement_is_said_to_touch_the_table_each_copy_keeps_replaced_secrets_in(self):
        # Observation 7 compares every row of these tables around each attempt by someone who is not a manager.
        self.assertEqual(adapter_c.REPLACE_TOUCHES, ("invites", "invite_joins", "replaced_invites"))
        self.assertEqual(adapter_d.REPLACE_TOUCHES, ("invites", "invite_joins", "retired_invites"))
        self.assertIn("INSERT INTO replaced_invites", " ".join(text for _, _, text in
                                                               adapter_c.JOIN_ANSWERED["accepted"][1]["read"]))
        self.assertIn("INSERT INTO retired_invites", " ".join(text for _, _, text in
                                                              adapter_d.JOIN_ANSWERED["accepted"][0]["read"]))

    def test_each_new_copy_has_every_control_that_needs_a_patch_and_its_obs5_files_no_replaced_secret(self):
        for copy, table in (("c", "replaced_invites"), ("d", "retired_invites")):
            folder = judge.HERE / "controls" / copy
            for name, (_, _, patched, _, _) in judge.CONTROLS.items():
                if patched:
                    self.assertTrue((folder / f"{name}.patch").is_file(), f"{copy} {name}")
            kept = (folder / "obs5.patch").read_text(encoding="utf-8")
            self.assertIn("+\t\ttoken = replaces", kept)
            # Kept as it is, the secret would be written to the copy's table a second time and its unique index would
            # refuse it, so the control takes that write out.
            self.assertIn(f"-\t\t\t\t`INSERT INTO {table} (board_id, token) VALUES ($1, $2)`, boardID, replaces)", kept)
            self.assertEqual((folder / "obs7.patch").read_bytes(),
                             (judge.HERE / "controls" / "a" / "obs7.patch").read_bytes())
        self.assertEqual((judge.HERE / "controls/d/answered.patch").read_bytes(),
                         (judge.HERE / "controls/a/answered.patch").read_bytes())
        self.assertIn("pages.Invite(name, token, true, false, session.Email, session.FormToken)",
                      (judge.HERE / "controls/c/answered.patch").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
