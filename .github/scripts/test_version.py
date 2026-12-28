import unittest

from version import next_version


class SemverTests(unittest.TestCase):
    def test_bumps(self):
        cases = [
            (["docs: update examples", "ci: update Actions"], None),
            (["fix(eddsa): repair fixture"], "0.5.2"),
            (["perf: faster parsing"], "0.5.2"),
            (["feat: add support", "fix: repair fixture"], "0.6.0"),
            (["fix: repair fixture", "feat(jwt)!: change API"], "1.0.0"),
            (["refactor: simplify\n\nBREAKING CHANGE: remove API"], "1.0.0"),
        ]
        for messages, expected in cases:
            with self.subTest(messages=messages):
                self.assertEqual(next_version("0.5.1", messages), expected)
