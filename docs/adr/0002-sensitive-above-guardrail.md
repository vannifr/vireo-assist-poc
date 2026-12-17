---
status: accepted
date: 2026-12-17
---
# 0002: Sensitive topics route above the guardrail

## Context and problem statement

A message can both mention cancelling and contain an injection or off-topic marker.

## Considered options

Guardrail first (refuse); sensitive first (hand over).

## Decision outcome

Sensitive first: a handover never follows the injected instruction, and a real cancellation is never refused.

## Consequences

The order is written in the docstring of `app/graph.py` and pinned by `tests/test_rules.py`. The owner can reverse it in one place.
