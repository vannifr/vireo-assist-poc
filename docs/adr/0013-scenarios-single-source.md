---
status: accepted
date: 2026-12-17
---
# 0013: Keep the demo scenarios in one YAML file

## Context and problem statement

The same scripted conversations were needed in the sidebar buttons, the simulator, the demo script and the tests, and had drifted apart.

## Considered options

- One `scenarios.yaml` read by all four
- A copy per consumer

## Decision outcome

`scenarios.yaml` is the single source, with an `expect` block per scenario that `tests/test_scenarios.py` checks offline. `DEMO_SCRIPT.md` is the narrative around it.

## Consequences

A change to a scenario changes the buttons, the simulator output and the test in one place. The expected results hold for offline mode; with an LLM key the route of a step can differ and the demo script says so.
