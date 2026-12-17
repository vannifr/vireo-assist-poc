# Vireo Customer Assist: GenAI chatbot POC

[![ci](https://github.com/vannifr/vireo-assist-poc/actions/workflows/ci.yml/badge.svg)](https://github.com/vannifr/vireo-assist-poc/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Python 3.14](https://img.shields.io/badge/python-3.14-blue.svg)

**Documentation:** https://vannifr.github.io/vireo-assist-poc/

A small proof of concept of a GenAI customer-service chatbot for a **fictional** telecom operator, Vireo.
It is built with **LangGraph** (the agent/flow framework from the LangChain team) and **Streamlit**.

It shows the four things a chat team cares about:

| Capability | Where to see it |
|---|---|
| **Grounded FAQ answers** from a help-centre knowledge base (RAG); with an LLM key the answer is generated in the customer's language, offline the English passage is shown as is | Chat tab, "Retrieved passages" |
| **Intent routing and guardrails**: intent, sentiment, off-topic refusal and refusal of prompt-injection attempts (LLM label with a key, a keyword list offline) | Chat tab, "Under the hood" |
| **Human handover** when the customer asks, the topic is sensitive, frustration builds up, or the bot is not confident, with a **summary for the advisor** | Chat tab, "Handover to advisor" |
| **KPIs**: containment rate, handover rate and reasons, containment per intent | KPIs tab |

## Run it

```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt                         # exact versions; add -r requirements-dev.txt for the tests
streamlit run streamlit_app.py                          # offline demo mode, no key needed
```

To use an LLM, copy `.env.example` to `.env` (gitignored) and set `ANTHROPIC_API_KEY=...` or `OPENAI_API_KEY=...`; see
[Run with an LLM key](docs/how-to/run-with-an-llm-key.md). For a reproducible install with hashes use
`pip install --require-hashes -r requirements.lock`.

Tested with Python 3.14. Without Python: `docker compose up --build` ([details](docs/how-to/run-with-docker.md)).

**Without an API key** the app runs in *offline demo mode*: keyword rules instead of the LLM classifier and
the best help-centre passage instead of a generated answer. The graph, the routing rules, the handover logic and
the KPI definitions are the same code in both modes; what differs is who classifies (keywords or the model), so
intent and sentiment of free text can differ between modes. The scripted scenarios in `scenarios.yaml` are tested
offline.

**With a key**, answers are generated and phrased in the customer's language (Dutch, French or English). If an
LLM call fails or times out (8 s, no retries), that turn falls back to the offline rules and the "Under the hood"
panel shows a warning, so a dead network costs one timeout per turn, not the demo.

Limits of offline mode, stated plainly:

- Fixed replies (greeting, refusal, handover, waiting) and offline answers are English only.
- Dutch questions work offline for the nine glossary terms in `app/graph.py` (`_GLOSSARY`); French and other
  Dutch wording mostly end in a low-confidence handover. Multilingual answers need the LLM.
- Prompt-injection detection offline is a keyword list. The answer is always a verbatim help-centre passage,
  so an injected instruction cannot change its content.
- The confidence threshold (0.12) is not calibrated: on the labelled set in `tests/retrieval_eval.yaml`, half
  of the near-topic out-of-scope questions are still answered offline. With a key the model's "not in the
  knowledge base" check is the second line of defence.
- Do not enter personal data: messages go unmasked to the LLM provider and into the handover summary.

Other commands:

```bash
python simulate.py --reset   # run 18 scripted conversations (scenarios.yaml) and print the KPIs
python -m pytest -q          # offline tests: rules, scenarios, KPIs, UI smoke; LLM path with a stub model
sh tools/check.sh            # what CI runs: lint, tests with coverage gate, dependency audit; ends in PASS or FAIL <step>
```

## How it works

```
classify ──┬─> handover    (asked for a human · sensitive topic · frustration on 2 turns)
           ├─> guardrail   (off-topic / prompt injection)
           ├─> greet
           ├─> waiting     (already handed over)
           └─> retrieve ──┬─> handover (no good match in the knowledge base)
                          └─> answer ──┬─> done
                                       └─> handover (model says: not in the knowledge base)
```

| File | What it does |
|---|---|
| `app/graph.py` | The LangGraph state machine: nodes, routing rules, prompts, per-conversation memory |
| `app/kb.py` | Loads `kb/*.md` and retrieves passages (TF-IDF; a vector store in production) |
| `app/llm.py` | Picks Claude or GPT from the environment (Claude when both keys are set), or offline mode; timeout and token limits |
| `app/metrics.py` | Conversation log and KPI calculation; the KPI definitions are in its docstring |
| `scenarios.yaml` | The scripted conversations: one source for the sidebar buttons, `simulate.py`, the demo script and the tests |
| `streamlit_app.py` | Chat UI, under-the-hood panel, KPI view, flow diagram |
| `kb/` | Six fictional help articles: billing, outage, moving, plans, account, cancellation |

Business rules sit as constants at the top of `app/graph.py` (`CONFIDENCE_THRESHOLD`, `FRUSTRATION_LIMIT`,
`SENSITIVE_INTENTS`), so the product conversation ("should cancellations always go to a human?") maps to
one line of code. The routing order is written down in the docstring of `app/graph.py`, and
`tests/test_rules.py` has a test per rule that fails when the rule is changed.

Containment rate = conversations answered from the knowledge base without a handover, divided by conversations
with a service request (answered or handed over). Greeting-only and off-topic-only conversations are counted
separately and do not raise containment.

## From POC to production (talking points)

- **Knowledge**: real help centre, embeddings + vector search, content owners and a freshness process.
- **Handover**: pass the summary and intent into the contact-centre platform's routing (skills-based queue).
- **Measurement**: containment *and* resolution (did the customer come back within 7 days?), CSAT per intent,
  cost per contact, false handovers vs. missed handovers.
- **Safety and compliance**: tell customers they are talking to an AI (EU AI Act transparency),
  no personal data in prompts without a legal basis (GDPR), red-team testing, answer evaluation sets per intent.
- **Actions**: authenticated tools (check outage at my address, invoice lookup, book a technician) are the next
  step from answering to resolving.

## Documentation and project files

- [docs/](docs/README.md): tutorial, how-tos, reference and explanation, plus the [decision records](docs/adr/README.md)
  and the [review](docs/review/README.md) that shaped the current code.
- [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), [BACKLOG.md](BACKLOG.md), [LICENSE](LICENSE) (MIT).

All brand names, prices and policies in this POC are invented.
