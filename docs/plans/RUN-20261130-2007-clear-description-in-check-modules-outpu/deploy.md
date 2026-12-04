# Deploy decision

- Provider: github-actions, workflow build-and-deploy.yml
- Environments: dev (default), qa
- Command: gh workflow run build-and-deploy.yml --ref feat/RUN-20261130-1915-script-to-list-installed-python-modules -f environment=dev
- Branch: feat/RUN-20261130-1915-script-to-list-installed-python-modules
- Commit to deploy: c182b49480238ef6357e1ed7ab44b25c9570efba (local commit; the branch must be pushed first)
- Auto-test jobs: pattern ^test, watch timeout 30 min

## Result (dev)

Run: https://github.com/songofthewings/test-python-app/actions/runs/46508954425 — conclusion: success (commit c182b49)

| Job | Result |
|---|---|
| build | success |

Auto-test jobs: test-smoke — success. No failing jobs.
