# Backlog

Open work, one line per item, each with an id. Source of the items: `docs/review/REVIEW_REPORT.yaml`
(review of 2026-12-17), plus the findings made while publishing the repository.

## Now

## Next

- [BL-02] Do not tune `CONFIDENCE_THRESHOLD` on the 24-query set alone: in-scope top scores run from 0.16 to 0.48 and out-of-scope from 0.00 to 0.18, so a threshold of about 0.155 would separate them with a margin of 0.007 (overfit). Grow the labelled set (more than 100 queries) first, then recalibrate (CR-015).

## Blocked

- [BL-10] Branch protection on `main` (required checks `check`, `secrets`, `docs`, `container`; no force push): GitHub refuses it for a private repository on the free plan; apply it right after the repository is made public (settings drafted in the 2026-12-17 session: `gh api -X PUT repos/vannifr/vireo-assist-poc/branches/main/protection`).
- [BL-11] Publish the documentation site on GitHub Pages: needs a public repository.
- [BL-12] Dependabot proposes `python:3.15-slim` for the image; the lockfile is resolved for Python 3.14, so close that pull request or regenerate the lock for 3.15 first.


## Planned

- [BL-06] Escape or sanitise markdown rendered from customer text in the chat UI (CR-023).
- [BL-07] Replace `MemorySaver` and the JSON log with a persistent store when more than one process is needed (CR-032, CR-019).

## Later

- [BL-08] Embeddings and a vector store instead of TF-IDF; French and Dutch retrieval without the LLM.
- [BL-09] Authenticated actions (outage check at an address, invoice lookup, booking a technician).

## Blocked (owner)
