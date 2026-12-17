---
status: accepted
date: 2026-12-17
---
# 0018: Do not mask personal data in the proof of concept; warn the user

## Context and problem statement

Customer messages may contain personal data and go to an LLM provider and into the advisor summary.

## Considered options

- Warn in the UI and the README, no masking
- Mask or redact before the LLM call
- Block messages that look like personal data

## Decision outcome

The chat shows "do not enter personal data" and the README states that messages are sent unmasked. The conversation log stores no message text.

## Consequences

Acceptable for fictional data in a demo, not for production. Production needs masking or a data processing agreement, and a legal basis (GDPR), before real customers use it.
