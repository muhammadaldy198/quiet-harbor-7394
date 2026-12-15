import os
import subprocess
import sys
import tempfile
import unittest

import main

HERE = os.path.dirname(os.path.abspath(__file__))
EXPECTED = 'Quick fix shipped after a 3-day rewrite! QA closed the bug: "Cannot reproduce. App not found."'


def run_entry(path):
    env = dict(os.environ, ENTRY_OUTPUT=path)
    subprocess.run([sys.executable, "-P", "-s", os.path.join(HERE, "main.py")],
                   env=env, cwd="/", check=True)
    with open(path, "rb") as f:
        return f.read()


class LineTests(unittest.TestCase):
    def test_exact_line(self):
        self.assertEqual(main.LINE, EXPECTED)

    def test_length_gate(self):
        self.assertTrue(1 <= len(main.LINE) <= 280)
        self.assertLessEqual(len(main.LINE), 100)

    def test_anchors(self):
        self.assertTrue(main.LINE.startswith("Quick fix"))
        self.assertIn("3-day rewrite", main.LINE)
        self.assertIn("QA", main.LINE)
        self.assertTrue(main.LINE.endswith('App not found."'))

    def test_validate_rejects(self):
        for bad in ["", "x" * 281, "two\nlines", " padded", "trail ", None, 42]:
            with self.assertRaises(ValueError, msg=repr(bad)):
                main.validate(bad)

    def test_validate_accepts(self):
        self.assertEqual(main.validate("ok"), "ok")
        self.assertEqual(main.validate("y" * 280), "y" * 280)

    def test_output_path(self):
        self.assertEqual(main.output_path({}), "/output/entry.txt")
        self.assertEqual(main.output_path({"ENTRY_OUTPUT": ""}), "/output/entry.txt")
        self.assertEqual(main.output_path({"ENTRY_OUTPUT": "/tmp/x.txt"}), "/tmp/x.txt")


class OutputTests(unittest.TestCase):
    def test_file_bytes_and_determinism(self):
        with tempfile.TemporaryDirectory() as d:
            a = run_entry(os.path.join(d, "a", "entry.txt"))
            b = run_entry(os.path.join(d, "b", "entry.txt"))
        self.assertEqual(a, b)
        self.assertEqual(a.decode("utf-8"), EXPECTED)
        self.assertFalse(a.endswith(b"\n"))


if __name__ == "__main__":
    unittest.main()


