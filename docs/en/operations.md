# Operations and recovery

[Home](index.md) · [Español](../es/operations.md)

This page explains the source procedure without commands to modify the server. The [lab](learning.md) reproduces decision rules in memory.

## API deployment

1. Actions runs tests, publishes API and migration images to GHCR, and requests a SHA and run number through restricted SSH.
2. The server serializes, rejects old runs and blocks when recovery is pending. Root controls Compose and secrets.
3. It takes a complete backup and checks the archive before migrations start. A valid archive index does not prove it can be restored.
4. It migrates, starts and checks `/health` and `/api/recipes`. A 404 at `/` alone does not establish an API failure.
5. It records the healthy version. It keeps at most three complete backups under the policy tested in isolation.

If failure occurs before migration, automation attempts to recover the previous container where applicable. If migration started, it leaves a recovery lock: reverting an image does not undo the schema. Deployment remains tied to the SSH connection and Actions timeout; interruption needs inspection.

## Deliberate recovery

Suspending new requests does not cancel a running migration. The administrator checks the version, schema and private logs, preserves the backup, and chooses compatible images and data. A restore is rehearsed first in a separate temporary database. The API and outbox must not connect to it. Remove only the database created by the rehearsal and verify cleanup.

Clear the lock only after understanding application and schema state and repeating checks. Neither MCP nor CI should remove it as a shortcut. Backups on the same disk do not protect against server loss.

## Network and wiki

Before changing firewall or subnet, prepare a timed rollback, keep a session and test a fresh SSH connection. Check UDP and TCP DNS from a client, not only from the server. Review rule order and preserve Docker chains. Do not restore an old backup without comparing later changes.

The wiki publisher validates static content and switches releases atomically. Check authentication, assets and pages in both languages before removing a rollback. A local proxy response does not prove external HTTPS access.

## MCP broker

The example retains app and proxy recovery markers, process locking and audit records with argument hashes. It allows no shell, free-form Compose or DNS writes. Administrators must prepare policy, permissions and root-owned paths before any independent installation. Publication defaults to disabled. The audit file is part of the trusted system; it does not establish resistance against a malicious root administrator.
