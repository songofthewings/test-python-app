# Research

## Sources consulted
- `check_modules.py` (committed in 1e1618b on the open PR #1 branch), `tests/test_check_modules.py`, `requirements.md` of this run. No Confluence or Jira sources are configured.

## Findings
- All output is in `main()` (`check_modules.py:49-67`): `print("%s %s")` for listing (line 59), `print("%s: MISSING")` (65) and `print("%s: installed (%s)")` (67) for checking.
- Existing tests capture stdout only via `run_main` (`tests/test_check_modules.py:25`, `contextlib.redirect_stdout`). They assert exact stdout lines (e.g. `["a 1.0", "b 2"]`), so stdout must stay unchanged (R4).
- CLI tests (`CliTest`) use subprocess with stderr piped, so extra stderr text does not break them.
- `sys.executable` and `sys.version_info` are available for the interpreter description (R1, R2).

## Constraints
- Python 3.9, standard library only. stdout format frozen; new text only on stderr.
- The code to change is already in the open PR #1. This run's branch is the same feature branch, so changes will land as an extra commit on PR #1 unless a new branch is chosen at step 5.

## Unknowns
- Whether the user wants this on the same branch or a new one (asked at step 5).
