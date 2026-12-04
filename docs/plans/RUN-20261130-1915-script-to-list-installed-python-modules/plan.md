# Plan: (no ticket) Script to list installed Python modules

Status: DRAFT · Size: S · Revision: 1

## Complexity assessment

| Factor | Score | Note |
|---|---|---|
| Modules or layers touched | 0 | One new file plus one test file |
| Schema or data change | 0 | None |
| Public contract change | 0 | New CLI, no existing contract |
| Security surface | 0 | Read-only inspection of the local environment |
| Unknowns | 1 | pytest not installed, so the configured test command fails |
| Test impact | 1 | First tests in the repo, no test setup yet |
| Cross-repo impact | 0 | None |

Result: S (total 2). Small stdlib-only script, implemented in the main session.

## Approach

`check_modules.py` (repo root, stdlib only, Python 3.9 compatible):
- `list_installed()` returns a sorted list of `(name, version)` from `importlib.metadata.distributions()`.
- `check_modules(names)` returns `{name: version_or_None}`. A module counts as installed when `importlib.util.find_spec(name)` finds it. The version is best effort via `importlib.metadata.version`, shown as "unknown version" when the import name differs from the distribution name.
- `main(argv)` prints the report and returns the exit code (0, or 1 if any requested module is missing). `if __name__ == "__main__": sys.exit(main())`.

Tests use stdlib `unittest` in `tests/test_check_modules.py`, because pytest is not installed locally. unittest tests also run under pytest, so the configured test command keeps working once pytest is installed.

Rejected: parsing `pip list` output (slower, needs pip, fragile); `pkg_resources` (deprecated).

Commits (step 8):
- Commit A: SDLC setup files you named explicitly: `.sdlc/config.yaml`, `.sdlc/templates/`, the `CLAUDE.md` block. `.gitignore` and the `docs/` `.gitkeep` files go with it only if you confirm at G3.
- Commit B: `check_modules.py` and its tests (plus the run folder only if you want it tracked).

## Tasks

| ID | Task | Agent | Files | Depends on | Acceptance |
|---|---|---|---|---|---|
| T1 | Implement listing, checking and CLI (R1-R4) | implementer | `check_modules.py` | none | `python3 check_modules.py` lists distributions with versions, sorted; named modules reported installed or missing; exit 1 if any missing, else 0; functions importable |
| T2 | Unit tests with stdlib unittest (R2-R4) | test-writer | `tests/test_check_modules.py` | T1 | Covers: sorted listing, installed name found (e.g. `sys`, `json`), missing name reported missing, exit code 0 and 1 from `main` |
| T3 | Commit the SDLC setup files (R5) | main session | `.sdlc/config.yaml`, `.sdlc/templates/`, `CLAUDE.md` | none | Separate commit containing only those files (plus any extras confirmed at G3) |

## Risks and open questions

- Import name vs distribution name differ (`yaml` vs `PyYAML`); handled by checking the import name, version best effort.
- `python3 -m pytest -q` (configured test command) fails here because pytest is missing. Step 6 will run `python3 -m unittest discover -s tests -q` instead; the config is not changed unless you ask.
- Q2 from requirements: whether `.gitignore` and `docs/**/.gitkeep` join the setup commit; asked at G3.

## Requirement coverage

R1-R4 -> T1, T2. R5 -> T3. All acceptance criteria map to T1-T3.

## Revisions

