"""Picks the chat model from environment variables.

ANTHROPIC_API_KEY (from .env, which overrides the shell) -> Claude, OPENAI_API_KEY -> GPT; Anthropic wins when both are set. With neither
set, returns None and the graph runs in offline demo mode (rule-based classification, extractive
answers), so the flow can still be shown without a key or network.

Client limits are set here for both providers. A failed or timed-out call makes the graph fall
back to the offline rule for that turn (app/graph.py), so one turn waits at most
LLM_TIMEOUT_S * (LLM_MAX_RETRIES + 1) seconds for the provider.
"""
from __future__ import annotations

import os

from dotenv import load_dotenv

load_dotenv(override=True)  # the project's .env wins over a stale key already exported in the shell

LLM_TIMEOUT_S = 8.0    # per request; keeps a demo turn under 10 s when the network is down
LLM_MAX_RETRIES = 0    # no client retries: the graph's offline fallback is the retry
LLM_MAX_TOKENS = 600   # answers are 2 to 4 sentences, summaries 4 lines


def get_llm():
    if os.getenv("ANTHROPIC_API_KEY"):
        from langchain_anthropic import ChatAnthropic

        # No temperature: claude-sonnet-5-5 rejects non-default sampling values, and langchain-anthropic
        # then raises ValueError on every call before any request is sent.
        return ChatAnthropic(model=os.getenv("ANTHROPIC_MODEL", "claude-sonnet-5-5"),
                             max_tokens=LLM_MAX_TOKENS, timeout=LLM_TIMEOUT_S, max_retries=LLM_MAX_RETRIES)
    if os.getenv("OPENAI_API_KEY"):
        from langchain_openai import ChatOpenAI

        return ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"), temperature=0,
                          max_tokens=LLM_MAX_TOKENS, timeout=LLM_TIMEOUT_S, max_retries=LLM_MAX_RETRIES)
    return None


def describe(llm) -> str:
    """Provider class and model name for the sidebar; never includes the key."""
    if llm is None:
        return "Offline demo mode (no API key)"
    name = getattr(llm, "model", None) or getattr(llm, "model_name", "")
    return f"LLM: {type(llm).__name__} · {name}"
