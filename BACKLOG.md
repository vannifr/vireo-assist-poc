# Backlog

Open work, one line per item, each with an id. Source of the items: `docs/review/REVIEW_REPORT.yaml`
(review of 2026-12-17), plus the findings made while publishing the repository.

## Now

## Next

- [BL-01] Switch `with_structured_output` to `method="json_schema"` and verify with one real call (review F-002); the current default logs a langchain-anthropic warning.
- [BL-02] Calibrate `CONFIDENCE_THRESHOLD` against `tests/retrieval_eval.yaml`: 3 of 6 near-topic out-of-scope questions are still answered offline (CR-015).
- [BL-03] Red-team run of the prompt-injection cases against a real model (CR-011).

## Blocked

- [BL-04] `.env.example` is not in the repository: the file on the owner's machine was never read by the agent. Owner confirms it holds placeholders only, or approves a replacement. {owner}

## Planned

- [BL-05] Generate the Flow tab and the README diagram from the graph instead of a hand-drawn copy (CR-008).
- [BL-06] Escape or sanitise markdown rendered from customer text in the chat UI (CR-023).
- [BL-07] Replace `MemorySaver` and the JSON log with a persistent store when more than one process is needed (CR-032, CR-019).

## Later

- [BL-08] Embeddings and a vector store instead of TF-IDF; French and Dutch retrieval without the LLM.
- [BL-09] Authenticated actions (outage check at an address, invoice lookup, booking a technician).

## Blocked (owner)

- [BL-10] GitHub Actions only: create the SonarCloud project (organisation `vannifr`, key `vannifr_vireo-assist-poc`, matching `sonar-project.properties`) and add the repository secret `SONAR_TOKEN`; until then that Sonar step is skipped. The local Woodpecker pipeline already runs Sonar against the local SonarQube. {owner; ADR-0006}
