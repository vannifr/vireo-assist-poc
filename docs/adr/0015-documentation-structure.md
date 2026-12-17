---
status: accepted
date: 2026-12-17
---
# 0015: Structure the documentation with Diataxis and keep decisions as MADR

## Context and problem statement

Readers come with different needs: learning, doing, looking up, understanding. Decisions must stay findable.

## Considered options

- Diataxis quadrants under `docs/` and MADR records under `docs/adr/` with a register
- One long README
- A wiki

## Decision outcome

Documentation lives in the repository, one document per Diataxis quadrant (`docs/tutorials`, `how-to`, `reference`, `explanation`). Each decision is a MADR record with a status and a date, listed in `docs/adr/README.md`. Facts are stated once and linked, not copied: routing order stays in `app/graph.py`, KPI definitions in `app/metrics.py`.

## Consequences

A reader may need two clicks to find a fact. In exchange the documents do not drift from the code.
