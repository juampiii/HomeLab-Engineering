# ADR 0002: independent portfolio with reusable examples

[Home](../index.md) · [Español](../../es/adr/0002-public-edition.md)

- Date: **2026-11-27**.
- Status: accepted for this edition.

## Context

The owner needs to show the work in interviews and use it for learning. Operational sources contain inventory, personal data and historical notes requiring interpretation.

## Options considered

1. Copy the repository and replace identifiers: retains too much operational context and risks publishing history or unnecessary data.
2. Create a curated edition with new history, useful code and isolated exercises: requires preserving the connection to evidence, but reduces public data and improves readability.

## Decision and reasons

Choose the second option. Preserve the original, create an independent repository and publish only reviewed documentation, adapted broker, tests and a learning model for deployment. Review files and commits; a `.gitignore` does not prove the absence of secrets. Keep equivalent Spanish and English pages and identify AI assistance.

## Consequences

This is neither a public inventory nor an installable server copy. Public tests must run again. Future updates require checking sources and recording their limits; new history does not establish the original chronology. The operational documentation and server are not deployed as part of this portfolio.
