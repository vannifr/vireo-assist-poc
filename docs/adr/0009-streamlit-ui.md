---
status: accepted
date: 2026-12-17
---
# 0009: Use Streamlit for the user interface

## Context and problem statement

The demo needs a chat view, a panel that shows the bot's decisions, a KPI view and a flow view, built and changed quickly.

## Considered options

- Streamlit
- Gradio or Chainlit
- A FastAPI backend with a JavaScript front end

## Decision outcome

Streamlit: one Python file, no front-end build, and Streamlit's `AppTest` lets the test suite click through the app without a browser (`tests/test_app_smoke.py`).

## Consequences

Streamlit reruns the script on every interaction and holds session state per browser tab, so it is a demo surface and not a production chat widget. A production deployment would put the same `Assistant` behind an API.
