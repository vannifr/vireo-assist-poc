# How the system works

This page explains the system twice: what it does for a customer and an advisor (functional), and how the code
delivers it (technical). The diagrams are Mermaid, so they render on GitHub and in the documentation site.

## Functional view

### What it is for

Vireo Customer Assist is a customer-service chatbot for a **fictional** telecom operator. It answers routine questions
from approved help-centre articles and hands the conversation to a human advisor when it should not answer. It never
answers from general model knowledge, which is what keeps it from inventing prices or policies.

```mermaid
flowchart LR
    C([Customer]) -->|question| B[Vira, the assistant]
    B -->|answer from approved articles| C
    B -->|handover with summary| A([Human advisor])
    K[(Help-centre articles)] -->|only source of answers| B
    B -->|conversation outcomes| M[KPI view]
```

### What the assistant decides for every message

| Situation | What the assistant does | Why |
|---|---|---|
| Question about bill, outage, moving, plan or account | Searches the articles and answers from them, in the customer's language (with an LLM key) | The core use case |
| Customer wants to cancel, or files a complaint | Always hands over | A business decision: retention is worth a human conversation |
| Customer asks for a person | Hands over | Respect the request |
| A second negative message in one conversation | Hands over for frustration | Do not trap an unhappy customer |
| Off-topic message or an attempt to change the instructions | Declines politely and stays on topic, without escalating | Guardrail |
| Question the articles do not cover | Hands over instead of guessing | No invented answers |
| Greeting | Greets and explains what it can help with | Orientation |
| Message after a handover | Acknowledges it and waits for the advisor | The advisor takes over |

Every handover carries a short summary (topic, what the customer said, number of turns, mood), so the customer never
has to repeat themselves.

### What the people running it see

- **Chat tab:** the conversation, with an "Under the hood" panel showing intent, sentiment, frustration count, the route
  taken, the retrieval confidence, the retrieved passages and, after a handover, the reason and the advisor summary.
- **KPIs tab:** conversations, containment rate, handover rate, reasons for handover, and containment per intent.
  Low-confidence handovers show gaps in the content; sensitive handovers are intended.
- **Flow tab:** the routing as one diagram that business and developers can discuss.

### Two modes

| | Offline demo mode (no key) | LLM mode (Anthropic or OpenAI key) |
|---|---|---|
| Classifying intent and sentiment | Keyword rules | The model, with structured output |
| Answer | The best article passage, verbatim | Generated from the passages only, in the customer's language |
| When the model call fails | not applicable | That turn falls back to the offline rules, and the panel says why |

## Technical view

### Components

```mermaid
flowchart TB
    subgraph UI[Streamlit app: streamlit_app.py]
        CH[Chat tab]
        KP[KPIs tab]
        FL[Flow tab]
        SB[Sidebar: scenario buttons, model info]
    end
    subgraph Core[app/]
        G[graph.py<br/>LangGraph state machine and routing rules]
        L[llm.py<br/>provider selection from the environment]
        R[kb.py<br/>TF-IDF retrieval]
        MT[metrics.py<br/>KPIs and conversation log]
    end
    KB[(kb/*.md<br/>help articles)]
    SC[(scenarios.yaml<br/>demo scenarios)]
    LOG[(data/conversations.json<br/>gitignored)]
    LLM{{Anthropic or OpenAI<br/>chat model}}
    ENV[.env<br/>API key]

    CH --> G
    SB --> SC
    G --> R --> KB
    G --> L
    L -.->|only when a key is set| LLM
    ENV --> L
    G --> MT --> LOG
    KP --> MT
    FL --> G
```

### The conversation graph

Each customer message runs through the LangGraph state machine once. The state (messages, intent, sentiment,
frustration count, handover flag) is kept per conversation thread by an in-memory checkpointer.

```mermaid
flowchart TD
    S([Customer message]) --> CL[classify<br/>intent + sentiment]
    CL -->|after a handover| W[waiting]
    CL -->|asked for a person| H[handover]
    CL -->|cancel or complaint| H
    CL -->|frustration at the limit| H
    CL -->|off topic or injection| GR[guardrail]
    CL -->|greeting| GE[greet]
    CL -->|service question| RT[retrieve]
    RT -->|confidence at or above threshold| AN[answer]
    RT -->|below threshold| H
    AN -->|answer found| E([Reply])
    AN -->|model says NOT_IN_KB| H
    H --> E
    GR --> E
    GE --> E
    W --> E
```

The edges out of `classify` are checked **in this order, first match wins** (`_route` in `app/graph.py`):
after a handover, asked for a person, sensitive topic, frustration, off topic, greeting, otherwise retrieve.
Sensitive topics sit above the guardrail on purpose ([ADR-0002](../adr/0002-sensitive-above-guardrail.md)).
The constants `CONFIDENCE_THRESHOLD` (0.12), `FRUSTRATION_LIMIT` (2) and `SENSITIVE_INTENTS` (cancel, complaint) are
business rules; changing one needs a test that fails on the old behaviour
([how to change a rule](../how-to/change-a-business-rule.md)).

### One turn with an LLM key

```mermaid
sequenceDiagram
    actor C as Customer
    participant UI as Streamlit
    participant G as Graph
    participant M as Chat model
    participant R as Retrieval
    C->>UI: message
    UI->>G: chat(thread_id, text)
    G->>M: classify (structured output)
    M-->>G: intent, sentiment, wants_human, search query
    G->>G: apply routing order
    G->>R: search(query)
    R-->>G: passages with confidence
    G->>M: answer using ONLY the passages
    M-->>G: answer or NOT_IN_KB
    G-->>UI: state: reply, route, passages, handover reason
    UI-->>C: reply and "Under the hood" panel
    Note over G,M: A failed or timed-out call (8 s, no retries) falls back to the offline rules for that turn
```

### Retrieval

`app/kb.py` splits each `kb/*.md` article into passages and indexes them with TF-IDF. A query is scored by cosine
similarity; the best score is the **confidence**. Below the threshold the assistant does not answer
([ADR-0001](../adr/0001-tfidf-retrieval.md)). A small glossary lets nine common Dutch terms reach the English
articles offline; with a key the model handles the language.

### Safety layers

```mermaid
flowchart LR
    I[Customer text] --> P[Prompts mark text as data, not instructions]
    P --> CLS[Classifier routes injection attempts to the guardrail]
    CLS --> GR[Answers only from retrieved passages]
    GR --> NK[NOT_IN_KB becomes a handover, never shown]
    NK --> T[Tests: 11 injection cases with a stub model]
```

Details and known gaps: [Security and privacy](security-and-privacy.md).

### Measuring

`app/metrics.py` writes one entry per conversation (counts, intent, route, handover reason; no message text) to
`data/conversations.json`, atomically and under a lock. **Containment** is conversations answered from the knowledge
base divided by those answered plus those handed over; greetings and refusals are left out. The definitions live in
the module docstring and are pinned by `tests/test_metrics.py`.

### Quality pipeline

```mermaid
flowchart LR
    D[Developer] -->|commit to main| GH[GitHub]
    GH --> GA[GitHub Actions]
    GH --> WP[Woodpecker, local]
    GA --> J1[check: ruff, tests with coverage gate, pip-audit]
    GA --> J2[gitleaks secret scan]
    GA --> J3[docs: mkdocs build --strict]
    WP --> J4[check, gitleaks]
    WP --> J5[SonarQube quality gate, local server]
```

`tools/check.sh` is the one command behind the first job, locally and in both CI systems. It ends in `PASS` or
`FAIL <step>`. See [Testing strategy](testing-strategy.md) and [Run the CI locally](../how-to/run-ci-locally.md).

### What it is not (yet)

There is no persistent store, no authentication and no action on the customer's account (for example checking an
outage at an address or booking a technician). The knowledge base is small and fictional, and the confidence threshold
is not calibrated. A production system would add embeddings, masking of personal data before the model, and handover
into the contact-centre platform; see [Architecture](architecture.md) and the backlog.
