from contextlib import redirect_stdout
from io import StringIO
import json
from maintainer.cli import main
from .helpers import GitCase

class CliTests(GitCase):
    def test_json_and_success(self):
        output = StringIO()
        with redirect_stdout(output):
            code = main([str(self.root), "--json"])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(output.getvalue())["blockers"], [])

    def test_blocker_exit(self):
        (self.root / "tracked.txt").write_text("bad \n")
        with redirect_stdout(StringIO()):
            self.assertEqual(main([str(self.root)]), 1)
