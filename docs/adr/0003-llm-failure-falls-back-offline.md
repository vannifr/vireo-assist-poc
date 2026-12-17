---
status: accepted
date: 2026-12-17
---
# 0003: An LLM failure falls back to the offline rules

## Context and problem statement

Provider errors and timeouts must not break a customer turn or a demo.

## Considered options

Fail the turn; retry in the client; fall back to the offline rule.

## Decision outcome

Fall back for that turn, record the cause in `llm_fallback`, and skip further LLM calls in the same turn. Client timeout 8 s, no retries.

## Consequences

A dead network costs one timeout per turn. Fallback answers are English and extractive. Covered by `tests/test_llm.py`.
