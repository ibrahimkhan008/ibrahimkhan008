"""Check unstaged and staged patches for whitespace errors."""
from .git import run

def whitespace_findings(root):
    findings = []
    for label, args in (("unstaged", ()), ("staged", ("--cached",))):
        result = run(root, "diff", "--check", *args)
        if result.returncode:
            detail = (result.stdout + result.stderr).strip()
            findings.append({"scope": label, "detail": detail or "git diff --check failed"})
    return findings
