# Architecture

Vireo Customer Assist answers routine customer questions from approved help-centre content and hands over to a
person when it should not answer. It is a LangGraph state machine: one node per decision, one routing function
per edge. The functional and technical walkthrough with diagrams is in [How the system works](how-it-works.md); a short flow diagram is in the [README](https://github.com/vannifr/vireo-assist-poc/blob/main/README.md#how-it-works).

## Why these choices

- **Grounded answers only.** The model may answer only from the retrieved passages and must say `NOT_IN_KB`
  otherwise, which becomes a handover. This is what keeps the bot from inventing prices or policies.
- **Business rules as data.** Handover conditions are constants and a documented routing order, so a product
  conversation maps to a line of code and a test ([how to change a rule](../how-to/change-a-business-rule.md)).
- **Offline mode is a first-class path.** The same graph runs with keyword rules and extractive answers, so the
  demo does not depend on a key or a network, and the test suite runs offline.
- **Failures degrade, they do not crash.** A failed LLM call falls back to the offline rule for that turn
  ([ADR-0003](../adr/0003-llm-failure-falls-back-offline.md)).
- **KPIs are defined in code.** Containment counts only conversations with a service request; the definitions are
  in the docstring of `app/metrics.py` and checked by `tests/test_metrics.py`.

## What a production system would change

Real knowledge with embeddings and a vector store, a persistent conversation store, authenticated actions,
masking of personal data before the LLM, and handover into the contact-centre platform.
