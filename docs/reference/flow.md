# Flow (generated)

The wiring of the conversation graph exactly as LangGraph compiles it. Solid arrows are fixed edges, dotted arrows are
conditional edges (the routing rules in `_route` and the retrieve and answer checks). Do not edit the block by hand:
`tests/test_flow_docs.py` fails when it differs from `Assistant.mermaid()`. To regenerate, replace the block with the
output of:

```bash
python -c "from app.graph import Assistant; print(Assistant(None).mermaid())"
```

For the meaning of each route see [How the system works](../explanation/how-it-works.md).

<!-- generated:begin -->
```mermaid
---
config:
  flowchart:
    curve: linear
---
graph TD;
	__start__([<p>__start__</p>]):::first
	classify(classify)
	retrieve(retrieve)
	answer(answer)
	handover(handover)
	guardrail(guardrail)
	greet(greet)
	waiting(waiting)
	__end__([<p>__end__</p>]):::last
	__start__ --> classify;
	answer -.-> __end__;
	answer -.-> handover;
	classify -.-> greet;
	classify -.-> guardrail;
	classify -.-> handover;
	classify -.-> retrieve;
	classify -.-> waiting;
	retrieve -.-> answer;
	retrieve -.-> handover;
	greet --> __end__;
	guardrail --> __end__;
	handover --> __end__;
	waiting --> __end__;
	classDef default fill:#f2f0ff,line-height:1.2
	classDef first fill-opacity:0
	classDef last fill:#bfb6fc
```
<!-- generated:end -->
