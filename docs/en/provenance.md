# Provenance and authorship

[Home](index.md) · [Español](../es/provenance.md)

This edition was prepared on **2026-11-27** from the owner's source projects: bilingual wiki, operational notes, MCP broker and deployment guide. It does not require public access to those repositories. History starts here; it does not reconstruct commit dates or claim unsupported manual work.

## Owner and agent roles

The owner defines goals, uses and administers the homelab, and carries out interactive steps such as accounts, authorization and router configuration. AI agents contributed implementation, scripts, tests, diagnosis and documentation. Codex also helped prepare this public edition. Results reported by the owner are identified as such; they are not presented as independent agent checks.

There is no claim that the owner manually wrote every line. Reviewable value lies in the system built, its constraints, the quality of checks, and the ability to explain decisions and limits. The learning guide supports reproducing the reasoning without server access.

## Extracted and new material

| Material | Treatment |
| --- | --- |
| MCP broker and tests | Derived from source code: same core validation and recovery, with neutral service names, paths, repositories and API endpoint. Includes 14 broker tests and one process test. |
| Deployment model | New learning code inspired by HappyMeal automation rules. It is not the production script and does not guarantee full equivalence. |
| Architecture, operations and evidence | New text based on dated notes; no identifiable inventory or raw evidence. |
| ADR 0001 | Reconstructed summary of a decision documented on 2026-11-27; does not invent historical alternatives. |
| ADR 0002 | Decision for this public edition: new history and curated content. |

No game artwork, fonts or data were copied. VitePress and Vue are obtained from the npm registry through pnpm; their licenses remain in dependencies distributed by their authors. Included project code is published under MIT; see the `LICENSE` file at the repository root.

Paths `/etc/homelab-mcp`, `/var/lib/homelab-mcp` and `/opt/homelab` are example conventions, not instructions for the original server. The `ghcr.io/example/` prefix and `example.org` domains are test fixtures.
