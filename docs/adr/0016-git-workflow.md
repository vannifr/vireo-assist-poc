---
status: accepted
date: 2026-12-17
---
# 0016: Use trunk-based development with Conventional Commits and SemVer tags

## Context and problem statement

A small repository with CI on every push does not need long-lived branches or review queues.

## Considered options

- Trunk-based on `main`, Conventional Commits, SemVer tags, CI as the gate
- Gitflow with long-lived branches
- Pull requests for every change

## Decision outcome

Changes reach `main` in small commits, one per work package, with Conventional Commit messages (`feat`, `fix`, `docs`, `test`, `refactor`, `ci`, `chore`). Releases are SemVer tags `vX.Y.Z`. A change counts as done when CI is green on the pushed commit. Pull requests from contributors run the same CI.

## Consequences

History reads as a changelog and a changelog can be generated from it once tags exist. There is no required review for the owner's own commits; contributors' pull requests are reviewed.
