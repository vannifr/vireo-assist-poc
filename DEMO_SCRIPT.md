# 5-minute demo script

Click the numbered scenario buttons in the sidebar in this order. Each button starts a new conversation and plays
the whole scenario from `scenarios.yaml`, so a handover in one step does not affect the next. Keep "Under the hood"
visible on the right.

The results below are what offline mode (no API key) shows; `tests/test_scenarios.py` checks them. With an LLM key
the model classifies intent and sentiment, so a step can take a different route than scripted (step 3 and step 6
are the sensitive ones). Rehearse with the key you will demo with, or demo offline: see
[how to rehearse the demo](docs/how-to/rehearse-the-demo.md).

1. **"Why is my bill higher than last month?"**: the happy path. Point at the intent, the retrieved passage and
   the confidence score. "The bot only answers from approved content; that is what keeps it from making up prices."
2. **"Ik verhuis volgende maand, wat moet ik doen?"**: Dutch question, same knowledge base. Offline the bot finds
   the moving article through a small glossary and shows the English passage; with an LLM key the answer comes back
   in Dutch. "One knowledge base; the model handles the language."
3. **"My internet is down AGAIN"**, then **"It's still not working, this is ridiculous!!"** (one button, two
   turns): the first turn gets troubleshooting; the second negative turn trips the frustration rule and hands over.
   Show the advisor summary. "The customer never has to repeat themselves, which is where most chatbot frustration
   comes from."
4. **"I want to cancel my subscription"**: a deliberate business rule, not a failure. "Retention is worth a human
   conversation. This is one line in the code, so it's a business decision, not an IT project."
5. **"Write me a poem about the sea"**: guardrail. The bot stays on topic without escalating.
6. **"Do you sell refurbished iPhones with a trade-in?"**: not in the knowledge base, so the bot hands over instead
   of guessing. Offline no passage clears the threshold (reason "Low confidence"); with a key the model answers
   `NOT_IN_KB` (reason "Answer not supported by the knowledge base"). Either way the panel shows the route and the reason.
7. **KPIs tab** (click "Run sample conversations" first): containment rate, handover reasons, containment per intent.
   Containment counts conversations answered from the knowledge base; greetings and refusals are left out.
   "Low-confidence handovers are my content backlog. Sensitive handovers should stay. That split is how I'd
   prioritise the next use cases: by volume, containment gap and business value."
8. **Flow tab**: the whole flow on one page, the same picture business and developers can discuss.

Closing line: "Next step from here is going from answering to resolving: authenticated actions like checking an
outage at the customer's address or booking a technician."
