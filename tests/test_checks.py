from maintainer.checks import inspect
from .helpers import GitCase

class CheckTests(GitCase):
    def test_clean_tree(self):
        report = inspect(self.root)
        self.assertEqual(report["blockers"], [])
        self.assertEqual(report["changes"], [])

    def test_report_does_not_modify_files(self):
        file = self.root / "tracked.txt"
        file.write_text("change \n")
        before = file.read_bytes()
        report = inspect(self.root)
        self.assertTrue(report["blockers"])
        self.assertEqual(file.read_bytes(), before)
        self.assertEqual(len(report["changes"]), 1)
