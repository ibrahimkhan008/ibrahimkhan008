# Upstream CI validation

Before opening a contribution:

1. Read the upstream contributing guide and identify its existing workflow files.
2. Record the upstream base SHA and the exact candidate SHA.
3. Run the upstream project's documented test, lint, and build commands on the candidate.
4. Where permitted, run upstream workflows in your fork without adding access to production credentials. Review third-party actions and fork-specific restrictions.
5. Inspect every required job, including skipped jobs and aggregate checks. A skipped required job is not a successful validation.
6. Classify failures as candidate regressions, pre-existing failures, or environment limitations. Reproduce them before making changes.
7. Publish validation links and the tested SHA in the PR. Recheck the new head after any changes.

Never present a custom replacement workflow as equivalent to upstream validation unless the equivalence has genuinely been established.
