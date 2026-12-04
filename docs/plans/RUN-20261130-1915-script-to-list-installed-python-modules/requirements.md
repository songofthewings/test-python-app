# Requirements: (no ticket) Script to list installed Python modules

Source: Free-text request: "Create a simple script that checks which python modules are installed locally. Commit .sdlc/config.yaml, .sdlc/templates/ and the CLAUDE.md block."

## Problem statement

The project has no code yet. The user wants a small script that reports which Python modules are installed in the local environment. Separately, the SDLC setup files created by /sdlc:init must be committed.

## Functional requirements

- R1: A single script `check_modules.py` at the repo root, standard library only, runnable as `python3 check_modules.py`.
- R2: With no arguments, it prints every installed distribution with its version, sorted by name (uses `importlib.metadata`).
- R3: With one or more module names as arguments, it reports for each whether it is installed (and its version), and exits 1 if any is missing, otherwise 0.
- R4: The logic lives in importable functions (for unit tests); the CLI is a thin `main()` behind `if __name__ == "__main__"`.
- R5: Commit `.sdlc/config.yaml`, `.sdlc/templates/` and the managed block in `CLAUDE.md` (the user named these explicitly). The commit must not include unrelated files.

## Non-functional requirements

- Works on Python 3.9+ (the local interpreter is 3.9.6), no third-party dependencies.

## Out of scope

- Installing or upgrading modules; checking virtual environments other than the running interpreter; packaging.

## Open questions

- Q1: Should the script list all modules or check named ones? Blocking: no. Assumption: both (R2 and R3).
- Q2: The request names the config files to commit, but the commit step normally stages only the run's own files. Blocking: no. Assumption: one extra commit for the SDLC setup files (`.sdlc/`, `CLAUDE.md`; `.gitignore` and `docs/.gitkeep` files are referenced by that setup, so they are proposed at G3 for the user to confirm), separate from the script commit.

## Acceptance criteria

- [ ] `python3 check_modules.py` lists installed distributions with versions, sorted.
- [ ] `python3 check_modules.py pytest nonexistent_pkg_xyz` reports installed/missing per name and exits 1 when any is missing.
- [ ] `python3 check_modules.py <installed-only names>` exits 0.
- [ ] Unit tests cover list, found, missing and exit-code behaviour.
- [ ] The SDLC setup files are committed, with no unrelated files.
