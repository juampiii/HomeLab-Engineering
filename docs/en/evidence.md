# Evidence and limits

[Home](index.md) · [Español](../es/evidence.md)

Cutoff date: **2026-11-27**. Curated summary of source operational notes and tests. This is not an independent audit or a new live inventory. Raw logs and server identifiers are not published.

| Date | Documented result | Scope and limit |
| --- | --- | --- |
| 2026-10-11 | Security configuration, firewall and initial services checked. | Repeated application, virtual-network denials and LAN access; full reboot pending. |
| 2026-11-02 | Recovery after network move: fresh SSH, UDP/TCP DNS, DNS blocking and HTTP from the PC. | A rule appended after a drop failed; chain rebuild checked twice without duplicates. Does not prove mobile access. |
| 2026-11-21 | Wiki: authenticated responses and rejection without credentials from LAN. | VPN listener responded from the server; PC timed out. LAN HTTP does not encrypt credentials. |
| 2026-11-22 | First HappyMeal Actions deployment documented, run 7. | Recorded in the deployment guide; not repeated to create this portfolio. |
| 2026-11-23 | Restore into a separate database reported and documented. | Does not establish full recovery after server loss or an incompatible migration. |
| 2026-11-23 | Maximum retention of three backups tested with isolated scripts. | The reviewed real listing contained one backup. Do not claim three real backups. |
| 2026-11-27 | 15 MCP tests with simulated Docker/Caddy on Debian. | Check logic and protocol; not real new app deployment or public HTTPS. |
| 2026-11-27 | MCP installation: real broker/sudo/stdio for two identities. | Initial results reported by the owner; accounts, permissions and API LAN health checked afterwards. |
| 2026-11-27 | Both SSH identities, MCP negotiation, ten tools, queries and denials over LAN. Codex CLI client tested. | Encrypted private keys remain on the PC. Claude Code was unavailable: client not tested. There were no MCP-managed apps. |
| 2026-11-27 | Operational wiki published after building and checking links. | Published over LAN; external SSH from the PC timed out. |

## Checks for this edition

See [validation](validation.md) for commands, results and scope of the public snapshot checks. Adapted tests do not automatically inherit the source system's installation status. The included CI runs the same checks on a Linux runner when published; a workflow file does not prove it has passed on GitHub.

## Open work

Claude Code client; current external access; new MCP deployment and recovery with real containers; public DNS/TLS/proxy; full reboot; off-host backups and full system recovery. No availability, coverage or performance metrics are published because they were not measured.
