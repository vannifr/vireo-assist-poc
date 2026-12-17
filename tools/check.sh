#!/bin/sh
# The check command: local and CI run this same file. The last stdout line is exactly `PASS` or `FAIL <step>`.
# Steps: lint (ruff), test (pytest, offline, coverage gate), audit (pip-audit on the pinned runtime packages).
# Secret scanning (gitleaks) runs as a separate CI job and the Sonar quality gate runs in Woodpecker; they need the full git history
# and a token. A missing tool fails its step.
set -u
cd "$(dirname "$0")/.." || { echo "FAIL setup"; exit 1; }
BIN=""; [ -x .venv/bin/python ] && BIN=".venv/bin/"
log=$(mktemp); trap 'rm -f "$log"' EXIT

step() { # step <name> <command...>
    name=$1; shift
    if "$@" >"$log" 2>&1; then echo "ok    $name"; else cat "$log"; echo "FAIL $name"; exit 1; fi
}

unset ANTHROPIC_API_KEY OPENAI_API_KEY
step lint  "${BIN}ruff" check --select E9,F,B,UP,SIM .
step test  "${BIN}python" -m pytest -q --cov=app --cov=simulate --cov=streamlit_app --cov-branch --cov-report=xml --cov-fail-under=90
step audit "${BIN}pip-audit" -r requirements.txt
echo PASS
