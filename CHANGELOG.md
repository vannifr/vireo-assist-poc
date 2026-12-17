# Changelog

All notable changes, generated from Conventional Commits by git-cliff. Versions follow SemVer.
## v0.1.0 - 2026-12-17

### CI
- Run tools/check.sh from a hashed lockfile and add a token-gated Sonar quality gate
- Add local Woodpecker pipeline with the same steps plus the SonarQube quality gate
- Measure coverage over all sources; document the local Woodpecker and Sonar setup
- Drop SonarCloud from GitHub Actions; the quality gate stays on the local SonarQube (supersedes ADR-0006)

### Chores
- Add repository standard files (licence, contributing, security, agent rules, backlog, editorconfig, dependabot)
- Add code of conduct and issue and pull request templates
- Configure git-cliff for the changelog

### Documentation
- Add Diataxis documentation, MADR decision records and review note; move review files to docs/review
- **backlog:** Note that the local Woodpecker pipeline already runs Sonar
- Add ADRs 0008-0018 (tool choices), security, testing, rehearsal and glossary documents
- Add .env.example with placeholders only
- Generate a documentation site with MkDocs and mkdocstrings (ADR-0019), built strict in CI
- Explain how the system works, functionally and technically, with Mermaid diagrams
- ADR-0020, container how-to, red-team result, threshold analysis, citation file; backlog update

### Fixes
- **ci:** Quote the Sonar step name so the workflow parses
- **graph:** Mark a neutral question about a problem as neutral sentiment in the classifier prompt
- **graph:** Use json_schema structured output for the classifier, verified with a real call (BL-01)

### Refactoring
- **graph:** Reduce classify complexity, share fallback logging, drop unused node params (Sonar S3776, S1192, S3358, S1172)

### Tests
- Split composite assertions and unify assertion order (Sonar S9073, S3415)
- Keep the Flow tab and the generated flow page in sync with the graph (BL-05)

### Build
- Tool settings in pyproject.toml, optional pre-commit hooks, demo container built in CI
