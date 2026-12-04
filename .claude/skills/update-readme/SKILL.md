---
name: update-readme
description: Update README.md so it matches the current code. Use after a change to the CLI, its options, output or requirements, or when the user asks to refresh, fix or extend the README.
---

# update-readme

Keep `README.md` accurate and short.

1. Read `README.md` and the code it describes (`check_modules.py`, its docstring and `--help`-like usage text), plus `git diff` or `git log -5` for what changed.
2. Run the real commands (`python3 check_modules.py`, `python3 check_modules.py json nope_xyz`) and compare with the README: usage, examples, exit codes, what goes to stdout and what to stderr.
3. Edit only the sections that are out of date or missing. Keep the existing structure and tone. Cover: what it does, requirements (Python version), usage with examples, output format, exit codes, how to run the tests (`python3 -m pytest -q`).
4. Examples must be real output copied from step 2, not invented.
5. Do not touch code, config or other docs. Show a short summary of the README changes and leave committing to the user or the SDLC commit step.
