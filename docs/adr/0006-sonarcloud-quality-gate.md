---
status: superseded by ADR-0007
date: 2026-12-17
---
# 0006: Use SonarCloud for the quality gate next to Ruff

## Context and problem statement

The repository standard asks for a Sonar quality-gate step in every repository with code.

## Considered options

SonarCloud (hosted, free for public repositories); self-hosted SonarQube; no Sonar.

## Decision outcome

SonarCloud, token-gated: the step runs when `SONAR_TOKEN` is set and is skipped otherwise (forks, new clones).

## Consequences

Ruff stays the linter; Sonar judges maintainability, security hotspots and coverage on new code. Needs a SonarCloud project and the `SONAR_TOKEN` secret (BACKLOG BL-10).
