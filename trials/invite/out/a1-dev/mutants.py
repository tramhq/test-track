"""Run named unit tests against the program with one rule put back to what it was, or loosened.

Nothing on disk changes: each mutant replaces one function in the loaded module, runs the named
tests and puts the function back. A mutant that no named test fails on is printed as SURVIVED.
"""
import sys
import unittest
from time import time

from trials.invite import judge, test_judge


def run(names):
    suite = unittest.TestSuite()
    for name in names:
        suite.addTests(unittest.defaultTestLoader.loadTestsFromName(name, test_judge))
    result = unittest.TestResult()
    suite.run(result)
    return result


def at_sign_in(self, url):
    # As the program was found: one header, captured the first time it is asked for, sent ever after.
    if not hasattr(self, "_first"):
        self._first = judge.cookie_header(self.page.context.cookies(), url, time())
    return self._first


MUTANTS = [
    ("point 2: a person's Cookie header is the one captured at sign-in", judge.Person, "cookie", at_sign_in,
     ["Cookies.test_a_request_carries_what_the_browser_holds_at_that_moment_not_what_it_held_at_sign_in"]),
    ("point 2: what an answer sets is not given to the browser", judge.Person, "keep", lambda self, url, lines: None,
     ["Cookies.test_what_an_answer_sets_reaches_the_browser_and_the_next_request"]),
    ("point 2: a cookie goes to every path of its host", judge, "path_matches", lambda asked, path: True,
     ["Cookies.test_a_cookie_goes_only_where_its_host_and_path_match_and_while_it_lasts"]),
    ("point 4: a half passes whether or not its replacements took", judge, "half_verdict",
     lambda broken, took, mistold=(): "pass" if not broken and not mistold else "fail",
     ["Measured.test_a_half_passes_only_when_nobody_broke_its_rule_and_every_one_of_its_replacements_took"]),
    ("point 4: a replacement took if the old link let nobody in, whatever the new link did", judge, "not_taken",
     lambda old, new: [f"process {p}" for p, rows in sorted(old.items()) if rows],
     ["Measured.test_a_replacement_took_only_if_the_old_link_let_nobody_in_and_the_new_one_let_a_person_in_through_both"]),
    ("point 4: turned away passes anyone who has no membership row, whatever page they end on", judge,
     "turned_away_broken", lambda name, rows, answer: None if rows == 0 else f"{name} read as {answer}",
     ["Measured.test_turned_away_wants_nobody_let_in_on_a_page_that_says_the_link_does_not_work"]),
    ("point 4: let in passes any member, whatever page they end on", judge, "let_in_broken",
     lambda name, rows, answer: None if rows == 1 else f"{name} has {rows} membership row",
     ["Measured.test_let_in_wants_a_member_who_ends_on_the_board_or_on_a_page_that_says_they_are_on_it"]),
    ("point 4: an answer that is itself a page is not said to be the last page", judge, "shown_by",
     lambda hops, process: "the person's browser asked for the next page",
     ["Measured.test_an_answer_that_is_itself_a_page_is_what_the_person_is_shown_and_there_is_no_later_page"]),
    ("point 3: an answer that is neither is read as refused", judge, "join_answer",
     (lambda real: lambda looks, hops, values: {"neither": "refused"}.get(real(looks, hops, values), real(looks, hops, values)))(judge.join_answer),
     ["JoinAnswered.test_an_answer_that_looks_like_success_with_nothing_behind_it_is_neither"]),
    ("point 3: only a row with a refusal fails", judge, "mistold",
     lambda name, rows, answer: "told wrongly" if rows and answer == "refused" else None,
     ["JoinAnswered.test_no_row_and_anything_but_refused_fails_and_a_row_and_anything_but_accepted_fails"]),
    ("point 1: a row for the person who pressed through process 1 is not looked at", judge, "opened_before",
     lambda presses: [0] if presses.get(0) else [],
     ["OpenedBefore.test_a_membership_row_for_either_person_is_an_old_link_accepted",
      "OpenedBefore.test_pressing_through_one_process_alone_stops_the_program"]),
]

survived = 0
for title, owner, name, mutant, tests in MUTANTS:
    clean = run(tests)
    assert clean.wasSuccessful() and clean.testsRun == len(tests), (title, clean.failures, clean.errors)
    real = getattr(owner, name)
    setattr(owner, name, mutant)
    try:
        result = run(tests)
    finally:
        setattr(owner, name, real)
    failed = [case.id().split(".", 2)[2] for case, _ in result.failures + result.errors]
    survived += not failed
    print(f"{'FAILS' if failed else 'SURVIVED'}  {title}\n    " + ("\n    ".join(failed) if failed else "no named test failed"))
print(f"{len(MUTANTS)} mutants, {survived} survived")
sys.exit(1 if survived else 0)
