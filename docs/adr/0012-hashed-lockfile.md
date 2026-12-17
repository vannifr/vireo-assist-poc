---
status: accepted
date: 2026-12-17
---
# 0012: Pin direct dependencies and lock all of them with hashes

## Context and problem statement

Installs must be reproducible and tamper-evident, and supply-chain checks need the full dependency set.

## Considered options

- `requirements.txt` with exact pins plus a lockfile generated with `uv pip compile --generate-hashes`
- Unpinned ranges
- Poetry or a `uv` project with `pyproject.toml`

## Decision outcome

`requirements.txt` and `requirements-dev.txt` hold the direct dependencies with exact versions; `requirements.lock` is generated from them with `uv pip compile --generate-hashes` and installed with `pip install --require-hashes`. The lock is generated, never edited by hand.

## Consequences

A version bump is a regeneration of the lock. The lock is resolved for Python 3.14 on Linux; another platform needs its own run. Dependabot proposes updates weekly.
