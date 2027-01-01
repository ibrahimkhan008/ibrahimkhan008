"""Run Git without invoking a shell."""
from pathlib import Path
import subprocess
import os

def run(root: Path, *args: str) -> subprocess.CompletedProcess:
    result = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True,
        text=False, check=False, env={**os.environ, "GIT_OPTIONAL_LOCKS": "0"},
    )
    result.stdout = result.stdout.decode("utf-8", "surrogateescape")
    result.stderr = result.stderr.decode("utf-8", "replace")
    return result

def repository_root(root: Path) -> Path:
    result = run(root, "rev-parse", "--show-toplevel")
    if result.returncode:
        raise ValueError(result.stderr.strip() or "Not a Git working tree")
    return Path(result.stdout.rstrip("\n"))
