"""Collect actionable readiness findings without making changes."""
from dataclasses import asdict
from .git import repository_root
from .status import changes
from .diff import whitespace_findings
from .history import head

def inspect(path):
    root = repository_root(path)
    entries = changes(root)
    revision = head(root)
    whitespace = whitespace_findings(root)
    blockers = []
    if any(c.conflicted for c in entries):
        blockers.append("Resolve merge conflicts before contributing.")
    if whitespace:
        blockers.append("Review staged and unstaged whitespace findings.")
    if revision["behind"]:
        blockers.append("Current branch is behind its locally known upstream.")
    return {"root": str(root), "revision": revision,
            "changes": [asdict(c) for c in entries],
            "whitespace": whitespace, "blockers": blockers}
