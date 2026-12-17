# Agent rules for this repository

Binding for every agent session in this repository; `CLAUDE.md` only loads this file.
Written by hand: this repository is not generated from a template.

## Profile

<!-- begin profile -->
- kind: code; Python proof of concept with tests, YAML scenarios and Markdown help articles
- layer: product demo (public); not part of any platform layer
- critical paths: `app/graph.py` (routing rules), `app/llm.py` (keys, timeouts), `tests/conftest.py` (no key in tests), `.github/workflows/ci.yml`
- deploy: none; a release is a SemVer tag `vX.Y.Z` on `main`, nothing is hosted
- sensitivity: public; no secrets, no personal data, no real brands or prices; keys live in a gitignored `.env`
- check command: `sh tools/check.sh`
<!-- end profile -->

`kind` is one of `code`, `docs` or `config`. The check command ends with exactly one line, `PASS` or `FAIL <step>`.

## Repository-specific

<!-- begin repository-specific -->
- Tests run offline: never read, print or pass an API key; `tests/conftest.py` removes them from every test.
- A change to a business rule (`CONFIDENCE_THRESHOLD`, `FRUSTRATION_LIMIT`, `SENSITIVE_INTENTS`, routing order in
  `app/graph.py`) needs a test that fails on the old behaviour (`tests/test_rules.py`).
- Demo scenarios live only in `scenarios.yaml`; the UI, the simulator, the demo script and the tests read it.
- Commits: Conventional Commits, one per work package, under the agent's own git identity, no Co-Authored-By trailer.
- Work is done when CI is green on the pushed commit (`gh run list`), not when the local check passes.
- Decisions go in `docs/adr/` (MADR) and in its register; open work goes in `BACKLOG.md`.
<!-- end repository-specific -->
