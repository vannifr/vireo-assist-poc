# Testing strategy

## Principles

- **Offline first.** Every test runs without network and without an API key. `tests/conftest.py` removes
  `ANTHROPIC_API_KEY` and `OPENAI_API_KEY` for every test, so a developer's key can never leak into a run or a bill.
- **The LLM is a stub.** `StubLLM` in `tests/conftest.py` stands in for the chat model, so the LLM path (structured
  output, failures, empty replies, content-block lists, the `NOT_IN_KB` sentinel) is tested deterministically.
- **A rule without a failing test is not a rule.** `tests/test_rules.py` has one test per routing rule. Mutating a
  business constant or the routing order must fail at least one test; the review ran 14 such mutations by hand.
- **Retrieval is measured, not assumed.** `tests/retrieval_eval.yaml` is a labelled set of questions; the tests pin
  today's measured behaviour as a ratchet, not as an agreed target (BACKLOG BL-02).
- **The demo is tested.** `tests/test_scenarios.py` plays every scenario of `scenarios.yaml` against its expected
  outcome; `tests/test_app_smoke.py` clicks through the Streamlit app with `AppTest`.

## What runs where

| Layer | Tool | Where |
|---|---|---|
| Unit and flow tests, coverage gate (90% over `app/`, `simulate.py`, `streamlit_app.py`) | pytest, pytest-cov | `tools/check.sh` |
| Lint | Ruff | `tools/check.sh` |
| Dependency audit | pip-audit | `tools/check.sh`, weekly in CI |
| Secret scan | gitleaks | CI job |
| Maintainability, security hotspots, coverage on new code | Sonar quality gate | CI, see [ADR-0006](../adr/0006-sonarcloud-quality-gate.md) and [ADR-0007](../adr/0007-local-woodpecker-and-sonarqube.md) |
| Real model behaviour | manual rehearsal | [Rehearse the demo](../how-to/rehearse-the-demo.md) |

## What is not covered

A real model is never called in CI, so prompt quality and provider behaviour are checked only by hand. An automated
evaluation of answers against a real model is a production step.
