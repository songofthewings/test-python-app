# Requirements: (no ticket) Clear description in check_modules output

Source: Free-text request: "add clear description to check_modules.py output"

## Problem statement

`check_modules.py` prints bare lines (`altgraph 0.17.2`, `json: installed (unknown version)`, `nope_xyz: MISSING`) with no heading and no summary. A reader cannot tell what is being listed, from which interpreter, or what the result means overall.

## Functional requirements

- R1: In listing mode (no arguments), print a heading that says what is listed, the number of distributions and which interpreter (`sys.executable`, Python version).
- R2: In check mode (names given), print a heading that says what is being checked and the interpreter.
- R3: In check mode, print a final summary line with the counts, e.g. `2 installed, 1 missing`.
- R4: The headings and summaries go to stderr. The stdout lines (`name version`, `name: installed (version)`, `name: MISSING`) stay exactly as they are today.
- R5: Exit codes stay as before (0, or 1 if any requested module is missing).
- R6: The `unknown version` case is explained once in the check-mode summary (it means importable, but no distribution of that name), only when it occurred.

## Non-functional requirements

- Python 3.9+, standard library only.

## Out of scope

- Changing the stdout line format, adding flags (`--help`, `--quiet`, JSON output) or colour.

## Open questions

- Q1: Should a quiet flag suppress the stderr text? Blocking: no. Assumption: not needed now; users can redirect stderr.

## Acceptance criteria

- [ ] `python3 check_modules.py 2>/dev/null` prints exactly the same stdout as before.
- [ ] Listing mode prints a heading with the count and interpreter on stderr.
- [ ] Check mode prints a heading and a `N installed, M missing` summary on stderr.
- [ ] The unknown-version explanation appears only when such a module was checked.
- [ ] Exit codes are unchanged; existing tests still pass; new tests cover stdout stability and the stderr text.
