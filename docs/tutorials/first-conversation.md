# Tutorial: a first conversation

You will start the app offline and watch the bot answer, refuse and hand over. About five minutes; no API key.

1. Install and start (see the README, "Run it"). The sidebar shows `Offline demo mode (no API key)`.
2. In the sidebar, click the first scenario button (the bill question). The chat shows an answer taken from a
   help article; "Under the hood" shows the intent, the confidence and the retrieved passages.
3. Click the scenario with "My internet is down AGAIN". The first turn gets troubleshooting; the second turn
   hands over because the frustration limit is reached, and the advisor summary appears.
4. Click the cancellation scenario. A cancellation always goes to an advisor: that is a business rule, not a failure.
5. Click the poem scenario. The bot refuses politely and does not escalate.
6. Open the KPIs tab, press "Run sample conversations", and read containment and the handover reasons.

Every button plays one scenario from `scenarios.yaml` in a fresh conversation. To see the same flow with
generated, multilingual answers, follow [Run with an LLM key](../how-to/run-with-an-llm-key.md).
