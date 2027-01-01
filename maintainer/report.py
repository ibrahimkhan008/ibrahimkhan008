"""Format a human-readable local review report."""
import json

def render(report):
    revision = report["revision"]
    lines = [
        f"Repository: {report['root']}",
        f"Branch: {revision['branch'] or '(detached)'}",
        f"Commit: {revision['commit'] or '(unborn)'}",
        f"Changed paths: {len(report['changes'])}",
    ]
    if revision["ahead"] is not None:
        lines.append(f"Local upstream: {revision['ahead']} ahead / {revision['behind']} behind")
    else:
        lines.append("Local upstream: not configured or unavailable")
    for entry in report["changes"]:
        path = json.dumps(entry["path"], ensure_ascii=True)
        lines.append(f"  {entry['index']}{entry['worktree']} {path}")
    for finding in report["whitespace"]:
        lines.append(f"Whitespace ({finding['scope']}): {finding['detail']}")
    lines.extend(f"BLOCKER: {b}" for b in report["blockers"])
    if not report["blockers"]:
        lines.append("No local blockers detected. Upstream CI and tests still need verification.")
    return "\n".join(lines)
