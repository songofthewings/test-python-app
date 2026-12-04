# Review: Review: Script to list installed Python modules

Scope: working tree vs 8a5691e, 2 code files (check_modules.py, tests/test_check_modules.py) · Languages: python · Build and lint: build pass, tests pass (attempt 2), lint not configured

## Summary

Small stdlib script that works as specified. Findings are mostly about test strength and edge-case semantics of import names vs distribution names.

## Findings

### F1 [severity: minor] Version reporting and the 'unknown version' branch are untested

- Location: `tests/test_check_modules.py:33`
- Lens: tests
- Evidence: test_installed_module_is_found only asserts the value is not None; the PackageNotFoundError branch (check_modules.py:37-40) and real version output are never asserted. R3 requires reporting the version.
- Suggested fix: Patch importlib.metadata.version to return a fixed value and to raise PackageNotFoundError; assert the results and that main() prints 'json: installed (<version>)'.
- Verification: downgraded
- Decision: fix

### F2 [severity: minor] list_installed tests depend on the real environment

- Location: `tests/test_check_modules.py:22`
- Lens: tests
- Evidence: Tests read real distributions; an empty list passes vacuously; dedup and skipping of entries with no Name (check_modules.py:15-19) are untested; main([]) output format not checked.
- Suggested fix: Patch importlib.metadata.distributions with fakes (mixed case, a duplicate, Name=None); assert the exact list and main([]) output.
- Verification: downgraded
- Decision: fix

### F3 [severity: minor] Shadowed duplicate distributions overwrite the active one

- Location: `check_modules.py:20`
- Lens: correctness
- Evidence: found[name]=dist.version runs unconditionally, so a later shadowed copy replaces the version of the copy Python would import; names are not normalized.
- Suggested fix: Keep the first occurrence: 'if name and name not in found'.
- Verification: confirmed
- Decision: fix

### F4 [severity: minor] Named-argument check mixes import names and distribution names

- Location: `check_modules.py:35`
- Lens: correctness
- Evidence: find_spec takes an import name, metadata.version a distribution name. 'pytest-cov' is reported MISSING though listed; 'yaml' shows 'unknown version'. Non-listed exceptions from a parent package import propagate as a traceback.
- Suggested fix: Document that arguments are import names; optionally fall back to a distribution lookup; catch Exception in _find_spec.
- Verification: confirmed
- Decision: fix

### F6 [severity: nit] No test of the real CLI entry point or exit code

- Location: `tests/test_check_modules.py:14`
- Lens: tests
- Evidence: Only main(argv) with explicit lists is called; the sys.argv branch and __main__ wiring are never run.
- Suggested fix: Add subprocess tests asserting returncode 1 for a missing name and 0 for 'json'.
- Verification: downgraded
- Decision: fix

### F7 [severity: nit] Edge cases of _find_spec error handling are untested

- Location: `tests/test_check_modules.py:37`
- Lens: tests
- Evidence: Inputs such as '' (ValueError) and 'no_such_pkg.sub' are not exercised.
- Suggested fix: Add cases asserting check_modules(['', 'no_such_pkg.sub']) returns None for both.
- Verification: downgraded (Handling works; coverage gap only ('' returns None, no ValueError).)
- Decision: fix

### F8 [severity: nit] Public function main() has no docstring

- Location: `check_modules.py:45`
- Lens: style
- Evidence: list_installed and check_modules have docstrings; main does not, despite non-obvious behaviour (argv fallback, return value is exit code).
- Suggested fix: Add a docstring.
- Verification: downgraded
- Decision: fix

### F9 [severity: nit] Exit-0 test does not check per-name output

- Location: `tests/test_check_modules.py:47`
- Lens: tests
- Evidence: test_all_installed_exits_zero checks only the exit code and absence of MISSING; a main() that printed nothing would pass.
- Suggested fix: Assert 'json: installed' and 'sys: installed' appear.
- Verification: confirmed
- Decision: fix

## Dropped by the adversarial pass

- F5 `check_modules.py:26` Dotted module names make find_spec import and run parent packages: Names come from the user running the script; no trust boundary.

## Decisions (G2)

| Finding | Decision | Ticket / note |
|---|---|---|
| F1 | fix |  |
| F2 | fix |  |
| F3 | fix |  |
| F4 | fix |  |
| F6 | fix |  |
| F7 | fix |  |
| F8 | fix |  |
| F9 | fix |  |
