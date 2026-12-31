#!/usr/bin/env bash
set -euo pipefail

required=(
  "README.md"
  "README.txt"
  "CHANGELOG.md"
  "CONTRIBUTING.md"
  "LICENSE"
  "LICENSE-CODE"
  "LICENSE-DOCS"
  ".gitignore"
  "AGENTS.md"
  "USER-MANUAL.md"
  "SECURITY.md"
  "SUPPORT.md"
  "CODE_OF_CONDUCT.md"
  ".github/PULL_REQUEST_TEMPLATE.md"
  ".github/ISSUE_TEMPLATE/bug_report.md"
  ".github/ISSUE_TEMPLATE/feature_request.md"
  ".github/ISSUE_TEMPLATE/config.yml"
  "docs/RECONCILIATION.md"
  "docs/MILESTONES.md"
  "docs/IMPLEMENTATION_PLAN.md"
  "docs/github-discussions-seed.md"
  "docs/index.html"
  "pyproject.toml"
  "townlight_zoning/__init__.py"
  "townlight_zoning/main.py"
  "townlight_zoning/models.py"
  "townlight_zoning/parcel_lookup.py"
  "townlight_zoning/rule_lookup.py"
  "townlight_zoning/qa.py"
  "townlight_zoning/question_ledger.py"
  "townlight_zoning/staff_context.py"
  "townlight_zoning/public_ui.py"
  "townlight_zoning/migrations/alembic.ini"
  "townlight_zoning/migrations/env.py"
  "townlight_zoning/migrations/guards.py"
  "townlight_zoning/migrations/versions/townlight_zoning_0001_schema.py"
  "townlight_zoning/migrations/versions/townlight_zoning_0002_parcel_rule_lookup_records.py"
  "townlight_zoning/migrations/versions/townlight_zoning_0003_question_ledger.py"
  "townlight_zoning/migrations/versions/townlight_zoning_0004_staff_workflows.py"
  "MILESTONE_7_DONE.md"
  "MILESTONE_8_DONE.md"
  "PRODUCTION_DEPTH_PARCEL_RULE_PERSISTENCE_DONE.md"
  "PRODUCTION_DEPTH_QUESTION_LEDGER_DONE.md"
  "install-manifest.json"
  "docs/AGENT-API.md"
  "docs/llms.txt"
  "townlight_zoning/agent_ready.py"
  "tests/test_agent_ready.py"
)

echo "==> Required-artifact check"
for file in "${required[@]}"; do
  if [[ ! -f "$file" ]]; then
    echo "FAIL: missing required artifact: $file" >&2
    exit 1
  fi
done

echo "==> Current-facing shipped/planned truth check"
current_files=("README.md" "README.txt" "USER-MANUAL.md" "docs/index.html")
bad_markers=(
  "TownlightZoning is shipping"
  "Shipping v0.1.0"
  "zoning answers are available"
  "parcel lookup is available"
  "GIS import is available"
  "zoning determinations are available"
  "legal advice is available"
  "planner review queue is available"
  "staff-only precedent is public"
  "v0.2.0 recovery release"
  "0.2.0 recovery release"
  "current product release"
  "current state: published v0.2.0"
  "recovery label recovered"
)

for file in "${current_files[@]}"; do
  for marker in "${bad_markers[@]}"; do
    if grep -Fqi "$marker" "$file"; then
      echo "FAIL: stale/planned-as-shipped marker '$marker' found in $file" >&2
      exit 1
    fi
  done
done

for file in README.md README.txt USER-MANUAL.md USER-MANUAL.txt; do
  if ! grep -Fq "Windows 1.13.0.3 current release" "$file"; then
    echo "FAIL: missing current release heading in $file" >&2
    exit 1
  fi
  if ! grep -Fq "Agent-Ready Standard v1.0" "$file"; then
    echo "FAIL: missing Agent-Ready Standard v1.0 section in $file" >&2
    exit 1
  fi
done
for file in README.md USER-MANUAL.md; do
  if ! grep -Fq "Townlight Zoning implements the" "$file"; then
    echo "FAIL: missing Agent-Ready implementation statement in $file" >&2
    exit 1
  fi
  if ! grep -Fq "ForkCommons Agent-Ready Standard v1.0" "$file"; then
    echo "FAIL: missing ForkCommons Agent-Ready Standard v1.0 link in $file" >&2
    exit 1
  fi
  if ! grep -Fq "## Agent-Ready Standard v1.0" "$file"; then
    echo "FAIL: missing Agent-Ready Standard v1.0 heading in $file" >&2
    exit 1
  fi
done
if ! awk '/^## Architecture$/{r=NR} /^## Agent-Ready Standard v1\.0$/{a=NR} /^## Discretionary processes and staff review$/{d=NR} END{exit !(r && a && d && r < a && a < d)}' README.md; then
  echo "FAIL: README.md Agent-Ready section placement" >&2
  exit 1
fi
if ! awk '/^## Architecture$/{r=NR} /^## Agent-Ready Standard v1\.0$/{a=NR} /^## Discretionary processes and staff review$/{d=NR} END{exit !(r && a && d && r < a && a < d)}' USER-MANUAL.md; then
  echo "FAIL: USER-MANUAL.md Agent-Ready section placement" >&2
  exit 1
fi
if ! awk '/^Architecture$/{r=NR} /^Agent-Ready Standard v1\.0$/{a=NR} /^Discretionary processes and staff review$/{d=NR} END{exit !(r && a && d && r < a && a < d)}' README.txt; then
  echo "FAIL: README.txt Agent-Ready section placement" >&2
  exit 1
fi
if ! awk '/^Architecture$/{r=NR} /^Agent-Ready Standard v1\.0$/{a=NR} /^Discretionary processes and staff review$/{d=NR} END{exit !(r && a && d && r < a && a < d)}' USER-MANUAL.txt; then
  echo "FAIL: USER-MANUAL.txt Agent-Ready section placement" >&2
  exit 1
fi
for file in README.md USER-MANUAL.md; do
  if ! awk '/^## Contents$/{c=NR} /^- \[Architecture\]/{r=NR} /^- \[Agent-Ready Standard v1\.0\]/{a=NR} /^- \[Discretionary processes and staff review\]/{d=NR} END{exit !(c && r && a && d && c < r && r < a && a < d)}' "$file"; then
    echo "FAIL: $file Contents Agent-Ready entry placement" >&2
    exit 1
  fi
  if ! awk '/id="toc-architecture"/{r=NR} /id="toc-agent-ready-standard-v10"/{a=NR} /id="toc-discretionary-processes-and-staff-review"/{d=NR} END{exit !(r && a && d && r < a && a < d)}' "$file"; then
    echo "FAIL: $file top TOC Agent-Ready entry placement" >&2
    exit 1
  fi
  if awk '/^Contents$/{exit} /^- Agent-Ready Standard v1\.0$/{bad=1} END{exit bad}' "$file"; then
    :
  else
    echo "FAIL: $file stray top-level Agent-Ready TOC entry before Contents" >&2
    exit 1
  fi
done
for file in README.txt USER-MANUAL.txt; do
  if ! awk '/^Contents$/{c=NR} /^- Architecture$/{r=NR} /^- Agent-Ready Standard v1\.0$/{a=NR} /^- Discretionary processes and staff review$/{d=NR} END{exit !(c && r && a && d && c < r && r < a && a < d)}' "$file"; then
    echo "FAIL: $file Contents Agent-Ready entry placement" >&2
    exit 1
  fi
  if ! awk '/^  - Architecture$/{r=NR} /^  - Agent-Ready Standard v1\.0$/{a=NR} /^  - Discretionary processes and staff review$/{d=NR} END{exit !(r && a && d && r < a && a < d)}' "$file"; then
    echo "FAIL: $file top TOC Agent-Ready entry placement" >&2
    exit 1
  fi
  if awk '/^Contents$/{exit} /^- Agent-Ready Standard v1\.0$/{bad=1} END{exit bad}' "$file"; then
    :
  else
    echo "FAIL: $file stray top-level Agent-Ready TOC entry before Contents" >&2
    exit 1
  fi
done

echo "VERIFY-DOCS: PASSED"
