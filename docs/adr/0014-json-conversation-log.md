---
status: accepted
date: 2026-12-17
---
# 0014: Store the conversation log in a JSON file

## Context and problem statement

KPIs need a log of conversations, but the demo should not need a database.

## Considered options

- A JSON file written atomically under a lock
- SQLite
- An external analytics store

## Decision outcome

`data/conversations.json`, one entry per thread id, written atomically (temp file and rename) under a process-wide lock. The file is gitignored. The KPI definitions are written in the docstring of `app/metrics.py` and pinned by `tests/test_metrics.py`.

## Consequences

Safe for the threads of one Streamlit process only. Several processes need a real store (BACKLOG BL-07). Conversation text is not stored, only counts, intents and handover reasons.
