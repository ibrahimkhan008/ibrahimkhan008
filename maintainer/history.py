"""Read current branch, commit and configured upstream divergence."""
from .git import run

def head(root):
    branch = run(root, "symbolic-ref", "--quiet", "--short", "HEAD")
    commit = run(root, "rev-parse", "--verify", "HEAD")
    upstream = run(root, "rev-list", "--left-right", "--count", "HEAD...@{upstream}")
    ahead = behind = None
    if upstream.returncode == 0:
        ahead, behind = map(int, upstream.stdout.split())
    return {"branch": branch.stdout.strip() or None,
            "commit": commit.stdout.strip() if commit.returncode == 0 else None,
            "ahead": ahead, "behind": behind}
