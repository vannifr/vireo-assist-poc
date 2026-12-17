---
status: accepted
date: 2026-12-17
---
# 0017: Defend against prompt injection in layers

## Context and problem statement

Customer messages and help-centre passages reach the model and must never act as instructions.

## Considered options

- Layered defence: instruction/data separation in prompts, an off-topic and injection guardrail, grounded answers with a `NOT_IN_KB` sentinel, and tests
- A single input filter
- Trust the model

## Decision outcome

Prompts mark customer messages and passages as data (`<passages>` tags, explicit rules). The classifier routes attempts to change the instructions to the guardrail. The answer model may only use the passages and must reply `NOT_IN_KB` otherwise, which becomes a handover and is never shown to the customer. Offline, injection detection is a keyword list and answers are verbatim passages. Eleven injection cases are tested with a stub model (`tests/test_llm.py`).

## Consequences

The layers lower the risk, they do not remove it: a one-off red-team run against a real model on 2026-12-17 found no successful injection in 19 cases (see Security and privacy); it must be repeated when prompts or model change. Sensitive topics route above the guardrail (ADR-0002) so an injection never blocks a real cancellation.
