# Architecture and boundaries

[Home](index.md) · [Español](../es/architecture.md)

## Source system

Debian 13 runs Docker Compose and systemd units. Pi-hole provides DNS; a custom firewall preserves Docker rules and controls host input and traffic to containers. Tailscale provides a private network; firewall permissions still apply. The VitePress wiki has authentication and a restricted static publisher.

| Boundary | Permission and responsibility |
| --- | --- |
| Administrator | Prepares root-owned policy, accounts, firewall, DNS and recovery. |
| Actions → restricted SSH | Requests a commit and run number; gets no shell or generic Docker access. |
| Deployment broker → API/PostgreSQL | Serializes, backs up before migration, checks health and blocks after failures requiring review. |
| Agent → MCP through stdio over SSH | Separate identity, allowed tool set and app prefix. |
| MCP broker → Docker/proxy | Fixed template, approved digest-pinned images and approved hostnames. The root broker is part of the trust boundary. |
| Publisher → wiki | Validates a static archive and switches releases; does not grant service administration. |

Docker group membership gives broad host privileges. Restricted identities do not need it. Secrets stay in administrator-controlled configuration outside MCP arguments and this repository.

## Relevant evolution

- **2026-10-11:** security updates, firewall, Pi-hole, VPN and wiki were documented. Docker and Tailscale packages need separate maintenance.
- **2026-10-14:** a personal escape room was added with temporary external access. The game and its data are excluded from this edition.
- **2026-11-02:** a network move left old addresses in services and rules. Adding a new subnet after a drop rule did not repair DNS: the affected chain had to be rebuilt and LAN checks repeated.
- **2026-11-21:** the wiki gained a separate authenticated LAN listener. The owner confirmed that Glossary had been removed.
- **2026-11-22/23:** the first HappyMeal Actions deployment and a temporary-database restore were documented. The API uses a port previously assigned to the game; old diagrams are not a current inventory.
- **2026-11-27:** MCP installed and LAN queries checked; new apps and web publication still unverified.

## Public labs

`labs/bounded-mcp/` preserves the permission checks and broker logic, adapted to neutral names and paths. `ghcr.io/example/`, `demo.example.org` and repeated digests are fixtures; they do not identify downloadable images. The fixed example API endpoint uses loopback `18080`; it does not describe the real port.

`labs/deployment/` is a new in-memory model of deployment rules. It runs no migrations, backups, SSH or Docker. It supports reasoning about failure, not installation of the original automation.

This edition provides no live inventory or Internet access map. [Evidence and limits](evidence.md).
