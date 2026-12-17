---
status: accepted
date: 2026-12-17
---
# 0019: Generate the documentation site with MkDocs and mkdocstrings

## Context and problem statement

The documentation is Markdown in `docs/` plus docstrings in `app/`. Readers want one navigable, searchable site, and the
code reference must not be a hand-kept copy of the docstrings.

## Considered options

- MkDocs with the Material theme and mkdocstrings (Python handler)
- Sphinx with MyST
- GitHub rendering of the Markdown only, no generated site

## Decision outcome

MkDocs with Material and mkdocstrings. The navigation is `mkdocs.yml`; `docs/reference/code.md` only names the modules
and mkdocstrings renders their docstrings, so the code reference has one source (the code). `mkdocs build --strict`
runs as the `docs` job in GitHub Actions: a broken link or an unresolvable code reference fails the build. The tools
are pinned in `requirements-docs.txt` and locked with hashes in `requirements-docs.lock`, separate from the application
lock so the runtime and test installs stay small. The built site (`site/`) is gitignored; the `pages` workflow publishes it to GitHub Pages on every change to the docs.

## Consequences

Links from `docs/` to files outside it (README, SECURITY, DEMO_SCRIPT, BACKLOG) are absolute GitHub URLs, because the
site only contains `docs/`. Material for MkDocs reaches end of life on 2027-05-05 (critical fixes only until then); its
maintained successor is Zensical, which reads the same `mkdocs.yml`. Switching is a dependency change, not a rewrite.
The repository is public, so the site is published at https://vannifr.github.io/vireo-assist-poc/.
