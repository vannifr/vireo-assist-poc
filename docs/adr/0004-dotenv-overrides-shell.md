---
status: accepted
date: 2026-12-17
---
# 0004: .env overrides variables exported in the shell

## Context and problem statement

A stale `ANTHROPIC_API_KEY` in the shell silently beat the key in `.env` and made every call fail with 401.

## Considered options

Keep `load_dotenv()` defaults (shell wins); `load_dotenv(override=True)` (project file wins).

## Decision outcome

`override=True`: the project's `.env` is the single place to look.

## Consequences

A key exported in the shell no longer takes effect while a `.env` defines one. Tests remove keys per test, so isolation is unchanged.
