---
status: accepted
date: 2026-12-17
---
# 0007: Run a local Woodpecker pipeline with a local SonarQube next to GitHub Actions

## Context and problem statement

GitHub Actions is the public CI, but the owner also runs a Woodpecker server and a SonarQube Community Build
locally, and wants the same checks there, with the quality gate on the local server and without a SonarCloud account.

## Considered options

One pipeline definition per CI system with the steps in `tools/check.sh`; a single generated definition; GitHub Actions only.

## Decision outcome

`.woodpecker.yml` next to `.github/workflows/ci.yml`. Both call `sh tools/check.sh`, so lint, tests, coverage gate and
audit have one source. Only the wiring differs: the secret scan and the Sonar step exist in both files. The project key
comes from the CI (repository name locally, the SonarCloud key on GitHub); shared Sonar settings live in
`sonar-project.properties`.

## Consequences

Two pipeline files to keep in step; a change to the steps in `tools/check.sh` applies to both. The Woodpecker secrets
`sonar_host_url` and `sonar_token` reach only the Sonar step, on `main`.
