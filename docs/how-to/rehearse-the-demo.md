# How to rehearse the demo

The scripted results of [DEMO_SCRIPT.md](https://github.com/vannifr/vireo-assist-poc/blob/main/DEMO_SCRIPT.md) are tested offline. With an LLM key the model
classifies, so rehearse the mode you will present in. Click through steps 1 to 8 and read "Under the hood" each time.

## 1. With your key

Put the key in `.env` ([how](run-with-an-llm-key.md)) and start the app. The sidebar shows the model. A step takes a
few seconds. Expect the same routes as the script; a different route in step 3 or 6 (the sensitive ones) is the thing to look for.

## 2. With the network down

Simulate it with a provider address that refuses connections:

```bash
ANTHROPIC_BASE_URL=http://127.0.0.1:9 streamlit run streamlit_app.py
```

Every step should still finish in about a second, route as scripted, and show the warning
"LLM call failed ...; this turn used the offline rules" in the panel.

## 3. Fully offline

Remove the keys from `.env` and from your shell (`.env` wins over the shell, see
[ADR-0004](../adr/0004-dotenv-overrides-shell.md)). The sidebar shows "Offline demo mode (no API key)".

## Before you present

- Press "Reset log" in the KPI tab, or delete `data/conversations.json`, so the KPIs show only your demo.
- Press "Run sample conversations" once so the KPI tab is filled.
