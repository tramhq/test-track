"""Break one part of a small valid handoff at a time. Each must fail for its own reason."""

import contextlib
import importlib.machinery
import importlib.util
import io
import os
import shlex
import subprocess
import sys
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
# Stands for an address that reaches someone. Nobody can register a name that ends this way,
# and the checker does not know that, so it treats it as it would a real one.
INBOX = "mara@mail.internal"
INVENTED = "maya@example.test"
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
        told = ("GIT_AUTHOR_EMAIL", "GIT_COMMITTER_EMAIL", "GIT_AUTHOR_NAME", "GIT_COMMITTER_NAME", "EMAIL",
                "GITHUB_ACTIONS", "GITHUB_EVENT_NAME")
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
        # A checkout that has pinned its own address, as AGENTS.md asks of every one.
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", QUIET)
        self.git("config", "commit.gpgsign", "false")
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
        # As bytes, so that a letter outside ASCII reaches Git whatever this machine's locale is.
        command = ["git", "-C", str(self.root), "-c", "user.name=Test", "-c", f"user.email={QUIET}",
                   "-c", "commit.gpgsign=false", *args]
        done = subprocess.run([word.encode("utf-8") for word in command], capture_output=True, check=True)
        return done.stdout.decode("utf-8", "replace").strip()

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
        self.assertIn("1 commits read and none with an address outside the kinds that pass", summary)
        self.assertIn("this checkout pins its own address", summary)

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
        return self.git("rev-parse", "HEAD")

    def raw_commit(self, text):
        """Store a commit exactly as written, on top of HEAD, and move the branch to it."""
        tree, parent = self.git("rev-parse", "HEAD^{tree}"), self.git("rev-parse", "HEAD")
        made = subprocess.run(["git", "-C", str(self.root), "hash-object", "--literally", "-t", "commit", "-w",
                               "--stdin"],
                              input=text.replace(b"TREE", tree.encode()).replace(b"PARENT", parent.encode()),
                              capture_output=True, check=True).stdout.decode().strip()
        self.git("reset", "-q", "--soft", made)
        return made

    def as_this_checkout_is_set(self):
        """Commit with no word from the test about who, and read back who Git wrote."""
        subprocess.run(["git", "-C", str(self.root), "commit", "-q", "--allow-empty", "-m", "as set"],
                       capture_output=True, text=True, check=True)
        return self.git("log", "-1", "--format=%an <%ae> | %cn <%ce>")

    # The history.

    def test_commit_whose_author_address_reaches_an_inbox(self):
        self.git("commit", "-q", "--allow-empty", "-m", "by hand", f"--author=Mara <{INBOX}>")
        self.assert_one("in its author line.")

    def test_commit_whose_committer_address_reaches_an_inbox(self):
        self.git("-c", f"user.email={INBOX}", "commit", "-q", "--allow-empty", "-m", "by hand",
                 f"--author=Test <{QUIET}>")
        self.assert_one("in its committer line.")

    def test_commit_made_on_a_machine_set_to_an_inbox_address(self):
        self.by_hand("-c", f"user.email={INBOX}")
        self.assert_one("in its author line and committer line.")

    def test_author_whose_name_is_an_address(self):
        self.git("commit", "-q", "--allow-empty", "-m", "by hand", f"--author={INBOX} <{QUIET}>")
        self.assert_one("in its author line.")

    def test_author_with_an_invented_address(self):
        """An invented address may be mentioned in a message. Nobody commits as one, or under one."""
        self.git("commit", "-q", "--allow-empty", "-m", "by hand", f"--author=Maya <{INVENTED}>")
        self.git("commit", "-q", "--allow-empty", "-m", "by hand", f"--author={INVENTED} <{QUIET}>")
        found = self.problems()
        self.assertEqual(len(found), 2, found)
        self.assertTrue(all("in its author line." in problem for problem in found), found)

    def test_author_at_a_machine_with_a_one_word_name(self):
        self.git("commit", "-q", "--allow-empty", "-m", "by hand", "--author=Root <root@vm>")
        self.assert_one("in its author line.")

    def test_trailer_that_names_someone_by_an_inbox_address(self):
        self.by_hand(message=f"With help\n\nCo-Authored-By: Mara <{INBOX}>")
        self.assert_one("in its message.")

    def test_trailer_address_without_brackets(self):
        self.by_hand(message=f"With help\n\nReviewed-by: {INBOX}")
        self.assert_one("in its message.")

    def test_second_trailer_beside_a_good_one(self):
        self.by_hand(message=f"With help\n\nCo-Authored-By: Tool <{QUIET}>\nCo-Authored-By: Mara <{INBOX}>")
        self.assert_one("in its message.")

    def test_line_written_as_a_trailer_that_git_does_not_read_as_one(self):
        self.by_hand(message=f"With help\n\nMara found the fault.\nCo-Authored-By: Mara <{INBOX}>")
        self.by_hand(message=f"With help\n\nCo-Authored-By: Mara <{INBOX}>\n\nOne more sentence.")
        self.assertEqual(self.git("log", "-2", "--format=%(trailers:only)"), "")
        self.assertEqual(len(self.problems()), 2)

    def test_address_in_the_text_of_a_message(self):
        self.by_hand(message=f"Fix the form\n\nReported by {INBOX}, who saw it first.")
        self.assert_one("in its message.")

    def test_address_with_its_name_in_quotes(self):
        self.by_hand(message='With help\n\nCo-Authored-By: Mara <"mara"@mail.internal>')
        self.assert_one("in its message.")

    def test_punctuation_around_an_address_does_not_hide_it(self):
        around = (f"Write to {INBOX}!", f"Ask her ({INBOX}).", f"Contact: mailto:{INBOX}",
                  f"See {INBOX}, then merge.", f"Ask {INBOX}: she saw it first.", f"It was {INBOX}.")
        for text in around:
            self.by_hand(message=f"By hand\n\n{text}")
        self.assertEqual(len(self.problems()), len(around))

    def test_invented_address_in_a_message_passes(self):
        self.by_hand(message=f"Invite people by address\n\nThe demo signs in as {INVENTED} and leo@example.com.\n\n"
                             f"Co-Authored-By: Tool <{QUIET}>")
        self.assertEqual(self.problems(), [])

    def test_at_signs_that_are_not_addresses_pass(self):
        for text in ("Updates: lodash@4.17.21", "Updates: actions/checkout@v7", "Depends-on: @scope/pkg@2.0.0",
                     "Link: https://example.test/pkg@1.2.3", "See-also: https://social.example.test/@mara/123",
                     "Remote: git@github.com:tramhq/tram.git", "Source: https://git@github.com/tramhq/tram.git",
                     "Reviewed-by: noreply@github.com.", "Thanks to @mara for the report.",
                     "Thanks to @mara.mail.internal, who goes by that handle.",
                     "Pinned pkg@2.0.0-rc1 and tool@latest"):
            self.by_hand(message=f"By hand\n\n{text}")
        self.assertEqual(self.problems(), [])

    def test_addresses_that_reach_no_inbox_pass(self):
        for address in ("17152058+Some-Name@users.noreply.github.com", "name@users.noreply.github.com",
                        "49699333+dependabot[bot]@users.noreply.github.com", "noreply@github.com",
                        "noreply@anthropic.com", "NoReply@GitHub.com"):
            self.by_hand("-c", f"user.email={address}", message=f"With help\n\nCo-Authored-By: Tool <{address}>")
        self.assertEqual(self.problems(), [])

    def test_addresses_that_only_look_like_one_fail(self):
        alike = ("noreply@mail.internal", "mara@users.noreply.github.com.mail.internal",
                 "users.noreply.github.com@mail.internal", "mara@github.com", "mara@anthropic.com",
                 "noreply@github.com.mail.internal", "mara@noreply.github.com", "noreply@sub.github.com",
                 "noreply@gıthub.com", "noreply@github.com.example.test")
        for address in alike:
            self.git("commit", "-q", "--allow-empty", "-m", "by hand", f"--author=Mara <{address}>")
        found = self.problems()
        self.assertEqual(len(found), len(alike), found)
        self.assertTrue(all("in its author line." in problem for problem in found), found)

    def test_letter_that_only_looks_like_one_of_ours(self):
        """Python lowers the Kelvin sign to k. No listed address has a k today, so list one here."""
        with mock.patch.object(check_handoff, "NO_REPLY", {("noreply", "kite.mail.internal")}):
            self.assertEqual(check_handoff.kind("noreply", "KITE.mail.internal"), "no-reply")
            self.assertEqual(check_handoff.kind("noreply", "\u212aite.mail.internal"), "other")
            self.assertEqual(check_handoff.kind("\u212aoreply", "kite.mail.internal"), "other")

    def test_site_that_only_ends_like_an_invented_one(self):
        with mock.patch.object(check_handoff, "INVENTED_SITES", ("site.internal",)):
            self.assertEqual(check_handoff.kind("mara", "site.internal"), "invented")
            self.assertEqual(check_handoff.kind("mara", "my.site.internal"), "invented")
            self.assertEqual(check_handoff.kind("mara", "mysite.internal"), "other")

    def test_look_alikes_in_a_message_fail_too(self):
        for address in ("noreply@gıthub.com", "mara@users.noreply.github.com.mail.internal", "mara@bücher.internal"):
            self.by_hand(message=f"By hand\n\nCo-Authored-By: Mara <{address}>")
        self.assertEqual(len(self.problems()), 3)

    def test_older_commit_is_found_under_newer_ones(self):
        wrong = self.by_hand("-c", f"user.email={INBOX}")
        self.by_hand()
        self.by_hand()
        self.assert_one(f"commit {wrong[:12]} holds an address")

    def test_commit_on_a_merged_side_branch(self):
        self.git("switch", "-q", "-c", "side")
        wrong = self.by_hand("-c", f"user.email={INBOX}")
        self.git("switch", "-q", "main")
        self.by_hand()
        self.git("merge", "-q", "--no-ff", "side", "-m", "Merge side")
        self.assert_one(f"commit {wrong[:12]} holds an address")

    def test_mailmap_does_not_hide_a_commit(self):
        self.by_hand("-c", f"user.email={INBOX}")
        self.write(".mailmap", f"Test <{QUIET}> <{INBOX}>\n")
        self.commit("map the address away")
        self.assertEqual(self.git("log", "--format=%aE").count(INBOX), 0)
        self.assert_one("in its author line and committer line.")

    def test_replaced_commit_is_read_as_it_was_stored(self):
        wrong = self.by_hand("-c", f"user.email={INBOX}")
        self.git("reset", "-q", "--hard", "HEAD~1")
        clean = self.by_hand()
        self.git("reset", "-q", "--hard", wrong)
        self.git("replace", wrong, clean)
        self.assertEqual(self.git("log", "-1", "--format=%ae"), QUIET)
        self.assert_one(f"commit {wrong[:12]} holds an address")

    def test_graft_does_not_hide_a_commit(self):
        wrong = self.by_hand("-c", f"user.email={INBOX}")
        newest = self.by_hand()
        (self.root / ".git/info").mkdir(exist_ok=True)
        (self.root / ".git/info/grafts").write_text(f"{newest} {self.first}\n")
        self.assertNotIn(wrong, self.git("rev-list", "HEAD"))
        self.assert_one(f"commit {wrong[:12]} holds an address")

    def test_setting_that_is_not_text_does_not_stop_the_check(self):
        with open(self.root / ".git/config", "ab") as settings:
            settings.write(b"[author]\n\tname = T\xff\n")
        self.assertEqual(self.problems(), [])

    def test_control_characters_do_not_hide_a_commit(self):
        hidden = f"Note: a\x1fz\x1e\x1f{QUIET}\x1f{QUIET}\x1fx"
        self.git("commit", "-q", "--allow-empty", "-m", "by hand", "-m", hidden, f"--author=Mara <{INBOX}>")
        self.by_hand(message=f"By hand\n\nNote: a\x1e\nCo-Authored-By: Mara <{INBOX}>")
        self.assertEqual(len(self.problems()), 2)

    def test_control_characters_alone_are_no_problem(self):
        self.by_hand(message="By hand\n\nNote: a\x1fb\x1ec")
        self.assertEqual(self.problems(), [])

    def test_bytes_that_are_not_text_do_not_stop_the_check(self):
        self.raw_commit(b"tree TREE\nparent PARENT\nauthor T\xff <" + QUIET.encode() + b"> 1700000000 +0000\n"
                        b"committer T <" + QUIET.encode() + b"> 1700000000 +0000\n\nCaf\xe9 \xff\xfe\n")
        self.assertEqual(self.problems(), [])
        self.raw_commit(b"tree TREE\nparent PARENT\nauthor T <" + QUIET.encode() + b"> 1700000000 +0000\n"
                        b"committer T <" + QUIET.encode() + b"> 1700000000 +0000\n\nCaf\xe9 " + INBOX.encode() + b"\n")
        self.assert_one("in its message.")

    def test_header_written_by_hand(self):
        self.raw_commit(b"tree TREE\nparent PARENT\nauthor T <" + QUIET.encode() + b"> 1700000000 +0000\n"
                        b"committer T <" + QUIET.encode() + b"> 1700000000 +0000\nx-reply-to " + INBOX.encode()
                        + b"\n\nBy hand\n")
        self.assert_one("in its other headers.")

    def test_second_address_on_the_author_line(self):
        self.raw_commit(b"tree TREE\nparent PARENT\nauthor T <" + QUIET.encode() + b"> <" + INBOX.encode()
                        + b"> 1700000000 +0000\ncommitter T <" + QUIET.encode() + b"> 1700000000 +0000\n\nBy hand\n")
        self.assert_one("in its author line.")

    def test_history_cut_short_cannot_answer(self):
        self.by_hand("-c", f"user.email={INBOX}")
        self.by_hand()
        shallow = tempfile.TemporaryDirectory()
        self.addCleanup(shallow.cleanup)
        subprocess.run(["git", "clone", "-q", "--depth", "1", self.root.as_uri(), shallow.name],
                       capture_output=True, text=True, check=True)
        with self.assertRaises(check_handoff.Inconclusive) as stopped:
            check_handoff.check(Path(shallow.name))
        self.assertIn("not in this clone", str(stopped.exception))

    def test_checkout_with_no_commit_yet(self):
        empty = tempfile.TemporaryDirectory()
        self.addCleanup(empty.cleanup)
        self.assertEqual(check_handoff.check_addresses(Path(empty.name)), ([], 0, 0))
        subprocess.run(["git", "init", "-q", empty.name], check=True)
        self.assertEqual(check_handoff.check_addresses(Path(empty.name)), ([], 0, 0))

    def test_commit_someone_read_and_accepted(self):
        wrong = self.by_hand(message=f"Fix the form\n\nReported by {INBOX}.")
        self.write(check_handoff.ACCEPTED, f"# read by hand\n{wrong[:11]}  too short to count\n")
        self.commit("accept it badly")
        self.assert_one(f"commit {wrong[:12]} holds an address")
        self.write(check_handoff.ACCEPTED, f"# read by hand\n{wrong[:12]}  Drew, 14 December 2026: a list, not a person\n")
        self.commit("accept it")
        problems, summary = check_handoff.check(self.root)
        self.assertEqual(problems, [])
        self.assertIn("but 1 accepted by hand", summary)

    def test_merge_github_made_for_a_hosted_check(self):
        wrong = self.by_hand("-c", f"user.email={INBOX}")
        with mock.patch.dict(os.environ, {"GITHUB_ACTIONS": "true", "GITHUB_EVENT_NAME": "pull_request"}):
            self.assert_one(f"commit {wrong[:12]} is the merge GitHub made for this check")
        with mock.patch.dict(os.environ, {"GITHUB_ACTIONS": "true", "GITHUB_EVENT_NAME": "push"}):
            self.assert_one(f"commit {wrong[:12]} holds an address that is not a no-reply one, in its "
                            "author line and committer line.")

    def test_a_problem_never_prints_the_address(self):
        self.by_hand("-c", f"user.email={INBOX}", message=f"With help\n\nCo-Authored-By: Mara <{INBOX}>")
        self.git("config", "user.email", INBOX)
        self.git("config", "author.email", INBOX)
        with mock.patch.dict(os.environ, {"GIT_COMMITTER_EMAIL": INBOX}):
            found = self.problems()
        self.assertEqual(len(found), 3, found)
        self.assertNotIn(INBOX, "".join(found))
        self.assertNotIn("mara", "".join(found).lower())

    # The checkout.

    def test_checkout_with_no_address_of_its_own(self):
        self.git("config", "--unset", "user.email")
        self.assert_one("this checkout has no address of its own. No setting gives it one")

    def test_checkout_pinned_to_nothing(self):
        self.git("config", "user.email", "")
        self.assert_one("this checkout has no address of its own. The one it sets is empty.")

    def test_checkout_that_leans_on_the_machine(self):
        machine = tempfile.NamedTemporaryFile("w", suffix=".gitconfig")
        self.addCleanup(machine.close)
        machine.write(f"[user]\n\temail = {QUIET}\n")
        machine.flush()
        self.git("config", "--unset", "user.email")
        with mock.patch.dict(os.environ, {"GIT_CONFIG_GLOBAL": machine.name}):
            self.assert_one("this checkout has no address of its own. It would take one from the global settings")
            self.assertNotIn(machine.name, self.problems()[0])
            self.assertNotIn("As things stand", self.problems()[0])

    def test_machine_set_to_an_inbox_address(self):
        machine = tempfile.NamedTemporaryFile("w", suffix=".gitconfig")
        self.addCleanup(machine.close)
        machine.write(f"[user]\n\temail = {INBOX}\n")
        machine.flush()
        self.git("config", "--unset", "user.email")
        with mock.patch.dict(os.environ, {"GIT_CONFIG_GLOBAL": machine.name}):
            self.assert_one("As things stand it would commit with one that is not a no-reply one, which Git "
                            "takes from user.email in the global settings. Pin a no-reply address")
            self.assertIn(INBOX, self.as_this_checkout_is_set())

    def test_machine_that_would_make_an_address_up(self):
        # Git does this from the account and the machine's name where the machine has a full one.
        self.git("config", "--unset", "user.email")
        with mock.patch.object(check_handoff, "would_write", return_value="runner <runner@box.mail.internal> 1 +0000"):
            self.assert_one("No setting gives it one, and what Git does then depends on the machine. As things "
                            "stand it would commit with one that is not a no-reply one, which Git takes from "
                            "the machine's own name. Pin a no-reply address")

    def test_setting_given_in_the_environment(self):
        given = {"GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "user.email"}
        with mock.patch.dict(os.environ, dict(given, GIT_CONFIG_VALUE_0=QUIET.replace("tester", "other"))):
            self.assertEqual(self.problems(), [])
        with mock.patch.dict(os.environ, dict(given, GIT_CONFIG_VALUE_0=INBOX)):
            self.assert_one("as author and committer. Git takes it from user.email in the environment's "
                            "settings. Those come before the checkout's own.")
            self.assertIn(INBOX, self.as_this_checkout_is_set())

    def test_checkout_that_leans_on_the_environment(self):
        self.git("config", "--unset", "user.email")
        given = {"GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "user.email", "GIT_CONFIG_VALUE_0": QUIET}
        with mock.patch.dict(os.environ, given):
            self.assert_one("no address of its own. It would take one from the environment's settings")

    def test_checkout_pinned_to_an_inbox_address(self):
        self.git("config", "user.email", INBOX)
        self.assert_one("would commit with an address that is not a no-reply one, as author and committer. "
                        "Git takes it from user.email in the local settings")
        self.assertIn(INBOX, self.as_this_checkout_is_set())

    def test_checkout_pinned_to_an_address_that_only_looks_like_one(self):
        self.git("config", "user.email", "noreply@github.com.mail.internal")
        self.assert_one("would commit with an address that is not a no-reply one, as author and committer")

    def test_setting_for_the_author_alone(self):
        self.git("config", "author.email", INBOX)
        self.assert_one("as author. Git takes it from author.email in the local settings")
        self.assertIn("git config --replace-all author.email", self.problems()[0])
        self.assertEqual(self.as_this_checkout_is_set(), f"Test <{INBOX}> | Test <{QUIET}>")

    def test_setting_for_the_committer_alone(self):
        self.git("config", "committer.email", INBOX)
        self.assert_one("as committer. Git takes it from committer.email in the local settings")
        self.assertEqual(self.as_this_checkout_is_set(), f"Test <{QUIET}> | Test <{INBOX}>")

    def test_variable_comes_before_every_setting(self):
        with mock.patch.dict(os.environ, {"GIT_COMMITTER_EMAIL": INBOX}):
            self.assert_one("as committer. Git takes it from the variable GIT_COMMITTER_EMAIL")
            self.assertIn("Unset it", self.problems()[0])
            self.assertEqual(self.as_this_checkout_is_set(), f"Test <{QUIET}> | Test <{INBOX}>")

    def test_good_variable_comes_before_a_bad_setting(self):
        self.git("config", "author.email", INBOX)
        self.git("config", "committer.email", INBOX)
        with mock.patch.dict(os.environ, {"GIT_AUTHOR_EMAIL": QUIET, "GIT_COMMITTER_EMAIL": QUIET}):
            self.assertEqual(self.problems(), [])
            self.assertEqual(self.as_this_checkout_is_set(), f"Test <{QUIET}> | Test <{QUIET}>")

    def test_mail_variable_counts_only_when_the_checkout_says_nothing(self):
        with mock.patch.dict(os.environ, {"EMAIL": INBOX}):
            self.assertEqual(self.problems(), [])
            self.assertEqual(self.as_this_checkout_is_set(), f"Test <{QUIET}> | Test <{QUIET}>")
            self.git("config", "--unset", "user.email")
            self.assert_one("has no address of its own. No setting gives it one, and what Git does then depends "
                            "on the machine. As things stand it would commit with one that is not a no-reply "
                            "one, which Git takes from the variable EMAIL. Pin a no-reply address")
            self.assertIn(INBOX, self.as_this_checkout_is_set())

    def test_name_that_is_an_address(self):
        self.git("config", "user.name", INBOX)
        self.assert_one("would commit under a name that holds an address, as author and committer. Git takes "
                        "the name from user.name in the local settings. Change it: git config --replace-all user.name")
        self.assertIn(INBOX, self.as_this_checkout_is_set())

    def test_name_set_for_the_author_alone(self):
        self.git("config", "author.name", INBOX)
        self.assert_one("as author. Git takes the name from author.name in the local settings. Change it: "
                        "git config --replace-all author.name")

    def test_name_from_a_variable(self):
        with mock.patch.dict(os.environ, {"GIT_AUTHOR_NAME": INBOX}):
            self.assert_one("under a name that holds an address, as author. Git takes the name from the "
                            "variable GIT_AUTHOR_NAME. Unset it")
            self.assertEqual(self.as_this_checkout_is_set(), f"{INBOX} <{QUIET}> | Test <{QUIET}>")

    def test_address_in_brackets_is_what_git_strips(self):
        self.git("config", "user.email", f"<{QUIET}>")
        self.assertEqual(self.problems(), [])
        self.assertEqual(self.as_this_checkout_is_set(), f"Test <{QUIET}> | Test <{QUIET}>")

    def test_hosted_check_is_not_asked_who_it_would_commit_as(self):
        self.git("config", "--unset", "user.email")
        with mock.patch.dict(os.environ, {"GITHUB_ACTIONS": "true", "EMAIL": INBOX}):
            problems, summary = check_handoff.check(self.root)
        self.assertEqual(problems, [])
        self.assertIn("not asked in a hosted check", summary)

    # The second round of review on pull request 9. Each test names its point in reviews/pr9/defeat.txt.

    def test_address_before_a_colon_and_a_word(self):
        """D1. Only user@host:path is a remote, and its path holds a slash or ends in .git."""
        self.by_hand(message=f"By hand\n\nAsk Mara: {INBOX}:she owns this")
        self.assert_one("in its message.")
        self.git("reset", "-q", "--hard", self.first)
        self.git("config", "user.name", f"Mara {INBOX}:home")
        self.assert_one("would commit under a name that holds an address")

    def test_remotes_still_pass(self):
        for text in ("Remote: git@host.mail.internal:tram.git", "Remote: git@github.com:tramhq/tram",
                     "Remote: git@github.com:tramhq/tram.git, then fetch"):
            self.by_hand(message=f"By hand\n\n{text}")
        self.assertEqual(self.problems(), [])

    def test_commit_in_an_encoding_that_hides_the_at_sign(self):
        """D2. In UTF-7 the bytes hold no at sign, and Git shows one."""
        # A plus sign starts a run of base64 in UTF-7, so the no-reply address here holds none.
        hidden, quiet = INBOX.replace("@", "+AEA-").encode(), b"tester@users.noreply.github.com"
        self.raw_commit(b"tree TREE\nparent PARENT\nauthor Mara " + hidden + b" <" + quiet
                        + b"> 1700000000 -0500\ncommitter T <" + quiet + b"> 1700000000 -0500\n"
                        b"encoding UTF-7\n\nWrite to " + hidden + b"\n")
        self.assertEqual(self.git("log", "-1", "--format=%an|%B").count(INBOX), 2)
        self.assert_one("in its author line and message.")

    def test_name_in_the_encoding_the_next_commit_names(self):
        """D2, before the commit. Git writes the name as given and shows it in the encoding."""
        self.git("config", "i18n.commitEncoding", "UTF-7")
        self.git("config", "user.name", "Mara " + INBOX.replace("@", "+AEA-"))
        self.assert_one("would commit under a name that holds an address, as author and committer.")

    def test_commit_that_names_an_encoding_is_read_as_stored_too(self):
        """Read in UTF-16 these bytes say nothing. Git falls back to them as stored when it cannot convert."""
        self.raw_commit(b"tree TREE\nparent PARENT\nauthor T <" + QUIET.encode() + b"> 1700000000 +0000\n"
                        b"committer T <" + QUIET.encode() + b"> 1700000000 +0000\nencoding UTF-16\n\n"
                        b"Write to " + INBOX.encode() + b"\n")
        self.assert_one("in its message.")

    def test_encoding_python_does_not_know_is_read_as_utf8(self):
        for name in (b"x-nobody-knows", b"hex", b"rot13"):
            self.raw_commit(b"tree TREE\nparent PARENT\nauthor T <" + QUIET.encode() + b"> 1700000000 +0000\n"
                            b"committer T <" + QUIET.encode() + b"> 1700000000 +0000\nencoding " + name
                            + b"\n\nCaf\xc3\xa9\n")
        self.assertEqual(self.problems(), [])
        self.raw_commit(b"tree TREE\nparent PARENT\nauthor T <" + QUIET.encode() + b"> 1700000000 +0000\n"
                        b"committer T <" + QUIET.encode() + b"> 1700000000 +0000\nencoding x-nobody-knows\n\n"
                        b"Write to " + INBOX.encode() + b"\n")
        self.assert_one("in its message.")

    def test_register_line_ends_at_the_newline_alone(self):
        """D3. A character no viewer shows as a line end does not start a second line."""
        for odd in ("\x0b", "\x0c", "\x1c", "\x1d", "\x1e", "\x85", "\u2028", "\u2029"):
            with self.subTest(odd=repr(odd)):
                first = self.by_hand(message=f"first {INBOX}")
                second = self.by_hand(message=f"second {INBOX}")
                self.write(check_handoff.ACCEPTED, f"{first[:12]} Ana read it on 2026-12-14, a test address"
                                                   f"{odd}{second[:12]} same\n")
                self.commit("accept one")
                self.assert_one(f"commit {second[:12]} holds an address")
                self.git("reset", "-q", "--hard", self.first)

    def test_dot_or_invisible_letter_in_a_domain(self):
        """D4. Mail software reads three of these as a dot and drops the rest."""
        texts = [f"Ask maya@example.com{dot}mail.internal" for dot in "。．｡"]
        texts += [f"Ask maya@example.com{dropped}.internal" for dropped in "\xad\u200b\u200c\u200d\u2060\ufeff"]
        texts += ["Ask mara@mail．internal", "Ask maya@exam\u200bple.test"]
        for text in texts:
            self.by_hand(message=f"By hand\n\n{text}")
        self.assertEqual(len(self.problems()), len(texts))

    def test_dot_or_invisible_letter_after_an_invented_address(self):
        for text in ("宛先は maya@example.test。", f"Use {INVENTED}\u200b today", f"Use {INVENTED}．"):
            self.by_hand(message=f"By hand\n\n{text}")
        self.assertEqual(self.problems(), [])

    def say_everything(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = check_handoff.main([str(self.root)])
        return code, out.getvalue() + err.getvalue()

    def test_output_never_holds_an_address(self):
        """D6. A file name or a link target can hold one."""
        self.write(f"notes/{INBOX}.md", "# N\n\nSee [the plan](plan.md).\n")
        self.write("notes.md", f"# N\n\nWrite to [Mara]({INBOX}) or [Maya]({INVENTED}).\n")
        code, said = self.say_everything()
        self.assertEqual(code, 1)
        self.assertEqual(said.count("an address"), 2, said)
        self.assertNotIn(INBOX, said)
        self.assertIn(f"link to {INVENTED} leads nowhere", said)
        with mock.patch.object(check_handoff, "check", side_effect=check_handoff.Inconclusive(f"x {INBOX}:1")):
            code, said = self.say_everything()
        self.assertEqual((code, said), (2, "INCONCLUSIVE x an address:1\n"))

    def test_mask_covers_the_address_alone(self):
        self.assertEqual(check_handoff.masked(f"Ask {INBOX}. Or {INVENTED}."), f"Ask an address. Or {INVENTED}.")
        self.assertEqual(check_handoff.masked(f"\u5b9b\u5148 {INBOX}\u306b"), "\u5b9b\u5148 an address\u306b")

    def follow(self, problem, value):
        """Run, as written, the command a piece of advice gives, with value where it leaves a gap."""
        given = re.search(r": (git config [^<]*)<[^>]*>\. ", problem)
        self.assertTrue(problem.endswith(" Then run the check again."), problem)
        self.assertIsNotNone(given, problem)
        subprocess.run(shlex.split(given.group(1)) + [value], cwd=self.root, capture_output=True, check=True)

    def test_advice_for_a_worktree_setting(self):
        """D7a. A worktree's settings come after the checkout's."""
        self.git("config", "extensions.worktreeConfig", "true")
        self.git("config", "--worktree", "user.email", INBOX)
        self.assert_one("Git takes it from user.email in the worktree settings. Set a no-reply address: "
                        "git config --worktree --replace-all user.email")
        self.follow(self.problems()[0], QUIET)
        self.assertEqual(self.problems(), [])

    def test_advice_for_a_name_given_by_the_environment(self):
        """D7b. The checkout's own setting does not come before the environment's."""
        given = {"GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "user.name", "GIT_CONFIG_VALUE_0": INBOX}
        with mock.patch.dict(os.environ, given):
            self.assert_one("Git takes the name from user.name in the environment's settings. Those come before "
                            "the checkout's own. Take it out of GIT_CONFIG_COUNT or GIT_CONFIG_PARAMETERS. "
                            "Then run the check again.")
        self.assertEqual(self.problems(), [])

    def test_advice_for_a_key_set_twice(self):
        """D7c. Plain git config refuses to change a key that holds several values."""
        self.git("config", "--add", "user.email", INBOX)
        self.assert_one("Set a no-reply address: git config --replace-all user.email")
        self.follow(self.problems()[0], QUIET)
        self.assertEqual(self.problems(), [])

    def test_advice_for_a_value_from_an_included_file(self):
        """D7d. A value written in the checkout's own file lands before the include and loses to it."""
        elsewhere = tempfile.TemporaryDirectory()
        self.addCleanup(elsewhere.cleanup)
        included = Path(elsewhere.name, "inc").resolve()
        included.write_text(f"[user]\n\temail = {INBOX}\n")
        self.git("config", "--unset", "user.email")
        self.git("config", "user.name", "Ana")
        self.git("config", "include.path", str(included))
        self.assert_one(f"It is set in {included}, which the local settings include. Set a no-reply address: "
                        f"git config --file {included} --replace-all user.email")
        self.follow(self.problems()[0], QUIET)
        self.assertEqual(self.problems(), [])

    def test_every_piece_of_advice_ends_by_saying_to_run_the_check_again(self):
        self.git("config", "user.email", INBOX)
        self.git("config", "author.name", INBOX)
        found = self.problems()
        self.git("config", "--unset", "user.email")
        with mock.patch.dict(os.environ, {"GIT_COMMITTER_EMAIL": INBOX, "GIT_COMMITTER_NAME": INBOX}):
            found += self.problems()
        # The count differs by machine: where Git cannot make an address up, it writes no author line to judge.
        for fragment in ("from user.email in the local settings", "from author.name in the local settings",
                         "has no address of its own", "variable GIT_COMMITTER_EMAIL", "variable GIT_COMMITTER_NAME"):
            self.assertTrue(any(fragment in problem for problem in found), (fragment, found))
        self.assertTrue(all(problem.endswith(" Then run the check again.") for problem in found), found)

    def test_empty_pin_in_the_worktree_settings(self):
        self.git("config", "extensions.worktreeConfig", "true")
        self.git("config", "--worktree", "user.email", "")
        self.assert_one("The one it sets is empty.")
        self.follow(self.problems()[0], QUIET)
        self.assertEqual(self.problems(), [])

    def test_text_of_another_script_beside_an_address_that_passes(self):
        """D8. The domain decides, and a quote or colon outside ASCII is not part of a name."""
        for text in ("文档：示例地址改为test@example.com", "テスト用の宛先 test@example.comに変更",
                     "Beispieladresse „test@example.com“ in die Doku", "Usa «test@example.com» como ejemplo",
                     "Co-Authored-By: 张三 <noreply@github.com>", "Antwort an „noreply@github.com“",
                     "Reviewed-by: Zoë <0+zoë@users.noreply.github.com>"):
            self.by_hand(message=f"By hand\n\n{text}")
        self.assertEqual(self.problems(), [])

    def test_names_and_domains_that_are_not_plain_still_fail(self):
        """D8 opens no way. Where neither the domain nor the pair passes it, a name outside ASCII fails."""
        texts = {
            "a name not plain at a domain that leads somewhere": "Ask m\u00e4ra@mail.internal",
            "the same between quotes outside ASCII": "Ask \u00abm\u00e4ra@mail.internal\u00bb",
            "a Greek o in noreply at a paired site": "Reviewed-by: n\u03bfreply@github.com",
            "a Cyrillic y in noreply at a paired site": "Reviewed-by: norepl\u0443@anthropic.com",
            "letters of another script touching noreply@": "Reviewed-by: \u53d8\u66f4noreply@github.com",
            "a Latin letter outside ASCII after an invented ending": "Ask maya@example.test\u00e9",
            "a Kelvin sign after an invented ending": "Ask maya@example.test\u212a",
            "a top-level name in another script": "Ask mara@mail.\u4e2d\u56fd",
            "a Cyrillic letter inside a top-level name": "Ask mara@mail.in\u0442ernal",
        }
        for why, text in texts.items():
            with self.subTest(why):
                made = self.by_hand(message=f"By hand\n\n{text}")
                self.assert_one(f"commit {made[:12]} holds an address")
                self.git("reset", "-q", "--hard", self.first)
        self.git("commit", "-q", "--allow-empty", "-m", "by hand", "--author=Mara <n\u03bfreply@github.com>")
        self.assert_one("in its author line.")

    def test_name_outside_ascii_counts_only_where_the_name_decides(self):
        with mock.patch.object(check_handoff, "NO_REPLY", {("kite", "mail.internal")}):
            self.assertEqual(check_handoff.kind("KITE", "mail.internal"), "no-reply")
            # A Kelvin sign, which lowers to a plain k.
            self.assertEqual(check_handoff.kind("\u212aite", "mail.internal"), "other")
        self.assertEqual(check_handoff.kind("z\u00f6e", check_handoff.NO_REPLY_DOMAIN), "no-reply")
        self.assertEqual(check_handoff.kind("z\u00f6e", "example.test"), "invented")
        self.assertEqual(check_handoff.kind("z\u00f6e", "mail.internal"), "other")

    def test_page_that_is_not_utf8(self):
        """D9. One line names the page. The other checks go on."""
        (self.root / "scratch.md").write_bytes(b"# Notes\n\nCaf\xe9 au lait. See [the plan](plan.md).\n")
        found = self.problems()
        self.assertEqual(found, ["scratch.md: not UTF-8. Save it as UTF-8.",
                                 "scratch.md:3: link to plan.md leads nowhere."])
        self.assertEqual(self.say_everything()[0], 1)

    # The last check of pull request 9. Each test names its point in reviews/pr9/round-3.md
    # and its item or break in reviews/pr9/last-check.txt.

    def assert_each_fails(self, texts):
        for text in texts:
            with self.subTest(text):
                made = self.by_hand(message=f"By hand\n\n{text}")
                self.assert_one(f"commit {made[:12]} holds an address")
                self.git("reset", "-q", "--hard", self.first)

    def assert_each_passes(self, texts):
        for text in texts:
            self.by_hand(message=f"By hand\n\n{text}")
        self.assertEqual(self.problems(), [])

    def test_address_inside_a_link(self):
        """C1, items 36 to 41. Only the sign-in part of a link passes."""
        self.assert_each_fails([f"Her inbox: https://mail.google.com/mail/u/{INBOX}/#inbox",
                                f"Calendar: https://calendar.google.com/calendar/embed?src={INBOX}",
                                f"Shared at https://docs.google.com/document/d/1abc/edit?authuser={INBOX}",
                                f"Unsubscribe link https://lists.tramhq.dev/u?email={INBOX}&id=3",
                                f"Archive: https://lists.tramhq.dev/archives/{INBOX}/2026",
                                f"See https://lists.tramhq.dev#{INBOX}", f"See https://lists.tramhq.dev?to={INBOX}"])
        self.git("commit", "-q", "--allow-empty", "-m", "by hand",
                 f"--author=Mara (https://mail.google.com/mail/u/{INBOX}) <{QUIET}>")
        self.assert_one("in its author line.")

    def test_address_inside_a_link_in_the_name_the_checkout_would_commit_under(self):
        """C1, item 43."""
        self.git("config", "user.name", f"Mara https://mail.google.com/mail/u/{INBOX}")
        self.assert_one("would commit under a name that holds an address")

    def test_sign_in_part_of_a_link_passes(self):
        self.assert_each_passes(["https://user@host.tramhq.dev/path", "ssh://git@host.tramhq.dev/owner/repo.git",
                                 f"//{INBOX}", "https://x.tramhq.dev/?to=noreply@github.com"])

    def test_mask_inside_a_link_covers_the_address_alone(self):
        self.assertEqual(check_handoff.masked(f"https://lists.tramhq.dev/u?email={INBOX}&id=3"),
                         "https://lists.tramhq.dev/u?email=an address&id=3")

    def test_address_before_a_colon_and_a_path(self):
        """C2, items 30 to 35 and 42. A face, a date, a link or a folder after the colon is no remote."""
        self.assert_each_fails([f"Ask {INBOX}:/ not sure she knows", f"Thanks {INBOX}:-/ will redo",
                                f"Asked {INBOX}:12/14, no answer yet", f"Ask {INBOX}:https://tramhq.dev/plan has it",
                                f"Owners ({INBOX}:docs/ and bin/)", f"Ask Mara ({INBOX}:home/office)",
                                "scp notes.txt ana@backup.tramhq.dev:dir/notes.txt", "Ask gitte@mail.internal:home/office"])
        self.git("commit", "-q", "--allow-empty", "-m", "by hand", f"--author={INBOX}:home/ <{QUIET}>")
        self.assert_one("in its author line.")

    def test_name_with_an_address_before_a_colon_and_a_path(self):
        """C2, items 44 to 46."""
        self.git("config", "user.name", f"Mara {INBOX}:home/")
        self.assert_one("would commit under a name that holds an address, as author and committer.")
        self.git("config", "user.name", "Test")
        self.git("config", "committer.name", f"Mara {INBOX}:-/")
        self.assert_one("would commit under a name that holds an address, as committer.")
        self.git("config", "--unset", "committer.name")
        with mock.patch.dict(os.environ, {"GIT_AUTHOR_NAME": f"Mara {INBOX}:-/"}):
            self.assert_one("would commit under a name that holds an address, as author.")

    def test_remote_needs_a_colon(self):
        """C2. Without the colon, git@ and .git are no remote."""
        self.assert_each_fails(["Write to git@mail.internal today", f"Clone it from {INBOX}/tram.git"])

    def test_remote_that_signs_in_as_git(self):
        """C2. Hosted Git signs in as git, whatever the path."""
        self.assert_each_passes(["git@github.com:tramhq/test-track.git", "git@gitlab.com:org/repo"])

    def test_remote_whose_path_ends_in_git(self):
        """C2. Another sign-in name passes when the path names a repository."""
        self.assert_each_passes(["deploy@build.tramhq.dev:srv/app.git",
                                 "scp notes.txt ana@backup.example.test:dir/notes.txt"])

    def test_digit_or_mark_after_an_address(self):
        """C3, items 47 and 48. A last part that begins with a letter is a domain."""
        self.assert_each_fails([f"Contact {INBOX}\u00b9 for the data", f"{INBOX}2\u901a\u9001\u3063\u305f",
                                f"{INBOX}\uff12\u901a\u9001\u3063\u305f",
                                f"\u0623\u0631\u0633\u0644 \u0625\u0644\u0649 {INBOX}\u0663 \u0645\u0631\u0627\u062a"])
        self.git("commit", "-q", "--allow-empty", "-m", "by hand", f"--author=Mara {INBOX}\u00b9 <{QUIET}>")
        self.assert_one("in its author line.")
        self.git("reset", "-q", "--hard", self.first)
        self.git("config", "user.name", f"Mara {INBOX}\u00b9")
        self.assert_one("would commit under a name that holds an address")

    def test_versions_still_pass(self):
        """C3. A last part that begins with a plain digit is a version."""
        self.assert_each_passes(["pkg@1.2.10", "golang.org/x/tools@v0.21.0", "@scope/pkg@1.2.3", "pkg@1.2.3-beta.1"])

    def test_last_part_that_begins_with_a_digit_of_another_script(self):
        """C3. Only a plain digit starts a version."""
        self.assert_each_fails(["Ask mara@mail.\u0663internal"])

    def test_output_holds_no_address_after_a_digit(self):
        """C5, items 79 and 80."""
        self.write("n.md", f"# N\n\nSee [x]({INBOX}\u00b9).\nSee [y](NEXT.md#{INBOX}\uff12).\n")
        self.write(f"{INBOX}2/p.md", "# P\n\nSee [x](x.md).\n")
        code, said = self.say_everything()
        self.assertEqual(code, 1)
        self.assertEqual(said.count("an address"), 3, said)
        self.assertNotIn("mara", said)

    def test_page_that_cannot_be_read(self):
        """C5, item 81. One line, through the mask, and the other checks go on."""
        self.write(f"{INBOX}.md", "# M\n")
        self.write("notes.md", "# N\n\nSee [the plan](plan.md).\n")
        reading = Path.read_bytes

        def refuse(path):
            if path.name == f"{INBOX}.md":
                raise PermissionError(13, "Permission denied", str(path))
            return reading(path)

        with mock.patch.object(Path, "read_bytes", refuse):
            code, said = self.say_everything()
        self.assertEqual(code, 1)
        self.assertIn("an address: cannot be read.", said)
        self.assertIn("notes.md:3: link to plan.md leads nowhere.", said)
        self.assertNotIn("mara", said)
        self.assertNotIn("Traceback", said)

    def test_error_nobody_foresaw(self):
        """C5. One line, with its kind and the last place in this program it passed, not its words, and exit 2."""
        def fault(root):
            raise OSError(f"cannot open {root}/{INBOX}")

        with mock.patch.object(check_handoff, "check_log", fault):
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = check_handoff.main([str(self.root)])
        self.assertEqual((code, out.getvalue()), (2, ""))
        self.assertEqual(err.getvalue().count("\n"), 1, err.getvalue())
        self.assertTrue(err.getvalue().startswith("ERROR the check stopped on OSError in check, line "),
                        err.getvalue())
        self.assertNotIn("cannot open", err.getvalue())
        self.assertNotIn("mara", err.getvalue())

    def run_program(self, **settings):
        """Run the program as its own process, under the language settings given."""
        machine = {name: value for name, value in os.environ.items()
                   if not name.startswith(("LC_", "PYTHON")) and name != "LANG"}
        done = subprocess.run([sys.executable, str(HERE / "check-handoff"), str(self.root)],
                              env=dict(machine, **settings), capture_output=True)
        return done.returncode, (done.stdout + done.stderr).decode("utf-8")

    def test_one_answer_under_any_language_setting(self):
        """C7, item 29. Git's output and the names of files are read as UTF-8."""
        self.git("config", "user.name", "\u30c6\u30b9\u30c8noreply@github.com")
        (self.root / os.fsdecode("caf\u00e9.md".encode())).write_bytes(
            "# Caf\u00e9\n\nSee [the plan](plan.md).\n".encode())
        expected = self.run_program()
        self.assertEqual(expected[0], 1)
        self.assertIn("would commit under a name that holds an address", expected[1])
        self.assertIn("caf\u00e9.md:3: link to plan.md leads nowhere.", expected[1])
        self.assertEqual(self.run_program(LC_ALL="C", PYTHONUTF8="0"), expected)

    def test_name_in_another_script_under_the_c_language_setting(self):
        """C7, item 29, the first case alone."""
        self.git("config", "user.name", "\u30c6\u30b9\u30c8noreply@github.com")
        code, said = self.run_program(LC_ALL="C", PYTHONUTF8="0")
        self.assertEqual(code, 1, said)
        self.assertIn("would commit under a name that holds an address", said)

    def test_page_named_in_another_script_under_the_c_language_setting(self):
        """C7, item 29, the second case alone."""
        (self.root / os.fsdecode("caf\u00e9.md".encode())).write_bytes(b"# C\n\nSee [the plan](plan.md).\n")
        code, said = self.run_program(LC_ALL="C", PYTHONUTF8="0")
        self.assertEqual(code, 1, said)
        self.assertIn("caf\u00e9.md:3: link to plan.md leads nowhere.", said)

    def test_things_taken_for_addresses_that_are_not(self):
        """C8, items 18, 22 and 24. They stay, and the working rules give them as examples."""
        self.assert_each_fails(["Log in with ssh deploy@build.tramhq.dev and restart",
                                "Use A@B.transpose() in the solver", "Make: write to $@.part.json then rename"])

    def test_shapes_that_pass_on_purpose(self):
        """C9. The three shapes the working rules name."""
        self.assert_each_passes(["Ask mara(home)@mail.internal", "Ask mara@[192.0.2.1] or mara@192.0.2.1",
                                 "See https://name@host.tramhq.dev"])

    # Breaks of the second round's pieces that no test caught (last-check.txt items 53 to 71).

    def test_sign_of_another_script_ends_a_name(self):
        """M01. A symbol, like a punctuation mark, is not part of the name before an at sign."""
        self.assert_each_passes(["Merged by \u2192noreply@github.com"])

    def test_mask_starts_after_dots_at_the_front_of_a_domain(self):
        """M02."""
        self.assertEqual(check_handoff.masked("link to mara@..mail.internal leads nowhere."),
                         "link to an address leads nowhere.")

    def test_mask_stops_where_the_sentence_goes_on_after_a_dot_of_another_script(self):
        """M03."""
        self.assertEqual(check_handoff.masked("\u5b9b\u5148 mara@mail\uff0einternal\u306b"),
                         "\u5b9b\u5148 an address\u306b")

    def test_hyphen_before_another_script_is_not_part_of_the_domain(self):
        """M04. A domain cannot end in a hyphen, so the cut takes it off before the domain is judged."""
        self.assert_each_fails([f"Ask {INBOX}-\u306b"])
        self.assert_each_passes([f"\u5b9b\u5148 {INVENTED}-\u306b"])

    def test_mask_of_overlapping_shapes(self):
        """M11. A second shape inside one already masked is not masked twice."""
        self.assertEqual(check_handoff.masked("Write to a@b.cd@mail.internal now"),
                         "Write to an address@mail.internal now")

    def test_usage_and_inconclusive_go_to_standard_error(self):
        """M15."""
        for arguments, check in (([str(self.root), "x"], None),
                                 ([str(self.root)], check_handoff.Inconclusive("x"))):
            out, err = io.StringIO(), io.StringIO()
            with mock.patch.object(check_handoff, "check", side_effect=check), \
                    contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                self.assertEqual(check_handoff.main(arguments), 2)
            self.assertEqual(out.getvalue(), "")
            self.assertNotEqual(err.getvalue(), "")

    def test_encoding_named_in_a_message_is_not_a_header(self):
        """M16. Git converts a commit by its header alone, so a line of the message changes nothing."""
        self.by_hand(message="By hand\n\nencoding UTF-7\nWrite to " + INBOX.replace("@", "+AEA-"))
        self.assertEqual(self.problems(), [])

    def test_advice_for_an_included_file_whose_path_holds_a_space(self):
        """M21. The advice is a command that runs as written."""
        elsewhere = tempfile.TemporaryDirectory()
        self.addCleanup(elsewhere.cleanup)
        included = Path(elsewhere.name, "my settings", "inc").resolve()
        included.parent.mkdir()
        included.write_text(f"[user]\n\temail = {INBOX}\n")
        self.git("config", "--unset", "user.email")
        self.git("config", "include.path", str(included))
        self.assert_one(f"git config --file {shlex.quote(str(included))} --replace-all user.email")
        self.follow(self.problems()[0], QUIET)
        self.assertEqual(self.problems(), [])

    def test_advice_for_a_file_the_worktree_settings_include(self):
        """M22."""
        elsewhere = tempfile.TemporaryDirectory()
        self.addCleanup(elsewhere.cleanup)
        included = Path(elsewhere.name, "inc").resolve()
        included.write_text(f"[user]\n\temail = {INBOX}\n")
        self.git("config", "extensions.worktreeConfig", "true")
        self.git("config", "--worktree", "include.path", str(included))
        self.assert_one(f"It is set in {included}, which the worktree settings include. Set a no-reply address: "
                        f"git config --file {included} --replace-all user.email")
        self.follow(self.problems()[0], QUIET)
        self.assertEqual(self.problems(), [])

    def test_advice_for_a_name_from_the_machine(self):
        """M23. A key set twice somewhere later would refuse plain git config."""
        self.git("config", "--unset", "user.name")
        with mock.patch.object(check_handoff, "would_write", return_value=f"{INBOX} <{QUIET}> 1 +0000"):
            self.assert_one("Git takes the name from the machine's account. Set one here: "
                            "git config --replace-all user.name <a name>. Then run the check again.")

    def test_name_read_as_utf8_beside_the_commit_encoding(self):
        """M28. In UTF-7 a plus sign hides what follows, and Git can still write the name as given."""
        self.git("config", "i18n.commitEncoding", "UTF-7")
        self.git("config", "user.name", "Mara mara+tram@mail.internal")
        self.assert_one("would commit under a name that holds an address, as author and committer.")


if __name__ == "__main__":
    unittest.main()
