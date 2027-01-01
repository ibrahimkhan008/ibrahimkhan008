# Ibrahim Khan

I build developer tools, self-hosted software, and automation.

- [DevShift](https://github.com/ibrahimkhan008/devshift) — local-first migration for AI coding environments.
- [Sendio](https://github.com/ibrahimkhan008/Sendio) — self-hosted transactional email infrastructure.
- [Website](https://builtbyidk.dev)

## Open-source maintenance toolkit

This repository also hosts small, dependency-free utilities and checklists for preparing reliable open-source contributions. They are intended for local use and do not modify remote repositories.

### Use the toolkit

```sh
python -m maintainer /path/to/repository
python -m maintainer /path/to/repository --json
python -m unittest discover -v
```

- [Quickstart](docs/quickstart.md) and [report format](docs/report-format.md)
- [Upstream CI validation](docs/ci-validation.md)
- [Duplicate PR research](docs/duplicate-check.md)
- [Review checklist](docs/review-checklist.md) and [PR worksheet](docs/pr-template.md)

The checks are local only: they do not establish that remote CI has passed. Python 3.10+ and Git are required.
