# How to run with an LLM key

1. Copy `.env.example` to `.env` in the project root (it is gitignored) and set one of:

   ```
   ANTHROPIC_API_KEY=your-key
   OPENAI_API_KEY=your-key
   ```

   Optional: `ANTHROPIC_MODEL`, `OPENAI_MODEL`. When both keys are set, Anthropic is used.
2. Start the app: `streamlit run streamlit_app.py`. The sidebar shows `LLM: <class> · <model>`.

`.env` overrides a variable of the same name exported in your shell (`app/llm.py`, see
[ADR-0004](../adr/0004-dotenv-overrides-shell.md)).

If a call fails or times out (8 s, no retries), that turn falls back to the offline rules and "Under the hood"
shows a warning. Do not enter personal data: messages go unmasked to the provider.
