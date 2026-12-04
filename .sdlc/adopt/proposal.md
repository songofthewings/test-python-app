# SDLC adopt: proposal

Nothing was changed. This file, `CLAUDE.slim.md` and the backup `CLAUDE.md.orig` are the only files written.

## CLAUDE.md (8 lines, slim version 8 lines)

| Section | Line | Lines | What to do | Why |
|---|---|---|---|---|

## Agents

| Agent | Lines | Verdict | Advice |
|---|---|---|---|
| project:config-manager | 19 | specialist | A specialist the framework does not replace. Attach it with a trigger on the paths it owns. |
| project:output-text-writer | 16 | specialist | A specialist the framework does not replace. Attach it with a trigger on the paths it owns. |

`project:output-text-writer` embeds: build commands: python3 -m pytest -q. Move these to `.sdlc/config.yaml` or the project docs.

Note: CLAUDE.md is already short (8 lines): little to gain from slimming it.
