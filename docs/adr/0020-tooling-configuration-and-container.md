---
status: accepted
date: 2026-12-17
---
# 0020: Keep tool settings in pyproject.toml and offer a container and optional pre-commit hooks

## Context and problem statement

Tool settings were command-line flags in `tools/check.sh`, and running the demo needed Python 3.14.

## Considered options

- `pyproject.toml` for Ruff, pytest and coverage settings; a Dockerfile with compose; pre-commit hooks from the tools' own repositories
- Flags in scripts and Python only
- A devcontainer only

## Decision outcome

`pyproject.toml` holds the settings only (the repository is an application, not a package): the Ruff rule set,
pytest paths and the coverage gate of 90%. `tools/check.sh` calls the tools without flags. The `Dockerfile` installs
from the hashed lockfile, runs as a non-root user and excludes `.env` through `.dockerignore`; `compose.yaml` publishes
the port on loopback only and reads `.env` at run time when it exists. `.pre-commit-config.yaml` runs Ruff, gitleaks and
hygiene hooks locally and is optional: CI remains the gate. GitHub Actions builds the image so a broken Dockerfile fails.

## Consequences

One place to change a rule or the coverage gate. The image is a demo image, not a production one: it has no process
manager, no TLS and in-memory conversation state. A release attaches a CycloneDX SBOM generated from `requirements.txt`
and is not stored in the repository.
