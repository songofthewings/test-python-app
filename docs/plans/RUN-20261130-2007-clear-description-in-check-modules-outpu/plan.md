# Plan: (no ticket) Clear description in check_modules output

Status: DRAFT · Size: S · Revision: 1

## Complexity assessment

| Factor | Score | Note |
|---|---|---|
| Modules or layers touched | 0 | One file, `main()` plus a small helper |
| Schema or data change | 0 | None |
| Public contract change | 1 | stdout is frozen on purpose; new text only on stderr |
| Security surface | 0 | Output text only |
| Unknowns | 0 | Behaviour fully specified in requirements |
| Test impact | 1 | Existing tests capture stdout only; new tests must capture stderr too |
| Cross-repo impact | 0 | None |

Result: S (total 2). Small output change in one file, done in the main session.

## Approach

In `check_modules.py`, write the descriptive text to `sys.stderr` and leave the stdout `print` calls untouched:
- Listing mode: heading `Installed Python distributions (N) in <sys.executable> (Python X.Y.Z):` before the lines.
- Check mode: heading `Checking N module(s) in <sys.executable> (Python X.Y.Z). Names are import names:` before the lines, and a summary `A installed, B missing.` after them. If any result is `unknown version`, add one line: `"unknown version" means the module is importable but has no distribution of that name.`
- A small helper `_describe_interpreter()` returns the `<executable> (Python X.Y.Z)` text so it is testable.

Rejected: putting text on stdout (breaks anyone parsing the lines and the existing tests); a `--quiet` flag (out of scope, stderr can be redirected).

Branch: the code is already in PR #1 (feature branch). Step 5 asks whether to add this on the same branch (it then lands in PR #1) or on a new branch.

## Tasks

| ID | Task | Agent | Files | Depends on | Acceptance |
|---|---|---|---|---|---|
| T1 | Add stderr headings, summary and unknown-version note (R1-R3, R6); stdout and exit codes unchanged (R4, R5) | implementer | `check_modules.py` | none | Listing prints the heading with count and interpreter on stderr; check mode prints heading and `N installed, M missing`; unknown-version note only when it occurred; stdout lines identical to before |
| T2 | Tests for stderr text and stdout stability | test-writer | `tests/test_check_modules.py` | T1 | Cover: stdout unchanged with stderr discarded; listing heading with count; check heading and summary counts; unknown-version note present only when applicable; exit codes 0 and 1 unchanged; existing tests pass |

## Risks and open questions

- Q1 (non-blocking): no quiet flag; assumption stated in requirements.
- Existing stdout-only tests stay valid; `contextlib.redirect_stderr` is needed in new tests so test output stays clean.

## Requirement coverage

R1, R2 -> T1, T2. R3 -> T1, T2. R4, R5 -> T1, T2 (stability tests). R6 -> T1, T2.

## Revisions

