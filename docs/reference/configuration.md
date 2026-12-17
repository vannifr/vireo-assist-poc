# Reference: configuration

## Environment variables (`app/llm.py`)

| Variable | Meaning | Default |
|---|---|---|
| `ANTHROPIC_API_KEY` | Use Claude | unset |
| `OPENAI_API_KEY` | Use GPT when no Anthropic key is set | unset |
| `ANTHROPIC_MODEL` | Claude model id | `claude-sonnet-5-5` |
| `OPENAI_MODEL` | GPT model id | `gpt-4.1-mini` |

With neither key the app runs offline. Variables come from `.env`, which overrides the shell.

## Constants

| Constant | File | Meaning |
|---|---|---|
| `CONFIDENCE_THRESHOLD` | `app/graph.py` | Minimum TF-IDF similarity of the best passage |
| `FRUSTRATION_LIMIT` | `app/graph.py` | Negative turns in one conversation before a handover |
| `SENSITIVE_INTENTS` | `app/graph.py` | Intents that always go to an advisor |
| `LLM_TIMEOUT_S`, `LLM_MAX_RETRIES`, `LLM_MAX_TOKENS` | `app/llm.py` | Client limits for both providers |
| `INTENT_BOOST` | `app/kb.py` | Ranking bonus for passages of the classified intent |

Current values are in the source; this table names them and does not copy them.
