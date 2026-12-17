# How to add a help article

1. Create `kb/<name>.md` starting with front matter:

   ```
   ---
   title: Roaming abroad
   intent: billing
   ---
   ```

   `intent` is one of the intents of `app/graph.py` (`billing`, `outage`, `moving`, `plan_change`, `account`, ...).
2. Write the body as short paragraphs separated by a blank line; each paragraph is one retrievable passage.
3. Keep it fictional: no real brands, prices or personal data.
4. Run `python -m pytest -q`; the retrieval tests (`tests/test_retrieval_eval.py`) show whether answers moved.

A file without front matter, or without `title` and `intent`, fails on start with a message naming the file.
