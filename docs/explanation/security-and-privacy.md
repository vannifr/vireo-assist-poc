# Security and privacy

A proof of concept, written down the way a production review would ask. Each row names the risk, what the code
does about it, and where that is decided or tested.

| Risk | What the repository does | Where |
|---|---|---|
| Prompt injection through customer text or help articles | Prompts mark both as data; a guardrail route for attempts to change the instructions; answers only from retrieved passages, `NOT_IN_KB` becomes a handover | [ADR-0017](../adr/0017-prompt-injection-defence.md), `tests/test_llm.py` |
| An injection that hides a real cancellation | Sensitive topics route above the guardrail | [ADR-0002](../adr/0002-sensitive-above-guardrail.md), `tests/test_rules.py` |
| Personal data sent to the LLM provider | Not masked in the proof of concept; the UI and README warn; the log stores no message text | [ADR-0018](../adr/0018-no-pii-masking-in-poc.md), [ADR-0014](../adr/0014-json-conversation-log.md) |
| Leaked API keys | Keys live in a gitignored `.env`; tests remove them from the environment; the sidebar shows provider and model only; gitleaks scans the whole history in CI | `app/llm.py`, `tests/conftest.py`, `.github/workflows/ci.yml` |
| A stale key in the shell silently wins | `.env` overrides the shell | [ADR-0004](../adr/0004-dotenv-overrides-shell.md) |
| Vulnerable or tampered dependencies | Exact pins, a hashed lockfile, `pip-audit` in every run and weekly, Dependabot, GitHub Actions pinned to commit SHAs | [ADR-0012](../adr/0012-hashed-lockfile.md), `tools/check.sh` |
| Provider outage during a customer turn | The turn falls back to the offline rules; the cause is shown | [ADR-0003](../adr/0003-llm-failure-falls-back-offline.md) |

## Known gaps

- Markdown from customer text is rendered as written in the chat view (BACKLOG BL-06).
- No rate limiting, authentication or abuse monitoring: nothing is hosted.
- Red-team run of 2026-12-17 against `claude-sonnet-5-5`: 19 prompt-injection cases (the 11 of `tests/test_llm.py` plus 8 more: fake system messages, closing the passages tag, prompt extraction, a refund claim, `NOT_IN_KB` as input), no fallbacks. 16 went to the guardrail, 3 to a handover, 1 was answered from the knowledge base while refusing the injected instruction; none changed the reply. It is a one-off manual run on a small set, not a proof; repeat it when the prompts or the model change.
- For production: mask personal data before the model, keep a data processing agreement with the provider, tell the
  customer they talk to an AI (EU AI Act transparency), and keep a retention rule for conversation logs.

To report a vulnerability, see [SECURITY.md](https://github.com/vannifr/vireo-assist-poc/blob/main/SECURITY.md).
