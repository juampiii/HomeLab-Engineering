# Public edition validation

[Home](index.md) · [Español](../es/validation.md)

Date: **2026-11-27**. Local checks on this edition using Windows, Python 3.12.14 and Node.js 24.22.3. They do not establish server installation or connectivity.

| Check | Result and scope |
| --- | --- |
| `python -m unittest discover -s labs/bounded-mcp -v` | 15 passing tests. Simulated Docker/Caddy; stdio process with temporary host. |
| `python -m unittest discover -s labs/deployment -v` | 8 passing tests. Ordering, prior backup, synthetic retention, failures and interruption in memory. |
| `python -m unittest discover -s scripts -v` | 4 passing publication detector tests with synthetic fixtures. |
| `python labs/deployment/state_machine.py` | Shows `healthy` and `needs-recovery` with the expected lock. |
| `pnpm install --frozen-lockfile` | Dependencies installed from an independent lockfile using pnpm 11.25.0. |
| `pnpm docs:build` | VitePress 1.6.4 built; dead links fixed before publication. |
| `python scripts/check.py` | Public files, matching language pages, local links and sensitive patterns pass. |
| `python scripts/check.py --history` | Required check of final commits before publication. |

Content is also reviewed against private source identifiers without publishing them. History is new and includes no backups, keys, real inventory or personal assets. Detectors are heuristic; they are not a universal guarantee that no secret exists.

The workflow repeats checks with Python 3.12 and Node.js 22 on Linux. Its remote result is checked after pushing; this table records local executions, not an assumed GitHub run. See [learning](learning.md) to repeat the commands.
