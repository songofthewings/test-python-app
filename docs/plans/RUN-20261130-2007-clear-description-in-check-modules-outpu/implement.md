# Implementation (size S, main session)

Branch: feat/RUN-20261130-1915-script-to-list-installed-python-modules (stayed on the existing branch; PR #1 is open)

| Task | Status | Files | Notes |
|---|---|---|---|
| T1 | done | `check_modules.py` | stderr heading (count, interpreter), check-mode heading and `N installed, M missing.` summary, unknown-version note only when it occurred; helpers `_describe_interpreter`, `_say`; constant `UNKNOWN_VERSION`. stdout lines and exit codes unchanged. |
| T2 | done | `tests/test_check_modules.py` | new `DescriptionTest` (heading, counts, unknown-version note conditional, stdout stable via subprocess) |

Deviations from the plan: none. Pre-existing uncommitted (baseline): `.sdlc/config.yaml` (staged), run folders under `docs/plans/`.
Build and tests were not run here; step 6 does that.
