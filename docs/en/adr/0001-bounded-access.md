# ADR 0001: bounded MCP operations over SSH

[Home](../index.md) · [Español](../../es/adr/0001-bounded-access.md)

- Date: **2026-11-27**.
- Status: reconstructed public summary of the source decision; installed and LAN queries checked, app deployment and proxy pending.
- Evidence: source MCP ADR and test notes, summarized in [evidence](../evidence.md).

## Context

Local Codex and Claude clients need to query the server and operate apps with limited permissions. The existing API already has an Actions deployment channel which must not be bypassed.

## Options considered in the source

1. MCP stdio over existing SSH or a Streamable HTTP MCP endpoint with its own authentication.
2. Generic shell/Docker socket access or a broker with bounded operations.
3. Public ports per app or shared HTTPS through a proxy.

## Decision and reasons

Use stdio over SSH, a separate identity per agent and a forced command. A root broker checks tools, names, digest-pinned images and scopes. Fixed app templates and proxy routes only for approved names; publication disabled until administrator setup. This avoids adding a public MCP endpoint with a new authentication boundary.

The API keeps Actions as its only deployment channel; MCP checks health without migrations or lock removal. DNS, router and TLS require separate administrator work.

## Consequences

The root broker must be reviewed and protected. Clients without local SSH are not covered. The current template does not support arbitrary persistence or migrations. Image rollback does not restore data. A local proxy reload does not establish external HTTPS access. The public edition keeps simulated tests and is not a new installation.
