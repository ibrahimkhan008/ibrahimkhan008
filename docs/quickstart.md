# Quickstart

Requirements: Python 3.10+ and Git on PATH. No Python dependencies are required.

Clone this repository, enter its root directory, and run:

```sh
python -m maintainer /path/to/your/other/repo
python -m maintainer /path/to/your/other/repo --json
python -m unittest discover -v
```

On Windows, use `py -3` if `python` is not available.

The first command prints a readable report. The second emits a JSON object for scripts.

Exit codes: 0 = no local blockers found, 1 = one or more blockers, 2 = invalid input or Git execution error. A zero exit code is not evidence that external CI has passed.
