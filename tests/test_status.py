import unittest
from maintainer.status import parse_status, changes
from .helpers import GitCase

class ParserTests(unittest.TestCase):
    def test_spaces_and_newlines(self):
        entries = parse_status("?? a b\nc\0 M tracked\0")
        self.assertTrue(entries[0].untracked)
        self.assertEqual(entries[0].path, "a b\nc")
        self.assertEqual(entries[1].worktree, "M")

    def test_rename_source(self):
        result = parse_status("R  new name\0old name\0")
        self.assertEqual(result[0].original, "old name")

    def test_conflict(self):
        self.assertTrue(parse_status("UU conflicted\0")[0].conflicted)

    def test_malformed(self):
        with self.assertRaises(ValueError):
            parse_status("R  missing source\0")

class LiveStatusTests(GitCase):
    def test_live_untracked(self):
        (self.root / "new file").write_text("hello")
        self.assertTrue(changes(self.root)[0].untracked)
