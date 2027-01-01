from maintainer.diff import whitespace_findings
from .helpers import GitCase

class DiffTests(GitCase):
    def test_clean(self):
        self.assertEqual(whitespace_findings(self.root), [])

    def test_unstaged_and_staged(self):
        (self.root / "tracked.txt").write_text("bad trailing space \n")
        self.assertEqual(whitespace_findings(self.root)[0]["scope"], "unstaged")
        self.git("add", "tracked.txt")
        self.assertEqual(whitespace_findings(self.root)[0]["scope"], "staged")
