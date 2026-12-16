import re
import unittest
from pathlib import Path

WORKFLOWS = Path(__file__).resolve().parents[2] / ".github/workflows"
FILES = ("CI.yml", "release.yml")
CTEST = re.compile(r"^\s*(?:run:\s*)?ctest\s")


class CtestNoTestsFlagTests(unittest.TestCase):
    def test_every_direct_ctest_call_fails_on_zero_tests(self):
        calls = []
        for name in FILES:
            text = (WORKFLOWS / name).read_text(encoding="utf-8")
            text = re.sub(r"\\\n\s*", " ", text)
            for line in text.splitlines():
                if CTEST.match(line):
                    calls.append((name, line.strip()))
        self.assertGreaterEqual(len(calls), 1)
        for name, line in calls:
            with self.subTest(file=name):
                self.assertIn("--no-tests=error", line)


if __name__ == "__main__":
    unittest.main()
