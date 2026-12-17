# Security policy

This repository is a proof of concept for demonstration. It is not hardened for production use and is not
deployed anywhere.

## Reporting a vulnerability

Please report privately through GitHub: **Security tab, "Report a vulnerability"** (private vulnerability
reporting). Do not open a public issue. Expect an acknowledgement, not an SLA: this is a demo project.

## What is in scope

- Leaking of secrets or API keys through the code, logs or UI.
- Prompt-injection paths that make the assistant reveal its instructions or follow instructions from customer
  messages or help-centre passages (see `tests/test_llm.py` for the cases covered).
- Vulnerable pinned dependencies (CI runs `pip-audit` weekly).

## Known limits (by design, documented in the README)

- Customer messages go unmasked to the configured LLM provider and into the handover summary; do not enter
  personal data.
- The conversation log is a local JSON file, safe for one Streamlit process only.
- Offline prompt-injection detection is a keyword list.

## Secrets

Keys belong in a local `.env` file, which is gitignored. Never commit one. If you did, revoke the key first,
then clean the history.
