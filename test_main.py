"""Tests for the Bitcoin Closing Price entry's main.py.

Run with: python3 -m unittest test_main -v
"""

import os
import stat
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import main


class ReadEntryTests(unittest.TestCase):
    def write_tmp(self, data):
        fd, path = tempfile.mkstemp()
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
        self.addCleanup(os.unlink, path)
        return path

    def test_reads_and_strips(self):
        path = self.write_tmp(b"  $48,120. The close presses $48,000.  \n")
        self.assertEqual(main.read_entry(path), "$48,120. The close presses $48,000.")

    def test_crlf_normalized(self):
        path = self.write_tmp(b"line one\r\nline two\r\n")
        self.assertEqual(main.read_entry(path), "line one\nline two")

    def test_bom_tolerated(self):
        path = self.write_tmp(b"\xef\xbb\xbf$48,120.")
        self.assertEqual(main.read_entry(path), "$48,120.")

    def test_empty_rejected(self):
        path = self.write_tmp(b"   \n")
        with self.assertRaises(ValueError):
            main.read_entry(path)

    def test_overlong_rejected(self):
        path = self.write_tmp(("x" * (main.MAX_CHARS + 1)).encode())
        with self.assertRaises(ValueError):
            main.read_entry(path)


class WriteOutputTests(unittest.TestCase):
    def test_writes_world_readable_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            old = main.OUTPUT_DIR
            main.OUTPUT_DIR = tmp
            try:
                out_path = main.write_output("hello entry")
            finally:
                main.OUTPUT_DIR = old
            with open(out_path, encoding="utf-8") as handle:
                self.assertEqual(handle.read(), "hello entry")
            self.assertEqual(stat.S_IMODE(os.stat(out_path).st_mode), 0o644)


if __name__ == "__main__":
    unittest.main()
