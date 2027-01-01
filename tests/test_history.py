from maintainer.history import head
from .helpers import GitCase

class HistoryTests(GitCase):
    def test_no_upstream(self):
        value = head(self.root)
        self.assertIsNotNone(value["commit"])
        self.assertIsNone(value["ahead"])
        self.assertIsNotNone(value["branch"])

    def test_detached(self):
        self.git("checkout", "--detach", "HEAD")
        self.assertIsNone(head(self.root)["branch"])
