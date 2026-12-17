# How to run the CI locally (Woodpecker and SonarQube)

`.woodpecker.yml` runs the same steps as `.github/workflows/ci.yml` on a Woodpecker server of your own, plus a
SonarQube quality gate against a SonarQube server of your own.

| Step | What it does |
|---|---|
| `check` | `sh tools/check.sh`: lint, offline tests with a coverage gate, dependency audit, from the hashed lockfile |
| `secret-scan` | gitleaks over the whole history |
| `sonarqube` | sonar-scanner; the quality gate blocks, and a failure prints the failed conditions and the open issues |

## One-time setup

1. A Woodpecker server connected to GitHub, with `woodpecker-cli` configured (`WOODPECKER_SERVER`, `WOODPECKER_TOKEN`).
2. A SonarQube server reachable from the step containers.
3. Two Woodpecker secrets, global or per repository, available to the `push` event: `sonar_host_url` and `sonar_token`.
   Only the `sonarqube` step receives them; it runs no repository code and only on `main`.
4. Activate the repository:

   ```bash
   woodpecker-cli repo add "$(gh api repos/<owner>/vireo-assist-poc -q .id)"
   ```

## Run and read

A push to `main` starts a pipeline. Follow it with `woodpecker-cli pipeline ls <owner>/vireo-assist-poc` and
`woodpecker-cli pipeline ps <owner>/vireo-assist-poc <number>`. The Sonar project key is the repository name.

The project settings shared with GitHub Actions are in `sonar-project.properties`; GitHub Actions passes its own
project key and organisation (SonarCloud) on the command line, see [ADR-0006](../adr/0006-sonarcloud-quality-gate.md)
and [ADR-0007](../adr/0007-local-woodpecker-and-sonarqube.md).
