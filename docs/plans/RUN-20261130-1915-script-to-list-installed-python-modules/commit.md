# Commit plan

Branch: feat/RUN-20261130-1915-script-to-list-installed-python-modules (base: main)

## Commit 1 (setup, the files you named explicitly)
- `.sdlc/config.yaml` - framework config
- `.sdlc/templates/{commit,pr,review,ticket}.md` - templates
- `CLAUDE.md` - managed SDLC block
Optional extras, only if you confirm: `.gitignore` (adds `.sdlc/config.local.yaml`), `docs/.gitkeep`, `docs/plans/.gitkeep`, `docs/decisions/.gitkeep`.
Message: see `commit-message-setup.txt`

## Commit 2 (the feature)
- `check_modules.py` - the script
- `tests/test_check_modules.py` - unit tests
Message: see `commit-message.txt`

Left out: run folder docs (plans/RUN-.../), unless you ask for them.
