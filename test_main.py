import tempfile
import unittest
from pathlib import Path

from main import LINE, write_entry


class StatusLineTests(unittest.TestCase):
    def test_line_fits_gate(self):
        self.assertGreaterEqual(len(LINE), 1)
        self.assertLessEqual(len(LINE), 140)
        self.assertTrue(LINE.strip())
        self.assertNotIn("\n", LINE)

    def test_line_is_a_3am_bot_alert(self):
        self.assertIn("03:00", LINE)
        self.assertIn("alert", LINE.lower())
        self.assertIn("down", LINE.lower())

    def test_write_entry_writes_exact_line_as_utf8(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "nested" / "entry.txt"
            write_entry(target)
            self.assertEqual(target.read_text(encoding="utf-8"), LINE)


if __name__ == "__main__":
    unittest.main()
