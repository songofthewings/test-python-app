feat(check_modules): add clear description to output

## Summary

`check_modules.py` printed bare lines, so a reader could not tell what was listed, from which interpreter, or what the result meant. It now prints a heading and a summary line. The text goes to stderr, so stdout lines and exit codes are unchanged for scripts.

## Ticket

None (free-text request).

## Changes

- Listing mode: heading with distribution count and interpreter path and version.
- Check mode: heading with the number of unique modules and interpreter, then a summary such as `2 installed, 1 missing.`
- A note explains "unknown version" once, only when it occurred.
- Tests for the description, duplicate names, all-missing, the note appearing once, and exact stdout in both CLI modes.

## Testing

- `python3 -m compileall -q .`: pass.
- `python3 -m pytest -q`: 22 passed.
- Deploy to dev (build-and-deploy.yml, run 46508954425): success, including test-smoke.

## Review notes

3 findings kept (1 minor, 2 nits) and all fixed: the heading now counts unique names, and the test gaps were filled. 2 more were dropped by the adversarial pass. No open items.

---- driver notes ----
Branch feat/RUN-20261130-1915-script-to-list-installed-python-modules already has open PR #1 (base main). Pushing commit c182b49 updated it, so a second PR cannot be created from the same head.
