"""Isolated Git fixture; never touches a user's working tree."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from maintainer.git import run

class GitCase(TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.git("init", "-q")
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "commit.gpgsign", "false")
        (self.root / "tracked.txt").write_text("original\n")
        self.git("add", ".")
        self.git("commit", "-qm", "fixture")

    def git(self, *args):
        result = run(self.root, *args)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout
