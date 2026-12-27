import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import main


class TestEntry(unittest.TestCase):
    def test_entry_is_single_line_within_limit(self):
        self.assertNotIn("\n", main.ENTRY)
        self.assertGreaterEqual(len(main.ENTRY), 1)
        self.assertLessEqual(len(main.ENTRY), 160)

    def test_entry_covers_the_classic_offences(self):
        lowered = main.ENTRY.lower()
        for word in ("fish", "splatter", "mug", "beeping"):
            self.assertIn(word, lowered)

    def test_validate_rejects_multiline_and_overlong(self):
        with self.assertRaises(ValueError):
            main.validate("line one\nline two")
        with self.assertRaises(ValueError):
            main.validate("x" * 161)
        with self.assertRaises(ValueError):
            main.validate("")

    def test_validate_accepts_exactly_160_chars(self):
        text = "x" * 160
        self.assertEqual(main.validate(text), text)

    def test_main_writes_entry_to_override_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.dict(os.environ, {"MAKEFUN_OUTPUT_DIR": tmp}):
                path = main.main()
            self.assertEqual(path, Path(tmp) / "entry.txt")
            written = path.read_text(encoding="utf-8")
            self.assertEqual(written, main.ENTRY + "\n")
            self.assertEqual(len(written.strip()), len(main.ENTRY))


if __name__ == "__main__":
    unittest.main()
