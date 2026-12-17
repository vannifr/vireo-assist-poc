---
status: accepted
date: 2026-12-17
---
# 0008: Use LangGraph for the conversation flow

## Context and problem statement

The bot is a set of decisions (classify, retrieve, answer, hand over) with explicit routing and per-conversation memory. The routing must be readable by non-developers and testable node by node.

## Considered options

- LangGraph (state machine with nodes, conditional edges and a checkpointer)
- A plain Python state machine
- A LangChain agent executor that lets the model choose its next step
- A dialogue framework such as Rasa

## Decision outcome

LangGraph. Every decision is a node and every route an edge, so the flow can be drawn (`Assistant.mermaid()`), the routing order is written down in one docstring, and the per-thread state comes from the built-in checkpointer.

## Consequences

The framework is a heavy dependency for six nodes. A model-driven agent loop was rejected on purpose: handover rules must be deterministic and testable (`tests/test_rules.py`). The in-memory checkpointer loses state on restart (BACKLOG BL-07).
