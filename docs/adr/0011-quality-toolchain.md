---
status: accepted
date: 2026-12-17
---
# 0011: Use standard tools for tests, lint, audit and secret scanning

## Context and problem statement

The repository should show a professional quality bar without custom tooling.

## Considered options

- pytest with coverage, Ruff, pip-audit, gitleaks, Sonar, run through one thin check command
- Several custom scripts
- No automated checks

## Decision outcome

Established tools only: pytest and pytest-cov (offline tests, coverage gate), Ruff (lint), pip-audit (dependency audit), gitleaks (secret scan over history) and Sonar (quality gate, see ADR-0006 and ADR-0007). `tools/check.sh` only calls them in order and ends in `PASS` or `FAIL <step>`; GitHub Actions and Woodpecker both run it.

## Consequences

The only own code is a 20-line check wrapper. Ruff runs a selected rule set (`E9,F,B,UP,SIM`) and not the full style set, to keep the signal high on a small code base.
