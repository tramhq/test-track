"""Break one part of a small valid handoff at a time. Each must fail for its own reason."""

import importlib.machinery
import importlib.util
import os
import subprocess
import tempfile
import re
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
loader = importlib.machinery.SourceFileLoader("check_handoff", str(HERE / "check-handoff"))
spec = importlib.util.spec_from_loader("check_handoff", loader)
check_handoff = importlib.util.module_from_spec(spec)
loader.exec_module(check_handoff)

TRAM = "48de5321250d36b72c17d9c306bd8b9286251962"
QUIET = "0+tester@users.noreply.github.com"
INBOX = "mara@example.test"
NEXT = "# Next\n\n" + "".join(f"## {name}\n\nNothing.\n\n" for name in check_handoff.NEXT_SECTIONS)


def short(commit):
    """The shortest citation of a commit that the checker reads as a hash.

    It skips a token with no letter or no digit, so that a date or a word is
    never taken for a commit. About one new commit in thirty has seven
    leading characters like that. Citing those seven would make these tests
    pass or fail by the minute they ran.
    """
    for length in range(7, len(commit) + 1):
        if re.search("[a-f]", commit[:length]) and re.search("[0-9]", commit[:length]):
            return commit[:length]
    raise AssertionError(commit)


class Handoff(unittest.TestCase):
    def setUp(self):
        # The checker reads who this machine would commit as. Give every test
        # a machine that has not been told, whatever the one running them holds.
        told = ("GIT_AUTHOR_EMAIL", "GIT_COMMITTER_EMAIL", "EMAIL")
        bare = {name: value for name, value in os.environ.items()
                if name not in told and not name.startswith("GIT_CONFIG_")}
        bare.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
        machine = mock.patch.dict(os.environ, bare, clear=True)
        machine.start()
        self.addCleanup(machine.stop)
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.git("init", "-q", "-b", "main")
        self.write("VISION.md", "# Why\n")
        self.write("AGENTS.md", "# Working\n\nRead [the handoff](NEXT.md#in-flight).\n")
        self.write("NEXT.md", NEXT)
        self.write("LOG.md", "# Log\n\n## 2026-12-13 · Began\n\n## 2026-12-14 · Went on\n")
        self.write("BASELINES.md", "# Baselines\n\n| Pin | Revision |\n| --- | --- |\n"
                   f"| Tram pin | `{TRAM[:12]}` |\n\n## External revisions\n\n* Tram `{TRAM}`\n")
        self.write("findings/README.md", "# Findings\n")
        self.write("findings/upstream.md", "# For Tram\n")
        self.write("bin/try-tram", f"module=x\nrevision={TRAM}\n")
        self.write("board/go.mod", "module example.com/board\n\n"
                   f"require github.com/tramhq/tram v0.0.0-20261213164257-{TRAM[:12]}\n")
        self.first = self.commit("start")

    def git(self, *args):
        done = subprocess.run(
            ["git", "-C", str(self.root), "-c", "user.name=Test", "-c", f"user.email={QUIET}",
             "-c", "commit.gpgsign=false", *args], capture_output=True, text=True, check=True)
        return done.stdout.strip()

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def commit(self, message):
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", message)
        return self.git("rev-parse", "HEAD")

    def problems(self):
        return check_handoff.check(self.root)[0]

    def assert_one(self, fragment):
        found = self.problems()
        self.assertEqual(len(found), 1, found)
        self.assertIn(fragment, found[0])

    def test_valid_handoff_passes_and_reports_what_it_checked(self):
        self.write("NEXT.md", NEXT + f"Board `{short(self.first)}` uses Tram `{TRAM[:12]}`.\n")
        problems, summary = check_handoff.check(self.root)
        self.assertEqual(problems, [])
        self.assertIn("1 cited commits in history, 1 registered outside revisions", summary)
        self.assertIn(TRAM[:12], summary)
        self.assertIn("1 commits with no-reply addresses only", summary)

    def test_missing_page(self):
        (self.root / "LOG.md").unlink()
        self.assert_one("LOG.md: missing")

    def test_handoff_without_a_place_for_unfinished_work(self):
        self.write("NEXT.md", NEXT.replace("## In flight\n", "## Later\n"))
        found = self.problems()
        self.assertTrue(any("'## In flight'" in problem for problem in found), found)

    def test_link_to_a_missing_page(self):
        self.write("VISION.md", "# Why\n\nSee [the plan](trials/quiet/README.md).\n")
        self.assert_one("leads nowhere")

    def test_link_to_a_missing_heading(self):
        self.write("VISION.md", "# Why\n\nSee [unfinished work](NEXT.md#in-flght).\n")
        self.assert_one("no heading #in-flght")

    def test_link_inside_a_code_block_is_not_followed(self):
        self.write("VISION.md", "# Why\n\n```\n[x](nowhere.md)\n```\n")
        self.assertEqual(self.problems(), [])

    def test_commit_left_on_an_unmerged_branch(self):
        self.git("checkout", "-q", "-b", "trial")
        self.write("trial.txt", "evidence\n")
        stranded = self.commit("trial evidence")
        self.git("checkout", "-q", "main")
        self.write("NEXT.md", NEXT + f"Start from `{short(stranded)}`.\n")
        self.assert_one("not in this branch's history")

    def test_recipe_in_a_code_block_cites_a_stranded_commit(self):
        self.git("checkout", "-q", "-b", "trial")
        self.write("trial.txt", "evidence\n")
        stranded = self.commit("trial evidence")
        self.git("checkout", "-q", "main")
        self.write("NEXT.md", NEXT + f"```sh\ngit archive {short(stranded)} board\n```\n")
        self.assert_one("not in this branch's history")

    def test_unregistered_outside_revision(self):
        self.write("NEXT.md", NEXT + "Compare with Fizzy `64df0b6fdd34`.\n")
        self.assert_one("neither a commit here nor listed")

    def test_shallow_clone_cannot_answer(self):
        self.write("NEXT.md", NEXT + f"Start from `{short(self.first)}`.\n")
        self.commit("cite the start")
        shallow = self.root / "shallow"
        subprocess.run(["git", "clone", "-q", "--depth", "1", f"file://{self.root}", str(shallow)], check=True)
        with self.assertRaises(check_handoff.Inconclusive):
            check_handoff.check(shallow)

    def test_pin_changed_in_one_place_only(self):
        self.write("board/go.mod", "module example.com/board\n\n"
                   "require github.com/tramhq/tram v0.0.0-20261213202332-46ec0ae78252\n")
        found = self.problems()
        self.assertTrue(any("Tram pin disagrees" in problem for problem in found), found)

    def test_log_entry_out_of_order(self):
        self.write("LOG.md", "# Log\n\n## 2026-12-14 · Later\n\n## 2026-12-13 · Earlier\n")
        self.assert_one("follows a later one")

    def test_log_without_a_dated_entry(self):
        self.write("LOG.md", "# Log\n\nNotes.\n")
        self.assert_one("no dated entry")

    def test_finding_the_front_page_does_not_link(self):
        self.write("findings/001-pins.md", "# Pins\n\n## Limits\n")
        self.write("findings/002-titles.md", "# Titles\n")
        self.write("README.md", "| 1 | [Who sees a pin?](findings/001-pins.md#limits) |\n\n"
                   "```\n[x](findings/002-titles.md)\n```\n")
        self.assert_one("README.md: no link to findings/002-titles.md")

    def test_front_page_that_links_every_finding(self):
        self.write("findings/001-pins.md", "# Pins\n\n## Limits\n")
        self.write("README.md", "| 1 | [Who sees a pin?](findings/001-pins.md#limits) |\n")
        self.assertEqual(self.problems(), [])

    def test_finding_with_no_front_page_at_all(self):
        self.write("findings/001-pins.md", "# Pins\n")
        self.assert_one("README.md: no link to findings/001-pins.md")


    def by_hand(self, *args, message="by hand"):
        self.git(*args, "commit", "-q", "--allow-empty", "-m", message)

    def test_commit_whose_author_address_reaches_an_inbox(self):
        self.git("commit", "-q", "--allow-empty", "-m", "by hand", f"--author=Mara <{INBOX}>")
        self.assert_one("the address of its author is not a no-reply one")

    def test_commit_whose_committer_address_reaches_an_inbox(self):
        self.git("-c", f"user.email={INBOX}", "commit", "-q", "--allow-empty", "-m", "by hand",
                 f"--author=Test <{QUIET}>")
        self.assert_one("the address of its committer is not a no-reply one")

    def test_commit_made_on_a_machine_set_to_an_inbox_address(self):
        self.by_hand("-c", f"user.email={INBOX}")
        self.assert_one("the address of its author and committer is not a no-reply one")

    def test_trailer_that_names_someone_by_an_inbox_address(self):
        self.by_hand(message=f"With help\n\nCo-Authored-By: Mara <{INBOX}>")
        self.assert_one("the address of its trailer is not a no-reply one")

    def test_trailer_address_without_brackets(self):
        self.by_hand(message=f"With help\n\nReviewed-by: {INBOX}")
        self.assert_one("the address of its trailer is not a no-reply one")

    def test_link_in_a_trailer_is_not_an_address(self):
        self.by_hand(message="With help\n\nSee-also: https://social.example.test/@mara/123\n"
                             f"Co-Authored-By: Tool <{QUIET}>")
        self.assertEqual(self.problems(), [])

    def test_older_commit_is_found_under_newer_ones(self):
        self.by_hand("-c", f"user.email={INBOX}")
        wrong = self.git("rev-parse", "HEAD")
        self.by_hand()
        self.by_hand()
        self.assert_one(f"commit {wrong[:12]}:")

    def test_a_problem_never_prints_the_address(self):
        self.by_hand("-c", f"user.email={INBOX}", message=f"With help\n\nCo-Authored-By: Mara <{INBOX}>")
        self.git("config", "user.email", INBOX)
        found = self.problems()
        self.assertEqual(len(found), 2, found)
        self.assertNotIn(INBOX, "".join(found))
        self.assertNotIn("mara", "".join(found).lower())

    def test_addresses_that_reach_no_inbox_pass(self):
        for address in ("17152058+Some-Name@users.noreply.github.com", "name@users.noreply.github.com",
                        "49699333+dependabot[bot]@users.noreply.github.com", "noreply@github.com",
                        "noreply@anthropic.com", "NoReply@GitHub.com"):
            self.by_hand("-c", f"user.email={address}", message=f"With help\n\nCo-Authored-By: Tool <{address}>")
        self.assertEqual(self.problems(), [])

    def test_addresses_that_only_look_like_one_fail(self):
        alike = ("noreply@example.test", "mara@users.noreply.github.com.example.test",
                 "users.noreply.github.com@example.test", "mara@github.com", "mara@anthropic.com",
                 "noreply@github.com.example.test", "mara@noreply.github.com")
        for address in alike:
            self.git("commit", "-q", "--allow-empty", "-m", "by hand", f"--author=Mara <{address}>")
        found = self.problems()
        self.assertEqual(len(found), len(alike), found)
        self.assertTrue(all("the address of its author is not" in problem for problem in found), found)

    def test_address_in_the_text_of_a_message_is_not_read(self):
        self.by_hand(message=f"Invite people by address\n\nThe form takes {INBOX} and sends nothing.")
        self.assertEqual(self.problems(), [])

    def test_checkout_set_to_commit_with_an_inbox_address(self):
        self.git("config", "user.email", INBOX)
        self.assert_one("this checkout would commit with an address that is not a no-reply one, "
                        "as author and committer: user.email in file:")

    def test_checkout_set_to_a_no_reply_address_passes(self):
        self.git("config", "user.email", QUIET)
        self.assertEqual(self.problems(), [])

    def test_setting_for_the_author_alone(self):
        self.git("config", "user.email", QUIET)
        self.git("config", "author.email", INBOX)
        self.assert_one("as author: author.email in file:")

    def test_environment_decides_before_the_checkout(self):
        self.git("config", "user.email", QUIET)
        with mock.patch.dict(os.environ, {"GIT_COMMITTER_EMAIL": INBOX}):
            self.assert_one("as committer: GIT_COMMITTER_EMAIL in the environment")
        self.git("config", "user.email", INBOX)
        with mock.patch.dict(os.environ, {"GIT_AUTHOR_EMAIL": QUIET, "GIT_COMMITTER_EMAIL": QUIET}):
            self.assertEqual(self.problems(), [])

    def test_mail_variable_counts_only_when_the_checkout_says_nothing(self):
        with mock.patch.dict(os.environ, {"EMAIL": INBOX}):
            self.assert_one("as author and committer: EMAIL in the environment")
            self.git("config", "user.email", QUIET)
            self.assertEqual(self.problems(), [])

    def test_what_git_would_write_is_what_the_check_read(self):
        """The order above is Git's own. Make a commit each way and read it back."""
        self.git("config", "user.email", QUIET)
        self.git("config", "author.email", INBOX)
        with mock.patch.dict(os.environ, {"GIT_COMMITTER_EMAIL": INBOX, "EMAIL": "other@example.test"}):
            subprocess.run(["git", "-C", str(self.root), "-c", "user.name=Test", "-c", "commit.gpgsign=false",
                            "commit", "-q", "--allow-empty", "-m", "as this machine is set"],
                           capture_output=True, text=True, check=True)
            self.assertEqual(self.git("log", "-1", "--format=%ae %ce"), f"{INBOX} {INBOX}")
            found = self.problems()
        self.assertEqual(len(found), 3, found)
        self.assertTrue(any("as author: author.email in file:" in problem for problem in found), found)
        self.assertTrue(any("as committer: GIT_COMMITTER_EMAIL in the environment" in problem
                            for problem in found), found)


if __name__ == "__main__":
    unittest.main()
