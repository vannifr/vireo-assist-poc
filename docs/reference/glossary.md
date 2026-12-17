# Glossary

| Term | Meaning |
|---|---|
| Intent | The main topic of a customer message (`billing`, `outage`, `moving`, `plan_change`, `account`, `cancel`, `complaint`, `greeting`, `human_request`, `off_topic`, `other`) |
| Passage | One paragraph of a help article in `kb/`, the unit of retrieval |
| Confidence | Cosine similarity of the best retrieved passage; below `CONFIDENCE_THRESHOLD` the bot hands over |
| Grounded answer | An answer built only from retrieved passages; the model replies `NOT_IN_KB` when they do not cover the question |
| Guardrail | The route that refuses off-topic messages and attempts to change the bot's instructions, without escalating |
| Handover | Passing the conversation to a human advisor with a summary, so the customer does not repeat themselves |
| Sensitive topic | An intent that always goes to an advisor (`SENSITIVE_INTENTS`: cancellation and complaint) |
| Frustration | A count of negative turns in one conversation; at `FRUSTRATION_LIMIT` the bot hands over |
| Containment | Share of conversations with a service request that were answered without a handover; definition in `app/metrics.py` |
| Offline mode | No API key: keyword rules classify and the best passage is the answer |
| Fallback | A turn that used the offline rules because an LLM call failed; recorded in `llm_fallback` and shown in the panel |
