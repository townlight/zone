# Townlight Zoning Agent API & Discovery Guide

Townlight Zoning implements the [ForkCommons Agent-Ready Standard v1.0](https://github.com/forkcommons/.github/blob/main/docs/AGENT-READY-STANDARD.md).

- **Tagged Windows release `townlight-windows-v1.13.0.3` (`1.13.0.3`):** Level 1. `install-manifest.json` describes the signed `Townlight-Windows-x64-1.13.0.3.msi`, its `SHA256SUMS-Windows-1.13.0.3.txt`, silent installation, headless bootstrap, and the `/health` probe. The Windows 1.13.0.3 MSI ships Townlight Zoning 0.2.3 with Townlight Core 1.3.0.dev4.
- **Unreleased `main` (Townlight Zoning 0.2.3 + Townlight Core 1.3.0.dev7):** Level 3. Adds runtime discovery endpoints (`/robots.txt`, `/llms.txt`, `/api/v1/public/openapi.json`), operator-managed public-agent policy and rate limits, scoped delegated Bearer tokens, the `POST /api/v1/agent/mcp` JSON-RPC endpoint, and the persisted agent audit log.

> **Operator control surface status on unreleased `main`:** The Level 3 operator controls are exposed as authenticated operator API routes (`/api/v1/agent/policy`, `/api/v1/agent/tokens`, `DELETE /api/v1/agent/tokens/{id}`, `/api/v1/agent/audit`) secured by the trusted staff proxy contract (`X-Townlight-Zoning-Principal` and `X-Townlight-Zoning-Role` with role `planner`, `staff`, or `zoning_admin`, from a source in `TOWNLIGHT_ZONING_STAFF_TRUSTED_PROXY_CIDRS`, loopback `127.0.0.1/32` and `::1/128` by default; missing headers return `401`, untrusted source or wrong role returns `403`). A dedicated Agent Access UI panel or CLI command is pending; the API routes are the complete control surface today.

## Default Operator Policy

| Control | Default | Environment Variable | Invalid/Typo Behavior |
| :--- | :--- | :--- | :--- |
| Public live-agent read access (`ai-input`) | **ON** (`true`) | `TOWNLIGHT_ZONING_PUBLIC_AGENTS_ENABLED` | Fails closed to `false` (warning logged) |
| AI model training crawlers (`ai-train`) | **OFF** (`false`) | `TOWNLIGHT_ZONING_AI_TRAINING_ALLOWED` | Fails closed to `false` (warning logged) |
| Delegated operator agents (Bearer + MCP) | **OFF** (`false`) | `TOWNLIGHT_ZONING_DELEGATED_AGENTS_ENABLED` | Fails closed to `false` (warning logged) |
| Public/MCP rate limit (per client IP or token/min) | `60` (`1..=600`) | `TOWNLIGHT_ZONING_AGENT_RATE_LIMIT_PER_MINUTE` | Falls back to `60` (warning logged) |
| Agent Access sidecar path | Platform default (see below) | `TOWNLIGHT_ZONING_AGENT_ACCESS_PATH` | Overrides profile/testing defaults |

The sidecar path resolves in this order: `TOWNLIGHT_ZONING_AGENT_ACCESS_PATH`, `TOWNLIGHT_PROFILE_ROOT/agent-access/townlight-zoning.json`, a per-process temporary file when `TOWNLIGHT_ZONING_TESTING=1`, `%LOCALAPPDATA%\CivicSuite\agent-access\townlight-zoning.json` on Windows, and `~/.local/state/townlight/agent-access/townlight-zoning.json` on Linux/macOS. Once the sidecar exists, it wins over environment defaults; change policy through `PUT /api/v1/agent/policy`. The directory that holds the sidecar must be writable by the service account; if the sidecar folder or lock file cannot be created, the application fails to start. A corrupt sidecar is quarantined (`*.corrupt.<timestamp>`) and fails closed (`public_agents_enabled=false`, `delegated_agents_enabled=false`, `ai_training_allowed=false`).

Behind a reverse proxy, start the app with uvicorn `--proxy-headers --forwarded-allow-ips=<gateway IP>` (never `*`) so per-client rate limits use the real client address; an untrusted proxy header is ignored and all visitors share one bucket.

## Runtime Discovery Endpoints (unreleased `main`)

| Method & Path | Purpose |
| :--- | :--- |
| `GET /health` | JSON liveness probe (`{"status":"ok","service":"townlight_zoning","version":"0.2.3","townlight_core_version":"1.3.0.dev7"}`); always available |
| `GET /robots.txt` | Crawler rules with `Content-Signal` matching active policy and `Allow` before `Disallow`; always available |
| `GET /llms.txt` | Plain-Markdown overview, public routes, operator controls, and human-only gates (`403 public_agents_disabled` when off) |
| `GET /api/v1/public/openapi.json` | Filtered OpenAPI 3.1 schema containing only public GET routes, with security schemes and requirements stripped (`403` when off) |

## Public Routes (enforced by public-agent policy and rate limit)

| Method & Path | Purpose |
| :--- | :--- |
| `GET /health` | Dependency/version health JSON (exempt from the public rate limit and OFF switch) |
| `GET /` | Module status and boundaries |
| `GET /townlight_zoning` | Public zoning lookup page (UI) |
| `POST /api/v1/townlight_zoning/planner-review/classify` | Deterministic planner-review classifier for a resident question (public compute route; excluded from the public OpenAPI schema because it is POST-only) |

The public OpenAPI schema at `/api/v1/public/openapi.json` contains only the public GET routes (`/health`, `/`, `/townlight_zoning`); the POST-only public compute route is documented here and in `/llms.txt` instead.

The excluded lookup, question, and staff routes (`POST /api/v1/townlight_zoning/parcels/lookup`, `POST /api/v1/townlight_zoning/rules/use`, `POST /api/v1/townlight_zoning/rules/dimensional`, `POST /api/v1/townlight_zoning/standards/process-explanation`, `POST /api/v1/townlight_zoning/questions/answer`, `GET /townlight_zoning/staff`, and `/api/v1/townlight_zoning/staff/*`) are excluded from the public OpenAPI schema, the public routes list in `/llms.txt`, `/robots.txt` allow rules, the public-agent OFF switch, and the public rate limit. Agent tokens are blocked on all of them. `rules/use`, `rules/dimensional`, and `standards/process-explanation` require trusted staff proxy headers (`X-Townlight-Zoning-Principal` and `X-Townlight-Zoning-Role` with role `planner`, `staff`, or `zoning_admin`) from `TOWNLIGHT_ZONING_STAFF_TRUSTED_PROXY_CIDRS` (loopback by default). `parcels/lookup` and `questions/answer` stay reachable without login for the public page and use the sample dataset only; they open or write the configured `TOWNLIGHT_ZONING_PARCEL_RULE_DB_URL` database (creating or reading parcel, rule, and question-ledger tables, and recording resident answers in the question ledger) only for callers presenting trusted staff proxy headers. The staff shell page (`/townlight_zoning/staff`) and the staff API routes require trusted staff proxy headers. The public page needs `parcels/lookup` and `questions/answer`. If you use that page, add a rate limit at the gateway. Do not block them.

All public routes and discovery share one per-client sliding-window rate limit (`TOWNLIGHT_ZONING_AGENT_RATE_LIMIT_PER_MINUTE`, default `60` per minute) across `/llms.txt`, `/api/v1/public/openapi.json`, `/`, `/townlight_zoning`, and the public zoning compute POST route. Exceeding it returns HTTP `429 Too Many Requests` with a `Retry-After` header and `{"error":{"code":"public_rate_limited",...}}`. `/health` and `/robots.txt` are exempt from the public rate limit. The public rate limit is enforced per process in memory; with N server workers, a client can receive up to N times the configured limit.

Turning public agent access off (`public_agents_enabled=false`) returns HTTP `403` with `{"error":{"code":"public_agents_disabled",...}}` on `/`, `/townlight_zoning`, the public zoning compute POST route, `/llms.txt`, and `/api/v1/public/openapi.json`. Because those are shared public routes, this also blocks human visitors on them until public access is turned back on; `/health`, `/robots.txt`, and the excluded lookup, question, and staff routes remain available.

## Level 3 Delegated Agent Access (Operator-Controlled, Default Off)

1. An authenticated human operator enables delegated access with `PUT /api/v1/agent/policy` (`{"delegated_agents_enabled": true}`).
2. The operator mints a scoped token with `POST /api/v1/agent/tokens` (`{"name": "...", "scopes": ["read"]}`, optional `ttl_seconds`). The plaintext `tl_agent_<id>.<secret>` token is returned once; only its SHA-256 hash is persisted.
3. The agent calls `POST /api/v1/agent/mcp` with `Authorization: Bearer tl_agent_...` using JSON-RPC 2.0 (`initialize`, `notifications/initialized`, `ping`, `tools/list`, `tools/call`).

Available MCP tools (all require the `read` scope):

| Tool | Description |
| :--- | :--- |
| `zoning_health` | Return Townlight Zoning health status and version. |

Every authenticated MCP call except `ping` (which is counted in memory only) is recorded in the bounded persisted audit log (`GET /api/v1/agent/audit`) with `token_id`, `token_name`, `method`, `path_or_tool`, `outcome`, and `status_code`. `ping` calls never evict tool-read audit entries. Revoking a token with `DELETE /api/v1/agent/tokens/{id}` immediately rejects further calls with `401 agent_token_revoked`.

## Human-Only Gates

The following routes are blocked for delegated `tl_agent_...` Bearer tokens with `403` (`This operation requires a human operator session.`), even when delegated access is enabled:

- Staff workflow shell and staff API routes (`/townlight_zoning/staff`, `/api/v1/townlight_zoning/staff/*`): agent tokens are blocked on all of them, and the staff shell page and staff API routes require trusted staff proxy headers (`X-Townlight-Zoning-Principal` and `X-Townlight-Zoning-Role` with role `planner`, `staff`, or `zoning_admin`) from `TOWNLIGHT_ZONING_STAFF_TRUSTED_PROXY_CIDRS` (loopback by default).
- Deterministic lookup and question routes (`POST /api/v1/townlight_zoning/parcels/lookup`, `POST /api/v1/townlight_zoning/rules/use`, `POST /api/v1/townlight_zoning/rules/dimensional`, `POST /api/v1/townlight_zoning/standards/process-explanation`, `POST /api/v1/townlight_zoning/questions/answer`): agent tokens are blocked on all five. `rules/use`, `rules/dimensional`, and `standards/process-explanation` require trusted staff proxy headers (`X-Townlight-Zoning-Principal` and `X-Townlight-Zoning-Role` with role `planner`, `staff`, or `zoning_admin`) from `TOWNLIGHT_ZONING_STAFF_TRUSTED_PROXY_CIDRS` (loopback by default). `parcels/lookup` and `questions/answer` stay reachable without login for the public page and use the sample dataset only; they open or write the configured `TOWNLIGHT_ZONING_PARCEL_RULE_DB_URL` database (creating or reading parcel, rule, and question-ledger tables, and recording resident answers in the question ledger) only for callers presenting trusted staff proxy headers. The public page needs `parcels/lookup` and `questions/answer`. If you use that page, add a rate limit at the gateway. Do not block them.
- Agent Access policy, token, and audit administration (`/api/v1/agent/policy`, `/api/v1/agent/tokens`, `/api/v1/agent/audit`); requires trusted staff proxy headers (`X-Townlight-Zoning-Principal` and `X-Townlight-Zoning-Role` with role `planner`, `staff`, or `zoning_admin`) from `TOWNLIGHT_ZONING_STAFF_TRUSTED_PROXY_CIDRS` (loopback by default).
- API docs (`/openapi.json`, `/docs`, `/redoc`, `/docs/oauth2-redirect`); agent tokens blocked.

Discovery/health paths (`/health`, `/robots.txt`, `/llms.txt`, `/api/v1/public/openapi.json`), public routes (`/`, `/townlight_zoning`, and the public zoning compute POST route), and the MCP endpoint `/api/v1/agent/mcp` remain reachable with an agent Bearer token.

## Verifying Locally

```bash
python <forkcommons-.github>/tools/forkcommons-agent-check/agent_check.py verify-manifest install-manifest.json
python <forkcommons-.github>/tools/forkcommons-agent-check/agent_check.py verify-live http://127.0.0.1:8000 --require-level 2 --public-openapi-path /api/v1/public/openapi.json
```

On Git Bash for Windows, prefix the `verify-live` command with `MSYS_NO_PATHCONV=1` so the `/api/v1/public/openapi.json` path is not rewritten.
