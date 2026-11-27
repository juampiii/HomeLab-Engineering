# Hands-on learning

[Home](index.md) · [Español](../es/learning.md)

Run these commands from the repository root with Python 3.12+. They require no Docker, server access or credentials. Tests use temporary state or memory; the PC's Linux configuration is not changed.

## 1. Understand the permission boundary

```sh
python -m unittest discover -s labs/bounded-mcp -v
```

Read `test_permissions_and_injection` and `test_create_template_and_identity_isolation`. Identify why app prefixes, image repositories and tool sets are different controls. The example policy allows two identities; digest values are fictional.

Exercise: add a case with a newline in a path or an image without a digest. Expect `Rejected` before Docker is called. Then explain why validating only the JSON Schema advertised to clients is insufficient: the server must also validate arguments.

## 2. Follow an MCP conversation

Read `test_stdio.py` and `probe.py`. The test starts a child process with temporary policy and simulates POSIX identity/locking on Windows. It tests `initialize`, listing and a query without mutations. This substitution exists only in the harness; the server has no switch to bypass identity checks.

Exercise: send `tools/list` before initialization and verify the error; compare a rejected tool with an unknown JSON-RPC method. Do not connect the probe to a real machine for this exercise.

## 3. Think about failure before migration

```sh
python labs/deployment/state_machine.py
python -m unittest discover -s labs/deployment -v
```

Output shows a healthy deployment and another blocked after migration failure. The model calls no external systems. Add a test requesting an older run and another reusing a number with a different SHA: both must fail. Check the existing tests before writing duplicates.

Advanced exercise: design explicit recovery requiring evidence of version, schema and health. Explain which extra check a real `pg_restore` against temporary PostgreSQL would need, and why a readable backup is insufficient. Do not add automatic lock removal.

## 4. Review an operational claim

Choose a row from [evidence](evidence.md). Write three sentences: what is known, how it was checked, and what it still does not establish. For example, a LAN query does not establish access over mobile data.

For an interview: explain the real rule-order failure, the limit of image rollback, and why Actions and MCP remain separate channels. If you did not personally run a check, say so.

## 5. Maintain the publication

```sh
python scripts/check.py
pnpm install --frozen-lockfile
pnpm docs:build
```

The check verifies matching language pages, local links and sensitive patterns in public files. With `--history` it reviews reachable commit blobs and metadata. This is an additional defense with limits: contextual human review is also required. CI does not connect to infrastructure or deploy.
