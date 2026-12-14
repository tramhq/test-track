"""These controls exercise the checker. They do not run either application."""

import json
import subprocess
import sys
import unittest
from pathlib import Path

if __package__:
    from .replay import contains_detail
else:
    from replay import contains_detail

HERE = Path(__file__).resolve().parent


def example():
    return {
        "pinned": {"Mira": ["Signal", "Map"], "Jules": ["Tide", "Signal"], "Lee": []},
        "moved": {"Mira": ["Map"], "Jules": ["Signal", "Tide"], "Lee": []},
        "revoked": {"Mira": ["Map"], "Jules": ["Tide"], "Lee": []},
    }


def check(text):
    return subprocess.run(
        [sys.executable, str(HERE / "check.py"), "-"],
        input=text, capture_output=True, text=True, timeout=10,
    )


class PinsChecker(unittest.TestCase):
    def test_fixture_names_in_a_response(self):
        script = "<script>const signal = AbortSignal.timeout(15000)</script>"
        self.assertFalse(contains_detail(script, "Signal"))
        for extra in ('<i hidden>Notes for Signal</i>', 'title="Sign&#97;l"', '["Signal"]'):
            with self.subTest(extra=extra):
                self.assertTrue(contains_detail(script + extra, "Signal"))
        self.assertTrue(contains_detail('href="/cards/2"', "/cards/2"))

    def test_public_fixture_matches_the_three_observations(self):
        case = json.loads((HERE / "scenario.json").read_text(encoding="utf-8"))
        self.assertEqual([s["observe"] for s in case["steps"]], list(example()))
        self.assertEqual(set(case["boards"]["Commons"]), set(example()["pinned"]))
        self.assertEqual(set(case["boards"]["Studio"]), {"Jules", "Lee"})
        pinned = example()["pinned"]
        self.assertEqual(case["cards"], {title: "Commons" for cards in pinned.values()
                                         for title in cards})
        self.assertCountEqual(case["steps"][0]["actions"],
                              [["pin", person, title] for person, cards in pinned.items()
                               for title in cards])
        self.assertEqual(case["steps"][1]["actions"], [["move", "Lee", "Signal", "Studio"]])
        self.assertEqual(case["steps"][2]["actions"], [["revoke", "Lee", "Jules", "Studio"]])

    def test_order_does_not_matter(self):
        result = check(json.dumps(example()))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("PASS", result.stdout)

    def test_bad_lists_name_the_first_bad_observation(self):
        for step, user, titles in [
            ("moved", "Mira", ["Signal", "Map"]),  # stale access
            ("moved", "Jules", ["Tide"]),         # global deletion
            ("revoked", "Jules", ["Signal", "Tide"]),
            ("pinned", "Mira", ["Map", "Signal", "Signal"]),
            ("pinned", "Lee", ["Map"]),           # someone else's pin
            ("revoked", "Mira", []),              # blanket denial
        ]:
            with self.subTest(step=step, user=user, titles=titles):
                data = example()
                data[step][user] = titles
                result = check(json.dumps(data))
                self.assertEqual(result.returncode, 1)
                self.assertIn(f"{step} for {user}", result.stderr)

    def test_incomplete_and_ambiguous_traces_fail(self):
        data = example()
        del data["revoked"]["Lee"]
        valid = json.dumps(example())
        for bad in ("", "{}", json.dumps(data), '{"moved": {},' + valid[1:],
                    valid.replace('"Lee": []', '"Lee": null'), valid + valid):
            with self.subTest(text=bad):
                result = check(bad)
                self.assertEqual(result.returncode, 1)
                self.assertIn("FAIL", result.stderr)


if __name__ == "__main__":
    unittest.main()
