from maintainer.checks import inspect
from maintainer.report import render
from .helpers import GitCase

class ReportTests(GitCase):
    def test_honest_clean_report(self):
        text = render(inspect(self.root))
        self.assertIn("Changed paths: 0", text)
        self.assertIn("Upstream CI and tests still need verification.", text)
