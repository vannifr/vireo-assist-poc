# Documentation

Organised by the four Diátaxis quadrants. Each document lives in exactly one.

| Quadrant | You want to | Documents |
|---|---|---|
| Tutorial | learn by doing | [A first conversation](tutorials/first-conversation.md) |
| How-to | get something done | [Run with an LLM key](how-to/run-with-an-llm-key.md), [Add a help article](how-to/add-a-help-article.md), [Change a business rule](how-to/change-a-business-rule.md), [Run the CI locally](how-to/run-ci-locally.md), [Rehearse the demo](how-to/rehearse-the-demo.md), [Run in a container](how-to/run-with-docker.md) |
| Reference | look something up | [Configuration](reference/configuration.md), [Glossary](reference/glossary.md), [Flow (generated)](reference/flow.md) |
| Explanation | understand why | [How the system works](explanation/how-it-works.md), [Architecture](explanation/architecture.md), [Security and privacy](explanation/security-and-privacy.md), [Testing strategy](explanation/testing-strategy.md), [Decisions (ADRs)](adr/README.md) |

The review that produced the current state of the code is kept in [review/](review/README.md).

## Generated site

The site is built from these files and the docstrings in `app/` ([ADR-0019](adr/0019-mkdocs-generated-site.md)):

```bash
pip install --require-hashes -r requirements.lock -r requirements-docs.lock
mkdocs serve        # http://127.0.0.1:8000 with live reload
mkdocs build --strict
```

The [code reference](reference/code.md) is generated from the docstrings.
