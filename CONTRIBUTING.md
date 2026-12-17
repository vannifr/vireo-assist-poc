# Contributing

This is a demo case: a small, fictional customer-service chatbot built to show how routing, guardrails,
grounded answers and human handover fit together. Issues and pull requests are welcome.

Please follow the [code of conduct](CODE_OF_CONDUCT.md).

## Set up

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
python -m pytest -q
```

The tests run offline and never use an API key: `tests/conftest.py` removes `ANTHROPIC_API_KEY` and
`OPENAI_API_KEY` from the environment for every test. Please keep it that way.

## Before you open a pull request

1. `ruff check .` passes (rules in `pyproject.toml`).
2. `sh tools/check.sh` passes.
3. A change to a business rule (`CONFIDENCE_THRESHOLD`, `FRUSTRATION_LIMIT`, `SENSITIVE_INTENTS`, the routing
   order in `app/graph.py`) comes with a test that fails on the old behaviour. `tests/test_rules.py` has one
   test per rule.
4. Demo scenarios live only in `scenarios.yaml`. Do not copy them into the UI, the simulator or the docs.
5. Keep help articles in `kb/` fictional: no real brands, prices or personal data.

CI runs the same checks plus a dependency audit (`pip-audit`) and a secret scan (`gitleaks`).

## Dependencies

Runtime versions are pinned in `requirements.txt`. Bump them together with a green test run; Dependabot
proposes updates.

## Never commit

API keys, `.env` files, or real customer conversations. The conversation log `data/conversations.json` is
gitignored on purpose.

## Reporting a vulnerability

See [SECURITY.md](SECURITY.md). Do not open a public issue for a security problem.
