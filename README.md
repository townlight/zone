Townlight Zoning, in the Townlight for Windows public beta, puts parcel context and cited rules in one review for town staff. [A Fork Commons project](https://forkcommons.org/townlight.html#shipping-now).

## Windows 1.13.0.3 current release

Townlight for Windows 1.13.0.3 is the current signed public beta. See the [release notes](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

Townlight for Windows 1.13.0.3 is a feature update. It adds the Request pile and draft answers to Townlight Records on Windows: a clerk can bring in public records requests from email files, lists, or a read-only mailbox, count due dates under the Colorado and Massachusetts records laws, and draft, approve, and send answers one request at a time. It adds released-before copies, a requester's private page for requests sent from the town website, and optional local-AI help to find repeat requests (off until an administrator turns it on). Townlight Safety 0.1.1 is included as an unpublished `inspections-preview` candidate: it stores approved public information, training records, and aggregate statistics, excludes criminal-justice information, and is not police records. The city website gets fixes for Parks, 311, email preferences, meeting captions, and public records requests. Security fixes stop the Resident/Public walk-up screen from showing other people's records requests and clear staff data when switching to Resident/Public. Townlight Core is 1.3.0.dev4, Townlight Records 1.8.3, Townlight Meetings 1.0.9, and Townlight Code 1.0.11. No module version changed from 1.13.0.2.

This module is released as part of the Townlight Windows suite. For the current release, see [Townlight Windows 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3).

For an existing city, make and verify a backup, close Townlight, run the signed Windows 1.13.0.3 MSI, then reopen Townlight under the same Windows account and existing profile. Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data. See the [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

## Windows 1.9.2.1 historical Suite release

This component remains part of Townlight's Windows desktop suite; 1.9.2.1 is not a standalone release of this repository. See the signed release for the exact integrated source, installer identity and acceptance limits.

Acceptance used synthetic data and a test portal on the physical Windows host with a clean Windows Sandbox guest on the same PC. It does not establish recovery under another Windows account, on a production portal or in city network operation, direct MSI upgrade from an earlier version, new hardware or broadcast acceptance, or PDF/UA and full assistive-technology review.

[Release and downloads](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.9.2.1) · [Acceptance and limits](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.9.2.1/ACCEPTANCE-Windows-1.9.2.1.md)

Townlight for Windows 1.13.0.3 (signed public beta)

Earlier release: Windows 1.8.1.1 added shared meeting imports for 31 source families, with 34 supported source/format pairs. Installed Windows Sandbox checks exercised preview, save and durable readback using public captures and fixtures, plus the documented Townlight handoffs. These checks do not establish automatic discovery on every live portal or a complete retest of every module.

- <a href="https://townlight.github.io/manuals/zoning.html#townlight-zoning-manual" id="toc-townlight-zoning-manual">Townlight Zoning Manual</a>
  - <a href="https://townlight.github.io/manuals/zoning.html#contents" id="toc-contents">Contents</a>
  - <a href="https://townlight.github.io/manuals/zoning.html#using-this-manual" id="toc-using-this-manual">Using this manual</a>
  - <a href="https://townlight.github.io/manuals/zoning.html#beta-identity" id="toc-beta-identity">Beta identity</a>
  - <a href="https://townlight.github.io/manuals/zoning.html#first-run" id="toc-first-run">First run</a>
  - <a href="https://townlight.github.io/manuals/zoning.html#daily-workflow" id="toc-daily-workflow">Daily workflow</a>
  - <a href="https://townlight.github.io/manuals/zoning.html#connected-workflows" id="toc-connected-workflows">Connected workflows</a>
  - <a href="https://townlight.github.io/manuals/zoning.html#architecture" id="toc-architecture">Architecture</a>
  - <a href="https://townlight.github.io/manuals/zoning.html#agent-ready-standard-v10" id="toc-agent-ready-standard-v10">Agent-Ready Standard v1.0</a>
  - <a href="https://townlight.github.io/manuals/zoning.html#discretionary-processes-and-staff-review" id="toc-discretionary-processes-and-staff-review">Discretionary processes and staff review</a>
  - <a href="https://townlight.github.io/manuals/zoning.html#technical-specifications" id="toc-technical-specifications">Technical specifications</a>
  - <a href="https://townlight.github.io/manuals/zoning.html#configuration-and-administration" id="toc-configuration-and-administration">Configuration and administration</a>
  - <a href="https://townlight.github.io/manuals/zoning.html#api-and-integration-examples" id="toc-api-and-integration-examples">API and integration examples</a>
  - <a href="https://townlight.github.io/manuals/zoning.html#mcp-and-automation-boundary" id="toc-mcp-and-automation-boundary">MCP and automation boundary</a>
  - <a href="https://townlight.github.io/manuals/zoning.html#security-and-permissions" id="toc-security-and-permissions">Security and permissions</a>
  - <a href="https://townlight.github.io/manuals/zoning.html#backup-recovery-and-maintenance" id="toc-backup-recovery-and-maintenance">Backup recovery and maintenance</a>
  - <a href="https://townlight.github.io/manuals/zoning.html#troubleshooting" id="toc-troubleshooting">Troubleshooting</a>
  - <a href="https://townlight.github.io/manuals/zoning.html#verified-workflows-and-limits" id="toc-verified-workflows-and-limits">Verified workflows and limits</a>
  - <a href="https://townlight.github.io/manuals/zoning.html#terms-of-service-and-license" id="toc-terms-of-service-and-license">Terms of service and license</a>
  - <a href="https://townlight.github.io/manuals/zoning.html#glossary" id="toc-glossary">Glossary</a>
  - <a href="https://townlight.github.io/manuals/zoning.html#alphabetical-subject-index" id="toc-alphabetical-subject-index">Alphabetical subject index</a>
  - <a href="https://townlight.github.io/manuals/zoning.html#source-and-document-control" id="toc-source-and-document-control">Source and document control</a>

# Townlight Zoning Manual

## Earlier release: shared meeting imports · Windows 1.8.1.1

Windows 1.8.1.1 added shared meeting imports for 31 source families, with 34 supported source/format pairs. Installed Windows Sandbox checks exercised preview, save and durable readback using public captures and fixtures, plus the documented Townlight handoffs. These checks do not establish automatic discovery on every live portal or a complete retest of every module.

[All 31 sources, formats and handoffs](https://townlight.github.io/manuals/meeting-imports.html) · [Installed acceptance](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.8.1.1/ACCEPTANCE-Windows-1.8.1.1.md).

The release acceptance summary and corresponding-source archive identify the exact packaged component sources, artifact hashes and installed evidence for Windows 1.13.0.3.


**Townlight Beta 1** · Windows 1.13.0.3 documentation

## Contents

- [Using this manual](https://townlight.github.io/manuals/zoning.html#using-this-manual)
- [Beta identity](https://townlight.github.io/manuals/zoning.html#beta-identity)
- [First run](https://townlight.github.io/manuals/zoning.html#first-run)
- [Daily workflow](https://townlight.github.io/manuals/zoning.html#daily-workflow)
- [Connected workflows](https://townlight.github.io/manuals/zoning.html#connected-workflows)
- [Architecture](https://townlight.github.io/manuals/zoning.html#architecture)
- [Agent-Ready Standard v1.0](https://townlight.github.io/manuals/zoning.html#agent-ready-standard-v10)
- [Discretionary processes and staff review](https://townlight.github.io/manuals/zoning.html#discretionary-processes-and-staff-review)
- [Technical specifications](https://townlight.github.io/manuals/zoning.html#technical-specifications)
- [Configuration and administration](https://townlight.github.io/manuals/zoning.html#configuration-and-administration)
- [API and integration examples](https://townlight.github.io/manuals/zoning.html#api-and-integration-examples)
- [MCP and automation boundary](https://townlight.github.io/manuals/zoning.html#mcp-and-automation-boundary)
- [Security and permissions](https://townlight.github.io/manuals/zoning.html#security-and-permissions)
- [Backup recovery and maintenance](https://townlight.github.io/manuals/zoning.html#backup-recovery-and-maintenance)
- [Troubleshooting](https://townlight.github.io/manuals/zoning.html#troubleshooting)
- [Verified workflows and limits](https://townlight.github.io/manuals/zoning.html#verified-workflows-and-limits)
- [Terms of service and license](https://townlight.github.io/manuals/zoning.html#terms-of-service-and-license)
- [Glossary](https://townlight.github.io/manuals/zoning.html#glossary)
- [Alphabetical subject index](https://townlight.github.io/manuals/zoning.html#alphabetical-subject-index)
- [Source and document control](https://townlight.github.io/manuals/zoning.html#source-and-document-control)

## Using this manual

Townlight Zoning helps planners, land-use staff and authorized reviewers. Zoning combines local parcel geometry, cited zoning rules and staff review. It retains questions, corrections and snapshots with provenance so downstream staff can identify the precise evidence used.

Staff should begin with First run and Daily workflow. Administrators should also read Architecture, Technical specifications, Configuration, Security and Recovery. Developers should use the exact API/data dictionary and examples. The table of contents and alphabetical subject index link to the relevant sections in the HTML edition; the PDF preserves headings and searchable text. An editable Word edition is included with the same documentation companion.

## Beta identity

| Identity | Value |
|----|----|
| Documentation | Townlight Beta 1 |
| Windows MSI version | 1.13.0.3 |
| Product component | townlight-zoning 0.2.3 |
| Principal import package | townlight_zoning |
| Native desktop source version | 1.13.0-3 |
| Published MSI checksums | [SHA-256 checksums](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/SHA256SUMS-Windows-1.13.0.3.txt) and [Windows acceptance summary](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md) |
| Current owned software license | Apache-2.0 (code) · CC BY 4.0 (documents) |
| Acceptance composition | Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data. |

## First run

### Fresh installation

For a new city, install the signed Townlight Windows 1.13.0.3 MSI and complete first-run under the intended named Windows account with an empty database and a new profile. Current release acceptance: [Acceptance and limits](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

1.  Download the signed MSI, matching source companion and checksums from the [public Windows release](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3).
2.  Verify the MSI hash and Authenticode publisher before installation. See the [Windows acceptance summary](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md) for the tested setup.
3.  Launch Townlight under the intended Windows account and choose storage folders. On the setup screen, choose the profile labeled **Townlight Inspections candidate** (it installs all 23 modules): Core, Records, Meetings, Code, Access, Notice, Zoning, Planning, Permitting, Inspections, Boards & Commissions, Contracts, Procurement, Data, Budget, Grants, 311, Communications, Parks, Utilities, Library, Elections and Safety.
4.  Enter the city profile, time zone and contacts. Create the first named local administrator, sign in and choose protected backup storage. **Continue without local AI** is valid for the deterministic workflows.
5.  Select **Run Health Check**, then choose **Finish setup**; in System Health, if **Prepare Records** appears, choose it and follow its prompts, otherwise skip it.
6.  Create named staff through Settings. Import authorized sources using each product’s source library. All examples in this package are synthetic; they are not municipal authority.
7.  Set up Station during first run with the profile labeled Townlight Inspections candidate or with Meetings and Records selected. On an existing installation, open Settings → Modules → Townlight Station → Set up meeting recording. Configure vision explicitly only if automatic photo drafting is selected.

## Daily workflow

<span id="workflow-1"></span>

### 1. Prepare parcel data

Use the complete supported bundle, including jurisdiction, dataset metadata and original hashes. The coordinates must be EPSG:4326. A loose geometry file is not the full source envelope.

<span id="workflow-2"></span>

### 2. Import and inspect

Check the complete source envelope before selecting Import parcel dataset. That control submits directly; inspect the saved validation/provenance result afterward. Correct a refused source bundle and preserve the evidence. Do not force acceptance by editing SQL.

<span id="workflow-3"></span>

### 3. Register cited rules

Associate the zone, rule kind/key and value with the relevant public Code section. Inspect overlays and effective context. Leave missing authority visible for planner review.

<span id="workflow-4"></span>

### 4. Ask a parcel question

Look up the intended parcel and ask the supported question. Read the returned citation, applicability and disclaimer. Do not present an uncertain answer as an official decision.

<span id="workflow-5"></span>

### 5. Record review and context

Record a correction and its reason when needed. Select permitted Meetings history explicitly. Preserve the question/review history and distinguish staff-only precedent from public material.

<span id="workflow-6"></span>

### 6. Create a snapshot

Review the audience and exact content before creating the immutable snapshot. A public snapshot must satisfy its permitted-source contract; choosing a public label does not sanitize private notes.

<span id="workflow-7"></span>

### 7. Use it downstream

Select the exact snapshot for Records or the permitted provider path. The receiving workflow rechecks visibility, source identity and hash before retaining or exporting it.

### Working safely

Use your own named account and save before leaving a screen. A saved draft is durable; unsaved form text may not be. If a write has an unknown result, reopen its record before repeating it.

Read source jurisdiction, dates, citation, version and visibility. A copied source hash identifies exact bytes, not their legal applicability. If a source changes or permission is removed, resolve the source problem rather than substituting stale cached content.

Keep originals and derivatives separate. Review the intended audience before export. A public summary excludes private fields only through the applicable copy contract and your review. A renamed private packet is still private content.

Drafting, review, approval, attachment, export, fulfillment and publication are separate operations. A Townlight workpaper does not itself adopt law, issue a permit, impose a fine or release a records response. The responsible staff member records the applicable decision.

## Connected workflows

Consumes Code authority and permitted Meetings evidence. Supplies permitted snapshots to Records and context to Planning and Permitting.

| Direction | Material |
|----|----|
| Input | A supported EPSG:4326 GeoJSON envelope, jurisdiction and dataset metadata, public Code authority and permitted meeting evidence. |
| Output | Source-backed parcel context, informational answers, recorded human corrections and reviewed snapshots with stable hashes. |

### Product boundary

The accepted path is local GeoJSON/PostGIS. It does not establish every ArcGIS, assessor or CKAN connector. Answers and process explanations are informational and do not issue an entitlement or an official zoning determination.

## Architecture

<figure>
<img src="https://townlight.github.io/assets/zoning-architecture.svg" alt="Townlight Zoning architecture and evidence flow" />
<figcaption aria-hidden="true">Townlight Zoning architecture and evidence flow</figcaption>
</figure>

The drawing shows the principal staff/evidence path. Native commands carry trusted identity to Python business services; PostgreSQL and retained original files hold durable state. A downstream copy does not silently transfer decision authority. Station has its own configured authority/media boundary, database and mutable files. The connected-workflow text supplies the drawing’s reading order and accessibility alternative.

## Agent-Ready Standard v1.0

Townlight Zoning implements the [ForkCommons Agent-Ready Standard v1.0](https://github.com/forkcommons/.github/blob/main/docs/AGENT-READY-STANDARD.md) on unreleased `main` (Level 3). The Windows 1.13.0.3 MSI is Level 1: it ships Townlight Zoning 0.2.3 with Townlight Core 1.3.0.dev4 and does not include the discovery or delegated-agent endpoints. These endpoints are in the standalone Zoning app, not in the installed desktop app.

### What this means in plain language

- Agents and crawlers can read a machine-readable map of the public surface (`/robots.txt`, `/llms.txt`, and `/api/v1/public/openapi.json`) when public agent access is on (the default).
- Public discovery and the stateless public planner-review classifier (`POST /api/v1/townlight_zoning/planner-review/classify`) share one per-client rate limit and one operator OFF switch. Turning public agent access off returns `403 public_agents_disabled` on those shared public routes (`/`, `/townlight_zoning`, and the public planner-review classifier) for human visitors too; `/health` and `/robots.txt` remain available.
- Delegated agents are off by default. An operator enables them and mints scoped Bearer tokens through the operator API; every authenticated MCP call except `ping` (which is only counted) is recorded in the bounded audit log and revocation takes effect immediately.
- The deterministic lookup and question routes (`parcels/lookup`, `rules/use`, `rules/dimensional`, `standards/process-explanation`, and `questions/answer`), the staff workflow shell and staff APIs, the Agent Access controls, and API docs are blocked for agent tokens. `rules/use`, `rules/dimensional`, and `standards/process-explanation` require trusted staff proxy headers (`X-Townlight-Zoning-Principal` and `X-Townlight-Zoning-Role` with role `planner`, `staff`, or `zoning_admin`) from `TOWNLIGHT_ZONING_STAFF_TRUSTED_PROXY_CIDRS` (loopback by default). `parcels/lookup` and `questions/answer` stay reachable without login for the public page and use the sample dataset only; they open or write the configured `TOWNLIGHT_ZONING_PARCEL_RULE_DB_URL` database (creating or reading parcel, rule, and question-ledger tables, and recording resident answers in the question ledger) only for callers presenting trusted staff proxy headers. The staff shell page (`/townlight_zoning/staff`) and the staff API routes require trusted staff proxy headers. The public page needs `parcels/lookup` and `questions/answer`. If you use that page, add a rate limit at the gateway. Do not block them.

### Technical surface (unreleased `main`)

| Endpoint | Purpose |
| :--- | :--- |
| `GET /health` | Liveness probe (`status`, `service`, `version`, `townlight_core_version`); exempt from the public rate limit and OFF switch |
| `GET /robots.txt` | Crawler rules with `Content-Signal` matching active policy and `Allow` before `Disallow`; `/townlight_zoning` is allowed by default without an explicit `Allow` prefix that would overlap `/townlight_zoning/staff` |
| `GET /llms.txt` | Plain-Markdown overview, public routes, operator controls, and human-only gates |
| `GET /api/v1/public/openapi.json` | Filtered OpenAPI 3.1 schema containing only the public GET routes (`/health`, `/`, `/townlight_zoning`) |
| `POST /api/v1/agent/mcp` | JSON-RPC 2.0 MCP endpoint (tool `zoning_health`) for scoped `Authorization: Bearer tl_agent_...` tokens when delegated access is enabled |
| `/api/v1/agent/policy`, `/api/v1/agent/tokens`, `/api/v1/agent/audit` | Operator controls; require trusted staff proxy headers (`X-Townlight-Zoning-Principal` and `X-Townlight-Zoning-Role` with role `planner`, `staff`, or `zoning_admin`) from `TOWNLIGHT_ZONING_STAFF_TRUSTED_PROXY_CIDRS` (loopback by default) |

- Policy environment variables use the `TOWNLIGHT_ZONING_` prefix (`TOWNLIGHT_ZONING_PUBLIC_AGENTS_ENABLED`, `TOWNLIGHT_ZONING_AI_TRAINING_ALLOWED`, `TOWNLIGHT_ZONING_DELEGATED_AGENTS_ENABLED`, and the rate-limit environment variable documented in `docs/AGENT-API.md`). Invalid on/off values fail closed. An invalid rate limit uses 60.
- The Agent Access sidecar resolves to `TOWNLIGHT_ZONING_AGENT_ACCESS_PATH`, `TOWNLIGHT_PROFILE_ROOT/agent-access/townlight-zoning.json`, a per-process temporary file when `TOWNLIGHT_ZONING_TESTING=1`, `%LOCALAPPDATA%\CivicSuite\agent-access\townlight-zoning.json` on Windows, or `~/.local/state/townlight/agent-access/townlight-zoning.json` on Linux/macOS.
- The excluded lookup, question, and staff routes (`POST /api/v1/townlight_zoning/parcels/lookup`, `POST /api/v1/townlight_zoning/rules/use`, `POST /api/v1/townlight_zoning/rules/dimensional`, `POST /api/v1/townlight_zoning/standards/process-explanation`, `POST /api/v1/townlight_zoning/questions/answer`, `GET /townlight_zoning/staff`, and `/api/v1/townlight_zoning/staff/*`) are excluded from the public OpenAPI schema, the public routes list in `/llms.txt`, `/robots.txt` allow rules, the public-agent OFF switch, and the public rate limit.
- Full API details are in [docs/AGENT-API.md](docs/AGENT-API.md).

### Architecture

```mermaid
flowchart LR
    Client[Browser, human visitor, or agent] --> Discovery[Discovery: robots.txt, llms.txt, public OpenAPI]
    Client --> Public[Public routes: /, /townlight_zoning, planner-review/classify]
    Client --> Lookup[Lookup and question routes: parcels, rules, standards, questions]
    Client --> Staff[Staff shell and staff APIs]
    Client --> Operator[Operator controls: /api/v1/agent/policy, tokens, audit]
    Client --> MCP[Delegated MCP: POST /api/v1/agent/mcp]
    Discovery --> Policy[Public policy gate and shared rate limiter]
    Public --> Policy
    Policy --> Core[Townlight Core 1.3.0.dev7 agent_ready runtime]
    Lookup --> HumanGate[Human-only gate: blocks delegated agent tokens]
    Staff --> HumanGate
    Operator --> StaffProxy[Trusted staff proxy headers]
    Operator --> HumanGate
    MCP --> Store[AgentAccessStore sidecar: townlight-zoning.json]
```

The Windows 1.13.0.3 MSI (Level 1) ships the deterministic FastAPI module without the discovery, policy, or delegated-agent endpoints. These endpoints are in the standalone Zoning app, not in the installed desktop app.

## Discretionary processes and staff review

### Explain the cited process

In the existing Zoning workspace, complete **Variance, conditional use or nonconformity question**. Supply the applicable process **Code section**, **zone code**, optional comma-separated **standard to cite**, and optional **observed condition**, for example `front_setback=8 feet`. Select **Explain the cited process**. Choose actual imported public authority; the synthetic values below require matching synthetic sources to return supported guidance.

The mounted API is `POST /desktop/v1/zoning/standards/process-explanation` under the normal authenticated staff session. Its equivalent request body is:

``` json
{"question":"Explain the synthetic variance process","process_section":"18.20.050","zone_code":"SYN-R","rule_types":["front_setback"],"observed":{"front_setback":"8 feet"}}
```

Read process citations and each cited standard independently. The output can explain a verified process while reporting unavailable standards or review flags. A difference between an observation and a cited standard is an informational flag; it is not a variance finding, approval, nonconformity determination or substitute for planner review. If no relevant authority is available, obtain the source or leave the item unavailable. Do not attach an unrelated citation to a proposed requirement.

### Keep parcel import and inspection in the right order

Check the complete JSON envelope, original hashes and EPSG:4326 geometry before submitting **Import parcel dataset**. That control sends the import directly; it does not open a separate preview/commit screen. Inspect the returned validation/provenance and saved dataset. The browser refuses bundle files larger than 20 MiB; valid geometry and metadata remain subject to server validation. Correct the source bundle after a refusal and retain earlier evidence rather than forcing SQL changes.

### Use the existing specialist review contracts

The standalone Zoning application’s review/analytics/report routes are documented source capabilities, not extra native desktop screens. In a deployment where its actual staff authentication is already configured:

- Create an ambiguity review with `zone_code`, `question` and `reason` at `/api/v1/townlight_zoning/staff/ambiguity-reviews`. Read its returned ID and list state. Update that ID with `status`, optional `assigned_to` and `resolution`; use `open`, `in_review`, `resolved` or `closed`. Resolving or closing requires a nonempty `resolution`.
- Retain a flagged answer at `/api/v1/townlight_zoning/staff/flagged-answers` with the original question/answer, zone, flag reason and source citations. Use `/{review_id}/improve` with `improved_answer` and `improvement_notes`. Preserve the original and improvement attribution; a correction does not rewrite the imported Code source.
- Read `/api/v1/townlight_zoning/staff/questions/analytics` with the desired `high_volume_threshold` to identify repeated questions and uncertain answers. Analytics counts are review aids, not jurisdictional conclusions.
- Create `/api/v1/townlight_zoning/staff/reports/outline` with a title and actual selected `question_ids`/`queue_item_ids`. Review the resulting outline and citations before incorporating it in a staff report. It is not a filed report or a meeting decision.

A synthetic ambiguity request is:

``` json
{"zone_code":"SYN-R","question":"Which retained setback rule applies?","reason":"Synthetic overlay ambiguity requires planner review"}
```

Do not send invented staff-role headers or assume these standalone paths exist at the installed desktop origin. The native workspace’s supported review/history/snapshot controls continue to use its fixed authenticated bridge. Use the technical supplement to distinguish the two surfaces.

Source contracts: the shared runtime zoning bridge, the Zoning service, the imported rule/source models and desktop Zoning view.

## Technical specifications

### Runtime and storage

The 1.9.1.1 physical Station camera and microphone test applies only to that historical release. Current Windows 1.13.0.3 acceptance is documented in the release summary. Its native shell uses **Rust 2021, Tauri 2 and Microsoft WebView2**; browser assets are JavaScript built with **Vite 8.4.2**. This describes the native desktop frontend; Station has a separate React operator, specified below or in its product manual. Canonical business workflows use bundled **CPython 3.13.5, FastAPI, Pydantic, SQLAlchemy and Alembic**, with **PostgreSQL 17 / PostGIS** and managed original files. Bundled dependency versions are recorded with the release evidence. Package minimum Python requirements can differ from the bundled executable; the metadata reference preserves both. No stack rewrite is implied by the beta label.

The native transport is fixed to loopback `127.0.0.1:15480`; PostgreSQL uses the configured local runtime port (default `15432`). Optional local model service defaults to `127.0.0.1:15434`. Those are deployment defaults, not internet endpoints. The runtime has health, module and readiness endpoints; readiness is stronger than process existence. The task queue is the existing local Core task infrastructure, not an assertion that a separate Redis service is required for this desktop composition.

The default native profile is `%LOCALAPPDATA%\CivicSuite`; the historical directory name remains part of compatibility. Do not rename it to Townlight. A configured `TOWNLIGHT_PROFILE_ROOT` must be absolute. Local configuration and secrets live under that profile; protected managed files and database state must be backed up coherently. Source/runtime identity is distinct from a product’s display label.

### Data and consistency

GeoJSON import datasets; parcels and zone/overlay context; cited rules; questions and answers; review events; selected Meetings history; immutable snapshots.

Versioned saves use expected prior revision identifiers where defined. Reopen and reconcile on conflict. Exact exports and handoffs use source IDs, current visibility, revision and SHA256. Review belongs to the saved revision and does not transfer silently to edited text. Database changes use the owning product’s migrations; a request or readiness check is not an authorization to mutate schema.

### Capacity and platform statements

This beta has synthetic single-profile workflow evidence. It does not have a published benchmark for concurrent staff capacity, minimum RAM/CPU, large-source limits or a field SLA. Do not turn a developer machine’s specification into a supported minimum. The release download lists the exact MSI size; allow additional disk for extracted runtime, database, originals, exports, media and backups. Select equipment/storage after sizing those actual workloads.

The exact [runtime payload lock](https://townlight.github.io/reference/runtime-payload-lock.json) records pinned files, sizes and hashes. The [component metadata](https://townlight.github.io/reference/component-metadata.json) records shipped dependency declarations. These references are more precise than a manually copied dependency list. Third-party and historical license notices must accompany their matching payloads.

## Configuration and administration

### Native deployment configuration

Use Setup, Settings and System Health for supported staff operation. Administrators provision folders, backup storage, named accounts and the city profile. Select the profile labeled **Townlight Inspections candidate** (it installs all 23 modules) for the bounded desktop composition, including Access and Notice. Station remains a separate service boundary. Do not use a standalone product’s demo server as a substitute for the installed workspace.

Technical deployments use `TOWNLIGHT_PRODUCT_PROFILE`, `TOWNLIGHT_PROFILE_ROOT`, `DATABASE_URL`, `TOWNLIGHT_RUNTIME_PORT`, `PORTAL_MODE` and the runtime-managed secret files. Treat database URLs and native session proofs as secrets. The installed native domain runtime explicitly refuses non-loopback binding. `PORTAL_MODE=private` is the accepted posture; changing it does not by itself commission an internet portal, authentication provider or reverse proxy.

The isolated documentation exporter sets a fictional profile and unusable synthetic database origin only to read schemas; those values are not deployment configuration. Keep deployment values in the intended process/account scope. An already-running process does not automatically inherit later environment edits.

## API and integration examples

### Native command example

The following JavaScript belongs in the existing trusted Townlight frontend/development environment with `invoke` imported from `@tauri-apps/api/core`. It is not a command for an arbitrary web page or an instruction for nontechnical staff. IDs must come from records created in an isolated synthetic exercise.

``` javascript
import { invoke } from '@tauri-apps/api/core';
const result = await invoke('zoning_domain_request', {request: {operation: 'history', id: questionId}});
console.log(result);
```

### Trusted local HTTP example

An administrator/developer can inspect an already-configured isolated runtime from a trusted local process. This PowerShell example reads the signed-in synthetic profile’s existing proof into memory; it does not create a user, seed a session, reveal the proof in output or bypass a permission check. Do not use real city data in development examples. A read response does not prove approval or publication.

``` powershell
$profilePath = Join-Path $env:LOCALAPPDATA 'CivicSuite'
$sessionPath = Join-Path $profilePath 'config\local-session.json'
$session = Get-Content -LiteralPath $sessionPath -Raw | ConvertFrom-Json
$headers = @{ 'X-Townlight-Session' = $session.session_hash }
Invoke-RestMethod -Uri 'http://127.0.0.1:15480/desktop/v1/zoning/workspace' -Headers $headers
Remove-Variable session, headers
```

### Complete synthetic source bundle

The [synthetic Zoning bundle](https://townlight.github.io/reference/examples/synthetic-geo-bundle.json) is the retained fixture used by the beta staff exercise. It includes the complete supported source envelope rather than a shortened pseudo-payload. Keep its fictional source labels. For Planning, wrap it as `{"bundle": BUNDLE, "expected_previous_revision": null}`; for Permitting use `{"bundle": BUNDLE, "expected_revision": null}`. Code and Zoning take their own complete import envelopes. Replace null with the current expected revision when revising an existing source, as the applicable schema requires. These are import examples, not legal authority or permission to load them into a live city profile.

### A synthetic write with subsequent readback

This example demonstrates the existing Meetings HTTP contract in an isolated exercise. It is intentionally fictional. It does not start a service. Its authentication setup is included so it can be run independently under the signed-in synthetic account. If a write times out, inspect current records before repeating it.

``` powershell
$profilePath = Join-Path $env:LOCALAPPDATA 'CivicSuite'
$sessionPath = Join-Path $profilePath 'config/local-session.json'
$session = Get-Content -LiteralPath $sessionPath -Raw | ConvertFrom-Json
$headers = @{ 'X-Townlight-Session' = $session.session_hash }
$body = @{
  title = 'Synthetic documentation exercise'
  scheduled_start = '2026-11-05T18:00:00-07:00'
  location = 'Synthetic room'
  meeting_type = 'regular'
} | ConvertTo-Json
$meeting = Invoke-RestMethod -Method Post `
  -Uri 'http://127.0.0.1:15480/desktop/v1/meetings/meetings' `
  -Headers $headers -ContentType 'application/json' -Body $body
Invoke-RestMethod `
  -Uri ('http://127.0.0.1:15480/desktop/v1/meetings/meetings/' + $meeting.id) `
  -Headers $headers
Remove-Variable session, headers
```

This write requires Meetings to be enabled and the signed-in staff role to permit it. It is a cross-suite integration example; for this product’s request models, use the complete technical reference below.

### Complete technical contract

Read the [Zoning API reference](https://townlight.github.io/api/zoning.html) for every documented operation, request field, constraint, response declaration and source supplement. Download the [OpenAPI JSON](https://townlight.github.io/api/zoning-openapi.json) for tools. For Station this is the suite-side schema only; its separate service contract is documented in the API supplement. The [reference directory](https://townlight.github.io/reference/index.html) includes configuration/source inventories, dependency declarations, native command contracts, MCP signatures and candidate evidence.

## MCP and automation boundary

No direct product MCP server is exposed by the accepted Townlight desktop or Station boundary. Do not configure an invented `townlight mcp` command or assume an AI client has staff permissions. The integration surfaces for this beta are native IPC, the documented HTTP APIs, source bundle imports, exact exports and the existing Station CLI.

The bundled transcription code includes a **optional transcription adapter** as a separate source capability. It offers job-based `transcribe_media`, `get_transcript`, `list_jobs`, `get_job_status` and `export_transcript`, and additional tools declared in that adapter. It uses stdio first and optional Streamable HTTP, with the MCP SDK as an optional extra. It is not automatically launched, authenticated as Townlight staff or accepted as a Townlight product MCP deployment. This documentation does not add such a service.

For a transcription client already provisioned separately, an illustrative tool call is:

``` json
{"name":"get_job_status","arguments":{"job_id":"synthetic-existing-job-id"}}
```

Use a job ID returned by that transcription service. This example does not create a Townlight record or bypass its review/Records handoff. The exact optional adapter tool signatures are supplied in the [MCP source reference](https://townlight.github.io/reference/mcp.html). This optional transcription adapter does not turn Station meeting capture into live speech recognition.

## Security and permissions

Use your own named account and save before leaving a screen. A saved draft is durable; unsaved form text may not be. If a write has an unknown result, reopen its record before repeating it.

Read source jurisdiction, dates, citation, version and visibility. A copied source hash identifies exact bytes, not their legal applicability. If a source changes or permission is removed, resolve the source problem rather than substituting stale cached content.

Keep originals and derivatives separate. Review the intended audience before export. A public summary excludes private fields only through the applicable copy contract and your review. A renamed private packet is still private content.

Drafting, review, approval, attachment, export, fulfillment and publication are separate operations. A Townlight workpaper does not itself adopt law, issue a permit, impose a fine or release a records response. The responsible staff member records the applicable decision.

The native session is validated and mapped to a persisted SQL identity. An editable actor/reviewer label is not authentication. Product/module permissions and source visibility apply at the server boundary. Revoked/unavailable authority fails closed for new Station operations; a previous permission result is not a perpetual authorization.

Use protected local folders, account permissions and credential storage. Never include the native session file, database passwords, provider keys or unredacted support bundles in a public issue or generated public documentation. A local public view is not automatically a secured internet deployment. Keep network exposure and real equipment acceptance specific to the chosen beta site.

## Backup recovery and maintenance

Save work and use Core’s canonical **Backup Now** before maintenance. That operation stops writers. Preserve the coherent profile/database/document backup and its receipt, then use **Start** to resume. A source export is not a full backup.

Use **Restore Latest Backup** through the supported controls. If the result says **Restore needs service start**, use **Start**, then **Check**, and reopen a known record. Do not repeat restore merely because services need to start. The [Windows 1.6.0.1 Beta 1 fresh-install acceptance](https://github.com/townlight/townlight/releases/tag/townlight-beta-1) verified that a fulfilled request survived restore and a post-backup marker did not.

Keep Station’s dedicated database and media evidence together in its own backup. Core’s native-profile backup must not be assumed to include an external Station data directory. Stop writers during a coordinated backup. Preserve failed media attempts and logs.

On failure, record the time, selected composition, component/installer versions and exact message. Check System Health for stopped, starting, ready or failed dependencies. Use the existing Retry control after readiness; do not create duplicate business records to refresh a stale view. Share only a redacted diagnostic bundle. Preserve secrets, original evidence, recovery material and unrelated installations.

## Troubleshooting

| Symptom | Likely meaning | Next action |
|----|----|----|
| Workspace absent | Wrong product composition or unavailable canonical runtime. | Check selected composition; activate through Prepare Records; wait for readiness. |
| Cannot sign in / 401 | Missing or expired named account session. | Sign in normally; reopen a Station launch ticket if applicable. |
| Permission denied / 403 | Account, module, source or browser-origin permission. | Ask the authorized administrator to inspect the intended permission; do not invent role headers. |
| Save conflict / 409 | The saved revision, expected source hash or lifecycle changed. | Keep edits, reopen current state and reconcile deliberately. |
| Invalid input / 422 | Required field, format, geometry, source envelope or state is invalid. | Read the field detail and correct the input/source; preserve originals. |
| Service unavailable / 503 | Database, schema, connected source or configuration unavailable. | Inspect System Health and the named dependency. Preserve work; retry only after readiness. |
| Export refused | Missing exact review, approval, audience or source authorization. | Read the refusal and complete the owning product’s explicit decision. |
| Restore needs service start | The snapshot was restored but services have not resumed. | Use Start, then Check and verify a saved record; do not blindly repeat restore. |

## Verified workflows and limits

### Earlier release: Windows 1.6.0.1 Beta 1

The table lists selected synthetic workflows recorded in the original [Windows 1.6.0.1 Beta 1](https://github.com/townlight/townlight/releases/tag/townlight-beta-1) Sandbox run. Station’s later delivery had [separate Windows 1.6.0.1 acceptance](https://github.com/townlight/townlight/releases/tag/townlight-beta-1-station-delivery). The [Windows 1.8.0.1 acceptance summary](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.8.0.1/ACCEPTANCE-Windows-1.8.0.1.md) recorded the workflows and upgrade path exercised on the previous 1.8.0.1 MSI.

| Product | Recorded result | Precisely exercised |
|----|----|----|
| Zoning | PASS | GeoJSON/PostGIS import, cited dimensional rule, parcel answer, staff review/history/snapshot and native workspace. |

The Windows 1.8.0.1 acceptance covered the tested installation paths and selected synthetic workflows, including Boards & Commissions, Contracts, and Procurement. Earlier results applied to their original builds. City field acceptance, physical equipment and network commissioning, Station automatic provisioning, and comprehensive UI and role coverage were outside the 1.8.0.1 checks.

## Terms of service and license

### Scope and status

These terms describe the Townlight Beta 1 software and this documentation package. This public Windows beta is for evaluation. No uptime commitment, support response time, indemnity, data-processing agreement or paid service is created by these documents. A separate signed agreement, if any, governs services it actually provides.

### Software license and rights

Current Townlight-owned distributions identified in this release use **Apache-2.0** for the source code and **CC BY 4.0** for this documentation. The full license texts are supplied with this documentation and with the source companion. The licenses govern rights to run, copy, modify and convey the covered material; these operational terms do not add restrictions to those rights. Historical grants and dependency licenses retain their own terms. CivicCast remains a separate product and is not relicensed by this documentation work.

When conveying covered software, keep the license text and copyright notices the Apache License, Version 2.0 requires, and provide the corresponding source and installation/build information required by the license. The companion archive identifies the source for this release; a link to a different public branch is not a substitute for the matching source. Read the supplied license for the complete conditions. See the [Apache License, Version 2.0 text](https://www.apache.org/licenses/LICENSE-2.0.txt).

### Data ownership and access

Importing a document does not transfer its ownership or grant permission to publish it. The operating organization controls its accounts, access decisions, lawful source use, retention and review/release policy. Keep resident information, credentials, private notes and restricted evidence in their authorized locations. Documentation examples contain fictional data. No real city account, credential or record is required to exercise these examples in an isolated test environment.

### Local operation and external processors

The accepted beta workflow is local and uses named staff accounts. Station has separate storage and credentials. Configure backup destinations and optional model/network providers deliberately. A configured external provider may receive submitted prompts, images or audio according to that configuration and provider’s terms; this documentation does not promise that every optional configuration is offline. An email outbox or local public view does not establish external delivery or an internet deployment. This static documentation site has no analytics, account collection or remote font dependency.

### Staff decisions and source applicability

Staff verify the jurisdiction, source currency, permissions, citations and proposed audience. Model output and generated guidance require review. No draft is automatically an official legal interpretation, zoning determination, permit approval, fee assessment, enforcement notice or records-release decision. Official permit fee authority remains with the adopted source and responsible organization; imported amounts do not become a new authoritative calculation.

### Beta operation and recovery

For an existing city, make and verify a backup, close Townlight, run the signed Windows 1.13.0.3 MSI, then reopen Townlight under the same Windows account and existing profile. Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data. See the [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

### Warranty and liability

The covered software’s warranty and liability conditions are those in sections 7 and 8 of the supplied Apache License, Version 2.0, and any applicable separate written undertaking. This documentation creates no additional warranty or limitation beyond those terms. Third-party software is subject to its retained license notices. Nothing here removes rights that applicable law makes nonwaivable.

### Support and incident reporting

Use the project’s existing SUPPORT and SECURITY guidance for its matching repository. Report reproducible behavior with the version, operation and redacted logs. Do not put credentials, resident records or unredacted evidence in a public issue. Coordinate sensitive reports through the channel designated in SECURITY. No new support address or service commitment is invented here.

### Ending a beta exercise and document changes

When an organization ends testing, it controls retention/export and removes access according to its policy. Uninstall may retain data; back up and inspect the selected removal options. Ending an exercise does not revoke rights already granted by the Apache License, Version 2.0, or by CC BY 4.0 for the documentation. Later software/documentation versions must identify their changed release and scope; historical receipts retain their original identities. These terms do not claim that a city has accepted a contract merely by reading a manual.

## Glossary

| Term | Meaning |
|----|----|
| Approval | An explicit authorized decision on the saved text/artifact. It is separate from saving or attachment. |
| Canonical record | The owning product’s retained identity and saved version, rather than an editable copied label. |
| Composition | The selected set of desktop modules; the profile labeled Townlight Inspections candidate (it installs all 23 modules) is the profile Windows 1.13.0.3 installs. |
| Corresponding source | The source/build material matching the delivered covered program, subject to its license. |
| Derivative / Records copy | A separately prepared document with its own intended audience and hash. |
| Hash / SHA256 | A fingerprint of exact bytes. It detects change; it does not establish legal authority. |
| Idempotency | Repeating the same identified request has the same intended effect; changing its payload can be refused. |
| IPC | The native desktop command boundary between its browser interface and Rust host. |
| MCP | Model Context Protocol; no direct Townlight product server is enabled by this beta. |
| Original | Retained source bytes. A reviewed derivative does not replace them. |
| Provenance | Source, version, date, actor and relationship information retained with evidence. |
| Revision | An immutable saved version. Later edits do not inherit an earlier review automatically. |
| Snapshot | A fixed audience-specific copy tied to a source/reviewed revision. |
| Station | Townlight’s separate media boundary using a pinned CivicCast-derived engine; standalone CivicCast remains separate. |

## Alphabetical subject index

- **Accounts and authentication** — [Security and permissions](https://townlight.github.io/manuals/zoning.html#security-and-permissions).
- **Licenses and source** — [Terms of service and license](https://townlight.github.io/manuals/zoning.html#terms-of-service-and-license).
- **API contracts** — [API and integration examples](https://townlight.github.io/manuals/zoning.html#api-and-integration-examples).
- **Architecture** — [Architecture](https://townlight.github.io/manuals/zoning.html#architecture).
- **Backup** — [Backup recovery and maintenance](https://townlight.github.io/manuals/zoning.html#backup-recovery-and-maintenance).
- **Beta version** — [Beta identity](https://townlight.github.io/manuals/zoning.html#beta-identity).
- **Configuration** — [Configuration and administration](https://townlight.github.io/manuals/zoning.html#configuration-and-administration).
- **Evidence and acceptance** — [Verified workflows and limits](https://townlight.github.io/manuals/zoning.html#verified-workflows-and-limits).
- **Fees and official decisions** — [Terms of service and license](https://townlight.github.io/manuals/zoning.html#terms-of-service-and-license).
- **First run** — [First run](https://townlight.github.io/manuals/zoning.html#first-run).
- **Handoffs and audience** — [Connected workflows](https://townlight.github.io/manuals/zoning.html#connected-workflows).
- **MCP** — [MCP and automation boundary](https://townlight.github.io/manuals/zoning.html#mcp-and-automation-boundary).
- **Originals and provenance** — [Security and permissions](https://townlight.github.io/manuals/zoning.html#security-and-permissions).
- **Recovery** — [Backup recovery and maintenance](https://townlight.github.io/manuals/zoning.html#backup-recovery-and-maintenance).
- **Staff procedures** — [Daily workflow](https://townlight.github.io/manuals/zoning.html#daily-workflow).
- **Station configuration** — [Configuration and administration](https://townlight.github.io/manuals/zoning.html#configuration-and-administration).
- **Technical stack** — [Technical specifications](https://townlight.github.io/manuals/zoning.html#technical-specifications).
- **Troubleshooting** — [Troubleshooting](https://townlight.github.io/manuals/zoning.html#troubleshooting).

### Operating subject links

- **Discretionary processes and staff review** — [Discretionary processes and staff review](https://townlight.github.io/manuals/zoning.html#discretionary-processes-and-staff-review).
- **Explain the cited process** — [Explain the cited process](https://townlight.github.io/manuals/zoning.html#explain-the-cited-process).
- **Keep parcel import and inspection in the right order** — [Keep parcel import and inspection in the right order](https://townlight.github.io/manuals/zoning.html#keep-parcel-import-and-inspection-in-the-right-order).
- **Use the existing specialist review contracts** — [Use the existing specialist review contracts](https://townlight.github.io/manuals/zoning.html#use-the-existing-specialist-review-contracts).

## Source and document control

This edition is authored from the immutable corresponding-source companion, the generated installed-domain schema and the retained workflow receipts. The current software versions and signed artifacts are unchanged.

### Workflow subject index

- **Ask a parcel question** — [Daily workflow, step 4](https://townlight.github.io/manuals/zoning.html#workflow-4).

- **Create a snapshot** — [Daily workflow, step 6](https://townlight.github.io/manuals/zoning.html#workflow-6).

- **Import and inspect** — [Daily workflow, step 2](https://townlight.github.io/manuals/zoning.html#workflow-2).

- **Prepare parcel data** — [Daily workflow, step 1](https://townlight.github.io/manuals/zoning.html#workflow-1).

- **Record review and context** — [Daily workflow, step 5](https://townlight.github.io/manuals/zoning.html#workflow-5).

- **Register cited rules** — [Daily workflow, step 3](https://townlight.github.io/manuals/zoning.html#workflow-3).

- **Use it downstream** — [Daily workflow, step 7](https://townlight.github.io/manuals/zoning.html#workflow-7).

- [Source inventory and file hashes](https://townlight.github.io/reference/source-inventory.json)

- [All component metadata](https://townlight.github.io/reference/component-metadata.json)

- [Installed domain OpenAPI](https://townlight.github.io/reference/desktop-domain-openapi.json)

- [Workflow matrix](https://townlight.github.io/reference/workflow-matrix.json)

- [Full Apache-2.0 text](https://townlight.github.io/reference/APACHE-2.0.txt)


## Source package installation

Use locally built wheels from the exact component sources in the corresponding-source companion and verify their hashes. Do not relabel historical release assets. **Developer and package-maintainer check only.** Installing these Python packages from locally built wheels is a developer/package check;
the signed Windows MSI and its installed acceptance remain separate.

In a new Windows virtual environment, replace the example wheel-directory path
with your locally built wheel directory from the matching pinned source and verify its SHA256 manifest:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$wheelDir = (Resolve-Path '<built-wheel-directory>').Path
python -m pip install (Join-Path $wheelDir 'townlight_core-1.3.0.dev7-py3-none-any.whl')
python -m pip install (Join-Path $wheelDir 'townlight_zoning-0.2.3-py3-none-any.whl')
python -c "import townlight_zoning; from importlib.metadata import version; print(version('townlight-zoning'))"
```

Expected principal import: `townlight_zoning`; expected distribution version:
`0.2.3`. For standalone component workflow testing, use a fresh empty database and profile. These component commands do not perform a Windows MSI upgrade. See First run for the supported Windows upgrade. This source package installation pins Townlight Core 1.3.0.dev7; the signed Windows 1.13.0.3 MSI ships Townlight Core 1.3.0.dev4.

## License and responsible use

Current owned code is Apache-2.0 and this documentation is CC BY 4.0. Preserve the full license texts, matching corresponding source, dependency notices and historical grants. Terms of use do not remove license rights. Source imports do not confer permission to publish third-party material. Review all automatic drafts and use the separate owning-product decision before official action. CivicCast remains independent.

## Earlier documentation

Earlier editions are kept for historical reference. They describe their original software and license grants. Use the current manual for Townlight for Windows 1.13.0.3.
