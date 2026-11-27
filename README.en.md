# HomeLab Engineering

**From a home server to repeatable operations: Linux, containers, deployment and recovery.**

[Español](README.md) · [Architecture](docs/en/architecture.md) · [Evidence and limits](docs/en/evidence.md) · [Hands-on learning](docs/en/learning.md)

This portfolio is a public edition of work carried out on a Debian 13 homelab. It combines Docker Compose, Pi-hole, a firewall, Tailscale, a bilingual wiki, and API deployment through GitHub Actions and GHCR. An MCP broker limits what each agent can do through separate SSH identities.

The practical problem is to maintain useful services while keeping server access, protecting data, and distinguishing a healthy deployment from tested recovery. Decisions are explained alongside their limits and checks.

## Five-minute review

| Question | Where to look |
| --- | --- |
| How are administration, deployment and agents separated? | [Architecture and boundaries](docs/en/architecture.md) |
| What code can I inspect and run? | [MCP broker](labs/bounded-mcp/server.py), [15 source tests](labs/bounded-mcp/test_server.py), [deployment model](labs/deployment/state_machine.py) |
| What was actually checked? | [Evidence record](docs/en/evidence.md) |
| Why restricted SSH instead of a generic shell? | [ADR 0001](docs/en/adr/0001-bounded-access.md) |
| How is a migration failure recovered? | [Operations](docs/en/operations.md) and [exercise](docs/en/learning.md) |
| Who did the work and how was AI used? | [Provenance and authorship](docs/en/provenance.md) |

```mermaid
flowchart LR
  Admin[Administrator] --> SSH[Administration SSH]
  Clients[Approved devices] --> Private[LAN / Tailscale + firewall]
  Private --> DNS[Pi-hole]
  Private --> Wiki[Authenticated wiki]
  Actions[Actions: tests + GHCR] --> Deploy[Deployment SSH identity]
  Deploy --> Gate[Backup → migration → health]
  Gate --> API[API + PostgreSQL]
  Agents[Local agents] --> Restricted[Forced SSH per identity]
  Restricted --> Broker[MCP broker: policy + audit]
  Broker --> Apps[Bounded stacks]
  Broker -. query .-> API
```

The diagram shows responsibilities, not real addresses or evidence of external connectivity. MCP web publication through the proxy still needs validation.

## Run without a server or credentials

Requires Python 3.12 or later. From the repository root:

```sh
python scripts/check.py
python -m unittest discover -s scripts -v
python -m unittest discover -s labs/bounded-mcp -v
python -m unittest discover -s labs/deployment -v
python labs/deployment/state_machine.py
```

MCP tests simulate Docker and Caddy; the process test uses a temporary host. The deployment model only changes in-memory state. These commands do not contact the homelab, install services or require sudo. Do not run `labs/bounded-mcp/server.py` directly as root: it retains example Linux installation paths and privileged operations.

Build the documentation with Node.js 22 or 24 and pnpm 11.25.0:

```sh
npm install --global pnpm@11.25.0
pnpm install --frozen-lockfile
pnpm docs:build
```

## What it demonstrates and what remains open

- Code derived from a real implementation: input checks, identity isolation, digest-pinned images, audit and recovery locks.
- An operational practice: separate local tests, LAN checks, reported results and unverified external access.
- Documentation explaining incidents and alternatives in Spanish and English.
- Real open work: current external access, the Claude Code client, new MCP app deployment, the public proxy and full recovery after server loss.

This repository has independent history and neutral examples. It contains no operational inventory, credentials, application data, server installers or personal game content. The labs are learning material, not a ready-to-install server distribution. [MIT license](LICENSE).
