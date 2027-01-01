"""Parse machine-readable porcelain status, including rename records."""
from dataclasses import dataclass
from .git import run

@dataclass(frozen=True)
class Change:
    index: str
    worktree: str
    path: str
    original: str | None = None

    @property
    def untracked(self):
        return self.index == "?" and self.worktree == "?"

    @property
    def conflicted(self):
        return self.index + self.worktree in {"DD", "AU", "UD", "UA", "DU", "AA", "UU"}

def parse_status(raw: str) -> list[Change]:
    parts = raw.split("\0")
    out = []
    i = 0
    while i < len(parts) and parts[i]:
        record = parts[i]
        if len(record) < 4 or record[2] != " ":
            raise ValueError("Malformed Git status record")
        i += 1
        original = None
        if "R" in record[:2] or "C" in record[:2]:
            if i >= len(parts) or not parts[i]:
                raise ValueError("Missing rename source")
            original = parts[i]
            i += 1
        out.append(Change(record[0], record[1], record[3:], original))
    return out

def changes(root):
    result = run(root, "status", "--porcelain=v1", "-z", "--untracked-files=all")
    if result.returncode:
        raise ValueError(result.stderr.strip())
    return parse_status(result.stdout)
