# How to change a business rule

The rules are constants at the top of `app/graph.py`: `CONFIDENCE_THRESHOLD`, `FRUSTRATION_LIMIT`,
`SENSITIVE_INTENTS`. The routing order is the docstring of the same file.

1. Change the constant or the order.
2. Run `python -m pytest -q`. `tests/test_rules.py` has one test per rule and fails when the old behaviour changes.
3. Update the test to the new rule, so a later change fails again.
4. Record the decision as an ADR in `docs/adr/` when it reverses an earlier one.
