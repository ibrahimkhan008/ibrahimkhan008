# Review checklist

Use this after implementing a fix and before requesting review.

- [ ] The reproduction fails on the base and passes on the candidate.
- [ ] Regression tests cover the actual broken behavior and a nearby edge case.
- [ ] Changes are limited to the issue; unrelated formatting is excluded.
- [ ] Existing project conventions, types and public interfaces are preserved.
- [ ] No credentials, generated artifacts or local configuration are committed.
- [ ] The exact head commit was tested using required upstream checks.
- [ ] Automated review findings were reviewed against the latest head.
- [ ] PR description explains impact, approach, tests and known limitations.
- [ ] Duplicate search was repeated on submission.

A checklist is a prompt for judgment, not proof by itself.
