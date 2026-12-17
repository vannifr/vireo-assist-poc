# Changelog

All notable changes, generated from Conventional Commits by git-cliff. Versions follow SemVer.
## v0.1.1 - 2026-12-17

### Build and dependencies
- **deps:** Bump actions/checkout from 4.4.0 to 7.0.1 (#3)
- **deps:** Bump gitleaks/gitleaks-action from 2.3.9 to 3.0.0 (#2)
- **deps:** Bump actions/upload-artifact from 4.6.2 to 7.0.2 (#4)
- **deps:** Bump actions/setup-python from 5.6.0 to 7.1.0 (#5)

### CI
- Publish the documentation site on GitHub Pages; branch protection is on
- Give the secret-scan job read access to pull requests so Dependabot pull requests pass

### Documentation
- **backlog:** Record branch protection, Pages and the Python 3.15 image bump as blocked

## v0.1.0 - 2026-12-17

### Build and dependencies
- Tool settings in pyproject.toml, optional pre-commit hooks, demo container built in CI

### CI
- Run tools/check.sh from a hashed lockfile and add a token-gated Sonar quality gate
- Add local Woodpecker pipeline with the same steps plus the SonarQube quality gate
- Measure coverage over all sources; document the local Woodpecker and Sonar setup
- Drop SonarCloud from GitHub Actions; the quality gate stays on the local SonarQube (supersedes ADR-0006)

### Chores
- Add repository standard files (licence, contributing, security, agent rules, backlog, editorconfig, dependabot)
- Add code of conduct and issue and pull request templates
- Configure git-cliff for the changelog
- **release:** Changelog for v0.1.0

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

