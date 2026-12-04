# Commit

Branch: feat/RUN-20261130-1915-script-to-list-installed-python-modules (base: main)

## Files to include
- check_modules.py: stderr heading, summary line and unknown-version note; heading counts unique names (F1)
- tests/test_check_modules.py: tests for the description, duplicates, all-missing, note once, exact CLI stdout
- docs/plans/RUN-20261130-2007-clear-description-in-check-modules-outpu/{implement,plan,request,requirements,research,review,verify}.md: run docs (history of the change travels with it)

## Left out
- .sdlc/config.yaml: already staged/dirty before the run
- docs/plans/RUN-20261130-1915-.../: files of the earlier run, not this work
- this run's state.json, baseline.json, review.diff, review-findings.json: machine files

## Message
feat(check_modules): add clear description to output

Print a short heading and a summary line so a reader can tell what the
script is listing or checking, and in which interpreter. The text goes
to stderr, so stdout lines and exit codes stay the same for scripts.
Repeated names are counted once, and a note explains "unknown version"
only when it occurs.
