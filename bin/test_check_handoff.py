"""Break one part of a small valid handoff at a time. Each must fail for its own reason."""

import importlib.machinery
import importlib.util
import subprocess
import tempfile
import re
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
loader = importlib.machinery.SourceFileLoader("check_handoff", str(HERE / "check-handoff"))
spec = importlib.util.spec_from_loader("check_handoff", loader)
check_handoff = importlib.util.module_from_spec(spec)
loader.exec_module(check_handoff)

TRAM = "48de5321250d36b72c17d9c306bd8b9286251962"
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
            ["git", "-C", str(self.root), "-c", "user.name=Test", "-c", "user.email=test@example.test",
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


if __name__ == "__main__":
    unittest.main()
