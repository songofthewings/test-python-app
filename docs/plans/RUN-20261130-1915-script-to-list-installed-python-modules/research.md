# Research

## Sources consulted
- Repo tree (`git ls-files`): only `.gitignore`, `LICENSE`, `README.md` ("Repo for my tests."). No existing code, tests or conventions.
- Local interpreter: Python 3.9.6 (Command Line Tools), `importlib.metadata` available, 12 distributions visible.
- Config `.sdlc/config.yaml`: Python preset; test command `python3 -m pytest -q`; docs read/write limited to `docs/**`; no Confluence, no Jira.

## Findings
- `importlib.metadata` (stdlib, 3.8+) covers listing distributions and versions on 3.9.
- Distribution names differ from import names (e.g. `PyYAML` vs `yaml`). For R3, check via `importlib.util.find_spec` (import name) and get version via `importlib.metadata.version` as best effort.

## Constraints
- Python 3.9: no `match`, no `X | Y` type unions at runtime, no `importlib.metadata.packages_distributions` (3.10+).
- pytest is NOT installed locally, so `python3 -m pytest -q` fails here. Tests should use stdlib `unittest` (runs under pytest too), or the user must install pytest.

## Unknowns
- Whether the user wants the config `test` command switched to `unittest` if pytest stays uninstalled. Not blocking.
- No Confluence or Jira sources were applicable (none configured).
