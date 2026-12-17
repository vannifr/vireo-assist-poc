# Architecture decision records

Format: [MADR](https://adr.github.io/madr/). Newest last.

| ID | Title | Status |
|---|---|---|
| [0001](0001-tfidf-retrieval.md) | Use TF-IDF retrieval for the proof of concept | accepted |
| [0002](0002-sensitive-above-guardrail.md) | Sensitive topics route above the guardrail | accepted |
| [0003](0003-llm-failure-falls-back-offline.md) | An LLM failure falls back to the offline rules | accepted |
| [0004](0004-dotenv-overrides-shell.md) | .env overrides variables exported in the shell | accepted |
| [0005](0005-mit-license.md) | License the repository under MIT | accepted |
| [0006](0006-sonarcloud-quality-gate.md) | Use SonarCloud for the quality gate next to Ruff | superseded by 0007 |
| [0007](0007-local-woodpecker-and-sonarqube.md) | Run a local Woodpecker pipeline with a local SonarQube next to GitHub Actions | accepted |
| [0008](0008-langgraph-flow.md) | Use LangGraph for the conversation flow | accepted |
| [0009](0009-streamlit-ui.md) | Use Streamlit for the user interface | accepted |
| [0010](0010-provider-neutral-llm.md) | Select the LLM provider from the environment | accepted |
| [0011](0011-quality-toolchain.md) | Use standard tools for tests, lint, audit and secret scanning | accepted |
| [0012](0012-hashed-lockfile.md) | Pin direct dependencies and lock all of them with hashes | accepted |
| [0013](0013-scenarios-single-source.md) | Keep the demo scenarios in one YAML file | accepted |
| [0014](0014-json-conversation-log.md) | Store the conversation log in a JSON file | accepted |
| [0015](0015-documentation-structure.md) | Structure the documentation with Diataxis and keep decisions as MADR | accepted |
| [0016](0016-git-workflow.md) | Use trunk-based development with Conventional Commits and SemVer tags | accepted |
| [0017](0017-prompt-injection-defence.md) | Defend against prompt injection in layers | accepted |
| [0018](0018-no-pii-masking-in-poc.md) | Do not mask personal data in the proof of concept; warn the user | accepted |
| [0019](0019-mkdocs-generated-site.md) | Generate the documentation site with MkDocs and mkdocstrings | accepted |
| [0020](0020-tooling-configuration-and-container.md) | Keep tool settings in pyproject.toml and offer a container and optional pre-commit hooks | accepted |
