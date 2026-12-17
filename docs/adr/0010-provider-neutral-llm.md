---
status: accepted
date: 2026-12-17
---
# 0010: Select the LLM provider from the environment

## Context and problem statement

The demo must work with Claude or GPT, and without any key.

## Considered options

- LangChain chat models chosen from environment variables, offline mode when no key is set
- One provider hard-wired
- A provider abstraction of our own

## Decision outcome

`app/llm.py` returns `ChatAnthropic` when `ANTHROPIC_API_KEY` is set, `ChatOpenAI` when only `OPENAI_API_KEY` is set, and `None` otherwise; `None` selects offline mode. Both clients get the same timeout, retry and token limits. The Anthropic call sets no temperature because the default model rejects non-default sampling values (found in review as F-001).

## Consequences

The graph depends on the LangChain chat-model interface and structured output only. Switching providers needs no code change, but behaviour differs per model; rehearse with the key you will demo with (see the rehearsal how-to).
