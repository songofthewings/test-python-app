<!-- sdlc:begin (managed by /sdlc:init; edits are overwritten) -->
## SDLC framework
- Config: `.sdlc/config.yaml`. Check it with `/sdlc:doctor`. Machine-specific values go in `.sdlc/config.local.yaml` (git-ignored).
- Flow: `/sdlc:run <ticket|text>`. Each step also runs alone (`/sdlc:review`, `/sdlc:verify`, ...).
- Run folders: `docs/plans/<TICKET>-<slug>/`; state is in `state.json`.
- Commit, push, deploy, PR and ticket creation happen only after the matching gate is approved.
- Test: `python3 -m pytest -q`. Base branch: `main`.
<!-- sdlc:end -->
