<a id="townlight_zoning-agent-contract"></a>

# Townlight Zoning Agent Contract

## Governing contract and candidate identity

Scott's bounded completion contract governs. Legacy skills, automatic delegation,
milestone/review loops and generic extra gates require explicit invocation.
Preserve actual product requirements, required CI/release checks, security/data
safeguards and installed acceptance. Reuse unaffected evidence with its limits.

Current distribution: `townlight-zoning` 0.2.3; principal import:
`townlight_zoning`. Shared dependency: `townlight-core==1.3.0.dev7` (the signed Windows 1.13.0.3 MSI ships Townlight Core 1.3.0.dev4; unreleased `main` pins 1.3.0.dev7). Use the exact
coordinated source pins and local candidate wheels in the README; never fabricate
renamed historical release URLs. Source tests do not establish installed acceptance
or publication. The original [agent contract](docs/history/pre-naming-2026-11/AGENTS.md)
is retained as history, not current session authorization.

The candidate supports fresh branded databases and fresh profiles only. Preserve
existing data and refuse unmarked legacy initialization; no in-place upgrade or
old import shim is provided. The sole approved old active identifier is
`%LOCALAPPDATA%\CivicSuite` for that profile path only. Other retained old active
identifiers require Scott's approval in the single exception registry. Preserve
historical identities, third-party attribution and standalone CivicCast.

## Source Of Truth

- Upstream suite spec: `townlight/townlight/docs/TownlightUnifiedSpec.md`, especially section 10.
- Suite ADRs: `townlight/townlight/docs/architecture/`.
- The pinned Townlight Code candidate contract and source provenance govern zoning-code citations.

## Non-Negotiables

- Townlight Zoning never makes a zoning determination.
- Every resident-facing answer must state it is informational and not a determination.
- Every answer must cite source zoning-code sections or refuse/escalate.
- Staff-only precedent and interpretation notes must never leak to residents.
- Out-of-jurisdiction, low-confidence, and determination requests must escalate to planner review.
- Townlight Zoning depends on Townlight Core and Townlight Code; Townlight Core must never depend on Townlight Zoning.
- Code is Apache-2.0 (historical grants under docs/licensing/history/). Docs are CC BY 4.0.

## Core dependency boundary

Core auth, audit, catalog, connector, ingestion, exemption, search, scaffold and
verification contracts must be assessed against the pinned implementation.
Historical placeholder ADRs do not establish current absence. Keep the owning
product's dependency-boundary checks; this correction does not add consumers or
authorize importing an unused capability.

## Agent-Ready Standard v1.0

- `townlight_zoning/agent_ready.py` mounts the shared `townlight-core` Agent-Ready runtime (Level 3 on unreleased `main`; tagged Windows 1.13.0.3 is Level 1).
- Keep `PUBLIC_ROUTES`, `_EXCLUDED_PREFIXES`, `_OPENAPI_DENIED_PREFIXES`, `_DENIED_PREFIXES`, `allow_robot_paths`, and `disallow_robot_paths` in sync with `docs/AGENT-API.md` and `docs/llms.txt`.
- The lookup/question routes (`parcels/lookup`, `rules/use`, `rules/dimensional`, `standards/process-explanation`, `questions/answer`) stay excluded from public routes and blocked for agent tokens. `rules/use`, `rules/dimensional`, and `standards/process-explanation` require trusted staff proxy headers (`X-Townlight-Zoning-Principal` and `X-Townlight-Zoning-Role` with role `planner`, `staff`, or `zoning_admin`) from `TOWNLIGHT_ZONING_STAFF_TRUSTED_PROXY_CIDRS` (loopback by default). `parcels/lookup` and `questions/answer` stay reachable without login for the public page and use the sample dataset only; they open or write `TOWNLIGHT_ZONING_PARCEL_RULE_DB_URL` only for callers presenting trusted staff proxy headers. The staff shell page (`/townlight_zoning/staff`) and staff API routes require trusted staff proxy headers.
- Operator controls require trusted staff proxy headers (`X-Townlight-Zoning-Principal` and `X-Townlight-Zoning-Role` with role `planner`, `staff`, or `zoning_admin`) from `TOWNLIGHT_ZONING_STAFF_TRUSTED_PROXY_CIDRS` (loopback by default).
- Verify with `scripts/verify-docs.sh`, `scripts/verify-release.sh`, `pytest tests/test_agent_ready.py -q`, `agent_check.py verify-manifest install-manifest.json`, and Draft 2020-12 schema validation.

## Verification

Run meaningful affected checks and the repository-required release checks.
Report database, Docker and installed-workflow evidence separately; never turn
skips or historical results into current acceptance. Follow the bounded contract
for completion and continuation rather than an automatic audit/re-audit loop.

## CHECK TESTS TWICE RULE (Scott, Dec 10 2026) - every project, every agent, every time

Check every test twice before you run it, dispatch it, or build on it. Every time. No exceptions.
- Check 1: re-read the test against the code it tests. At each step: what process is running, what state exists, what happened just before (stops, restarts, in-memory vs saved state, timing, machine load).
- Check 2: confirm it another way before spending CI time, a long run, or money: a local run, a fixture test, or a written step-by-step trace.
- Only then run it. In your report, say what each check covered.
- Why: bad tests cost Scott time, usage, effort and money (Dec 10 2026: two rounds of hour-long CI exit runs failed only because of test mistakes a careful trace would have caught).
- Put this rule in every brief, handoff and prompt that you give to another agent.
