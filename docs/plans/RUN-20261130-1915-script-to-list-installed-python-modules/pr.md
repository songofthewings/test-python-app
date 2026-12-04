feat: add script to list installed Python modules

## Summary

Adds `check_modules.py`, a standard-library-only script that lists the Python modules installed in the local interpreter, or checks whether named modules are installed. Also adds the SDLC framework setup files (config, templates, CLAUDE.md block).

## Ticket

None (free-text request).

## Changes

- `check_modules.py`: no arguments lists every installed distribution with its version, sorted; with module names it reports each as installed or missing and exits 1 if any is missing, otherwise 0.
- `tests/test_check_modules.py`: unit tests (listing, versions, missing and edge-case names, exit codes, real CLI via subprocess).
- `.sdlc/config.yaml`, `.sdlc/templates/`, `CLAUDE.md` block, `.gitignore` entry for `.sdlc/config.local.yaml`, `docs/` placeholders (separate commit).

## Testing

- Build (`python3 -m compileall -q .`): pass.
- Tests (`python3 -m pytest -q`): 13 passed. pytest had to be installed locally first.
- Lint: not configured.
- Manual: `python3 check_modules.py json nope_xyz` prints `nope_xyz: MISSING` and exits 1.

## Review notes

Review found 8 minor/nit issues, all fixed (duplicate distributions in the listing, import-name semantics documented, broader error handling in the spec lookup, main() docstring, stronger tests). 1 finding dropped (dotted names importing parent packages is not a trust-boundary issue here). Arguments are import names, not distribution names (`yaml`, not `PyYAML`).
