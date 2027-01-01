# JSON report fields and limitations

| Field | Meaning |
| --- | --- |
| root | Local Git working-tree root |
| revision.branch | Current branch name or null for detached HEAD |
| revision.commit | Full HEAD SHA or null for an unborn branch |
| revision.ahead, revision.behind | Divergence from locally known upstream, or null when unavailable |
| changes | Porcelain index/worktree codes, path and optional original path |
| whitespace | Findings from staged and unstaged Git diff checks |
| blockers | Local findings requiring review |

The report does not fetch remotes, inspect GitHub Actions, evaluate tests, scan secrets, or decide whether a pull request is mergeable. Upstream divergence may be stale until the user fetches independently. Untracked and ignored files are not checked for whitespace.

Treat generated reports as potentially sensitive: they may include local paths and diff snippets. Redact before sharing.
