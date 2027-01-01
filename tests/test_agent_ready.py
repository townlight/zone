"""Agent-Ready Standard v1.0 regression tests for Townlight Zoning."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any
from urllib import robotparser

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from townlight_core import __version__ as CORE_VERSION
from townlight_core.agent_ready import load_policy_from_env

import townlight_zoning.main as main_module
from townlight_zoning import __version__
from townlight_zoning.agent_ready import (
    _DENIED_PREFIXES,
    ENV_PREFIX,
    PUBLIC_ROUTES,
    mount_zoning_agent_ready,
    require_agent_operator,
    resolve_agent_access_path,
)
from townlight_zoning.main import app

REPO_ROOT = Path(__file__).resolve().parents[1]
STAFF_HEADERS = {
    "X-Townlight-Zoning-Principal": "planner@example.gov",
    "X-Townlight-Zoning-Role": "staff",
}
PUBLIC_POST_ROUTES = {
    "/api/v1/townlight_zoning/planner-review/classify": {
        "question": "Can I build an ADU?",
    },
}
PUBLIC_GET_ROUTES = (
    "/health",
    "/",
    "/townlight_zoning",
)
EXCLUDED_ROUTES = (
    ("POST", "/api/v1/townlight_zoning/parcels/lookup", {"parcel_number": "100-200-300"}),
    ("POST", "/api/v1/townlight_zoning/rules/use", {"zone_code": "R-2", "use": "adu"}),
    (
        "POST",
        "/api/v1/townlight_zoning/rules/dimensional",
        {"zone_code": "R-2", "rule_type": "front_setback"},
    ),
    (
        "POST",
        "/api/v1/townlight_zoning/standards/process-explanation",
        {"question": "Variance question about my side setback", "zone_code": "R-2"},
    ),
    (
        "POST",
        "/api/v1/townlight_zoning/questions/answer",
        {"zone_code": "R-2", "question": "Can I build an ADU?"},
    ),
    ("GET", "/townlight_zoning/staff", None),
    ("GET", "/api/v1/townlight_zoning/staff/precedents/historic-adu", None),
    (
        "POST",
        "/api/v1/townlight_zoning/staff/questions/answer",
        {"zone_code": "R-2", "question": "What is the front setback?"},
    ),
)


@pytest.fixture(autouse=True)
def _reset_agent_policy() -> Any:
    store = app.state.agent_access_store
    store.update_policy(
        public_agents_enabled=True,
        ai_training_allowed=False,
        delegated_agents_enabled=False,
        rate_limit_per_minute=60,
    )
    yield
    store.update_policy(
        public_agents_enabled=True,
        ai_training_allowed=False,
        delegated_agents_enabled=False,
        rate_limit_per_minute=60,
    )


def _client(ip: str = "198.51.100.20") -> TestClient:
    return TestClient(app, client=(ip, 50000))


def _operator_client() -> TestClient:
    return TestClient(app, client=("127.0.0.1", 50000))


def test_discovery_endpoints_and_public_openapi() -> None:
    client = _client("198.51.100.21")
    health = client.get("/health")
    assert health.status_code == 200
    payload = health.json()
    assert payload["status"] == "ok"
    assert payload["service"] == "townlight_zoning"
    assert payload["version"] == __version__
    assert payload["townlight_core_version"] == CORE_VERSION
    root = client.get("/")
    assert root.status_code == 200
    assert "Townlight Zoning v0.2.3 provides" in root.json()["message"]

    robots = client.get("/robots.txt")
    assert robots.status_code == 200
    robots_text = robots.text
    assert "# ForkCommons Agent-Ready Standard v1.0" in robots_text
    assert "Content-Signal: search=yes, ai-input=yes, ai-train=no" in robots_text
    assert robots_text.index("Allow:") < robots_text.index("Disallow:")
    assert "Allow: /api/v1/townlight_zoning/planner-review/classify" in robots_text

    parser = robotparser.RobotFileParser()
    parser.parse(robots_text.splitlines())
    for allowed in (
        "/health",
        "/llms.txt",
        "/townlight_zoning",
        "/api/v1/public/openapi.json",
        "/api/v1/townlight_zoning/planner-review/classify",
    ):
        assert parser.can_fetch("*", allowed), allowed
    for denied in (
        "/api/v1/townlight_zoning/parcels/lookup",
        "/api/v1/townlight_zoning/rules/use",
        "/api/v1/townlight_zoning/rules/dimensional",
        "/api/v1/townlight_zoning/standards/process-explanation",
        "/api/v1/townlight_zoning/questions/answer",
        "/api/v1/townlight_zoning/staff/questions/answer",
        "/townlight_zoning/staff",
        "/api/v1/agent/mcp",
        "/openapi.json",
        "/docs",
        "/redoc",
    ):
        assert not parser.can_fetch("*", denied), denied

    llms = client.get("/llms.txt")
    assert llms.status_code == 200
    assert "Townlight Zoning" in llms.text
    assert __version__ in llms.text
    for route in PUBLIC_ROUTES:
        assert route in llms.text, route
    for route in PUBLIC_POST_ROUTES:
        assert f"- POST `{route}`\n" in llms.text, route
        assert f"- `{route}`\n" not in llms.text, route
    assert "operator controls are API-only on unreleased `main`, dedicated UI/CLI pending" in llms.text
    assert "X-Townlight-Zoning-Principal" in llms.text
    assert "TOWNLIGHT_ZONING_STAFF_TRUSTED_PROXY_CIDRS" in llms.text
    assert "## Operator Control Surface Status" in llms.text
    assert "Turning public agent access off also returns 403" in llms.text
    assert "Staff workflow routes" in llms.text
    assert "are blocked for agent Bearer tokens and require trusted staff proxy headers" in llms.text
    assert "Deterministic lookup and question routes" in llms.text
    assert "are blocked for agent Bearer tokens. `rules/use`, `rules/dimensional`, and `standards/process-explanation` require trusted staff proxy headers" in llms.text
    assert "`parcels/lookup` and `questions/answer` stay reachable without login for the public page and use the sample dataset only" in llms.text
    assert "only for callers presenting trusted staff proxy headers." in llms.text
    assert "The public page needs `parcels/lookup` and `questions/answer`." in llms.text
    assert "If you use that page, add a rate limit at the gateway. Do not block them." in llms.text
    assert "keep their own access rules" in llms.text
    assert (
        "API docs (`/openapi.json`, `/docs`, `/redoc`, `/docs/oauth2-redirect`) are "
        "blocked for agent Bearer tokens." in llms.text
    )
    assert "https://github.com/townlight/zone/blob/main/docs/AGENT-API.md" in llms.text
    assert llms.text == (REPO_ROOT / "docs" / "llms.txt").read_text(encoding="utf-8")
    for denied in (
        "/api/v1/townlight_zoning/parcels/lookup",
        "/api/v1/townlight_zoning/questions/answer",
        "/api/v1/townlight_zoning/staff",
    ):
        assert f"- `{denied}`\n" not in llms.text, denied

    public_openapi = client.get("/api/v1/public/openapi.json")
    assert public_openapi.status_code == 200
    schema = public_openapi.json()
    assert set(schema["paths"]) == set(PUBLIC_GET_ROUTES)
    assert "securitySchemes" not in schema.get("components", {})
    for item in schema["paths"].values():
        for operation in item.values():
            assert "security" not in operation
    for private_path in (
        "/api/v1/townlight_zoning/parcels/lookup",
        "/api/v1/townlight_zoning/rules/use",
        "/api/v1/townlight_zoning/rules/dimensional",
        "/api/v1/townlight_zoning/standards/process-explanation",
        "/api/v1/townlight_zoning/questions/answer",
        "/api/v1/townlight_zoning/staff/questions/answer",
        "/townlight_zoning/staff",
        "/api/v1/agent/policy",
        "/api/v1/agent/tokens",
        "/api/v1/agent/audit",
        "/api/v1/agent/mcp",
    ):
        assert private_path not in schema["paths"], private_path
    for post_only_public in PUBLIC_POST_ROUTES:
        assert post_only_public not in schema["paths"], post_only_public
    for prefix in (
        "/api/v1/townlight_zoning/parcels",
        "/api/v1/townlight_zoning/rules",
        "/api/v1/townlight_zoning/standards",
        "/api/v1/townlight_zoning/questions",
        "/api/v1/townlight_zoning/staff",
        "/townlight_zoning/staff",
    ):
        assert prefix in _DENIED_PREFIXES, prefix


def test_install_manifest_and_agent_api_doc_present() -> None:
    manifest = json.loads((REPO_ROOT / "install-manifest.json").read_text(encoding="utf-8"))
    assert manifest["schema_version"] == "1.0"
    assert manifest["product"] == "Townlight Zoning"
    assert manifest["version"] == "1.13.0.3"
    assert manifest["license"] == "Apache-2.0"
    assert manifest["homepage"] == "https://townlight.org/products/zoning/"
    assert manifest["repository"] == "https://github.com/townlight/zone"
    assert manifest["agent_readiness_level"] == 1
    assert manifest["unreleased_main_level"] == 3
    assert manifest["health_endpoints"] == ["/health"]
    assert manifest["public_endpoints"]["api_base"] == "/api/v1/townlight_zoning"
    assert manifest["public_endpoints"]["mcp_agent"] == "/api/v1/agent/mcp"
    assert len(manifest["human_only_gates"]) == 4
    platform = manifest["platforms"][0]
    assert platform["os"] == "windows"
    assert platform["install_kind"] == "msi"
    assert "Townlight-Windows-x64-1.13.0.3.msi" in platform["download_url"]
    assert "SHA256SUMS-Windows-1.13.0.3.txt" in platform["checksums_url"]

    agent_api = (REPO_ROOT / "docs" / "AGENT-API.md").read_text(encoding="utf-8")
    assert "ForkCommons Agent-Ready Standard v1.0" in agent_api
    assert "zoning_health" in agent_api
    assert "TOWNLIGHT_ZONING_STAFF_TRUSTED_PROXY_CIDRS" in agent_api
    assert "TOWNLIGHT_ZONING_PARCEL_RULE_DB_URL" in agent_api
    assert "stay reachable without login for the public page" in agent_api
    assert "require trusted staff proxy headers" in agent_api


def test_public_agents_off_switch_blocks_shared_public_routes() -> None:
    operator_client = _operator_client()
    off = operator_client.put(
        "/api/v1/agent/policy",
        headers=STAFF_HEADERS,
        json={"public_agents_enabled": False},
    )
    assert off.status_code == 200

    client = _client("198.51.100.22")
    for path in ("/", "/townlight_zoning", "/llms.txt", "/api/v1/public/openapi.json"):
        response = client.get(path)
        assert response.status_code == 403, (path, response.text)
        assert response.json()["error"]["code"] == "public_agents_disabled"
    for path, payload in PUBLIC_POST_ROUTES.items():
        response = client.post(path, json=payload)
        assert response.status_code == 403, (path, response.text)
        assert response.json()["error"]["code"] == "public_agents_disabled"

    assert client.get("/health").status_code == 200
    assert client.get("/robots.txt").status_code == 200

    # Excluded lookup and question routes stay reachable for the public page while public agents are off.
    lookup = client.post(
        "/api/v1/townlight_zoning/parcels/lookup",
        json={"parcel_number": "100-200-300"},
    )
    assert lookup.status_code == 200, lookup.text
    question = client.post(
        "/api/v1/townlight_zoning/questions/answer",
        json={"zone_code": "R-2", "question": "Can I build an ADU?"},
    )
    assert question.status_code == 200, question.text
    # The staff shell page requires trusted staff proxy headers from an approved proxy.
    staff_page = client.get("/townlight_zoning/staff")
    assert staff_page.status_code == 403, staff_page.text
    assert "approved proxy" in staff_page.json()["detail"]["message"]
    assert operator_client.get("/townlight_zoning/staff", headers=STAFF_HEADERS).status_code == 200


def test_public_rate_limit_shared_bucket_and_exemptions() -> None:
    operator_client = _operator_client()
    policy = operator_client.put(
        "/api/v1/agent/policy",
        headers=STAFF_HEADERS,
        json={"rate_limit_per_minute": 1},
    )
    assert policy.status_code == 200
    app.state.public_rate_limiter.reset()

    client = _client("198.51.100.28")
    first = client.get("/")
    assert first.status_code == 200, first.text
    for path in ("/llms.txt", "/api/v1/public/openapi.json", "/townlight_zoning"):
        limited = client.get(path)
        assert limited.status_code == 429, (path, limited.text)
        assert int(limited.headers["retry-after"]) >= 1
        assert limited.json()["error"]["code"] == "public_rate_limited"
    limited_post = client.post(
        "/api/v1/townlight_zoning/planner-review/classify",
        json=PUBLIC_POST_ROUTES["/api/v1/townlight_zoning/planner-review/classify"],
    )
    assert limited_post.status_code == 429, limited_post.text
    assert int(limited_post.headers["retry-after"]) >= 1
    assert limited_post.json()["error"]["code"] == "public_rate_limited"

    assert client.get("/health").status_code == 200
    assert client.get("/robots.txt").status_code == 200
    lookup = client.post(
        "/api/v1/townlight_zoning/parcels/lookup",
        json={"parcel_number": "100-200-300"},
    )
    assert lookup.status_code == 200, lookup.text

    other = _client("198.51.100.29")
    assert other.get("/").status_code == 200
    other_limited = other.get("/")
    assert other_limited.status_code == 429
    assert other_limited.json()["error"]["code"] == "public_rate_limited"


def test_delegated_mcp_lifecycle_audit_and_revocation() -> None:
    operator_client = _operator_client()
    minted = operator_client.post(
        "/api/v1/agent/tokens",
        headers=STAFF_HEADERS,
        json={"name": "zoning-test-agent", "scopes": ["read"]},
    )
    assert minted.status_code == 201, minted.text
    token = minted.json()["bearer_token"]
    token_id = minted.json()["token"]["id"]
    agent_headers = {"Authorization": f"Bearer {token}"}
    agent_client = _client("198.51.100.24")

    disabled = agent_client.post(
        "/api/v1/agent/mcp",
        headers=agent_headers,
        json={"jsonrpc": "2.0", "id": 1, "method": "tools/list"},
    )
    assert disabled.status_code == 403
    assert disabled.json()["error"]["code"] == "delegated_agents_disabled"

    enabled = operator_client.put(
        "/api/v1/agent/policy",
        headers=STAFF_HEADERS,
        json={"delegated_agents_enabled": True},
    )
    assert enabled.status_code == 200

    init = agent_client.post(
        "/api/v1/agent/mcp",
        headers=agent_headers,
        json={"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
    )
    assert init.status_code == 200, init.text
    assert init.json()["result"]["serverInfo"]["name"] == "Townlight Zoning"

    notified = agent_client.post(
        "/api/v1/agent/mcp",
        headers=agent_headers,
        json={"jsonrpc": "2.0", "method": "notifications/initialized"},
    )
    assert notified.status_code == 202

    tools = agent_client.post(
        "/api/v1/agent/mcp",
        headers=agent_headers,
        json={"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
    )
    assert tools.status_code == 200, tools.text
    assert {tool["name"] for tool in tools.json()["result"]["tools"]} == {"zoning_health"}

    call_health = agent_client.post(
        "/api/v1/agent/mcp",
        headers=agent_headers,
        json={
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {"name": "zoning_health", "arguments": {}},
        },
    )
    assert call_health.status_code == 200, call_health.text
    health_payload = json.loads(call_health.json()["result"]["content"][0]["text"])
    assert health_payload["status"] == "ok"
    assert health_payload["service"] == "townlight_zoning"
    assert health_payload["version"] == __version__
    assert health_payload["townlight_core_version"] == CORE_VERSION

    for _ in range(5):
        ping = agent_client.post(
            "/api/v1/agent/mcp",
            headers=agent_headers,
            json={"jsonrpc": "2.0", "id": 5, "method": "ping"},
        )
        assert ping.status_code == 200

    audit = operator_client.get("/api/v1/agent/audit", headers=STAFF_HEADERS)
    assert audit.status_code == 200
    audit_payload = audit.json()
    assert audit_payload["ping_count"] >= 5
    entries = audit_payload["entries"]
    assert any(entry["path_or_tool"] == "mcp:tool:zoning_health" for entry in entries)
    for entry in entries:
        assert {
            "token_id",
            "token_name",
            "method",
            "path_or_tool",
            "outcome",
            "status_code",
        } <= set(entry)

    tokens = operator_client.get("/api/v1/agent/tokens", headers=STAFF_HEADERS)
    assert tokens.status_code == 200
    assert token not in tokens.text

    revoked = operator_client.delete(
        f"/api/v1/agent/tokens/{token_id}",
        headers=STAFF_HEADERS,
    )
    assert revoked.status_code == 200
    after_revoke = agent_client.post(
        "/api/v1/agent/mcp",
        headers=agent_headers,
        json={"jsonrpc": "2.0", "id": 6, "method": "tools/list"},
    )
    assert after_revoke.status_code == 401
    assert after_revoke.json()["error"]["code"] == "agent_token_revoked"


def test_openapi_denied_prefixes_guard_blocks_excluded_routes_under_wider_allowlist() -> None:
    from townlight_core.agent_ready.openapi import build_public_openapi

    from townlight_zoning.agent_ready import _OPENAPI_DENIED_PREFIXES

    probe = FastAPI()
    denied_paths = (
        "/api/v1/townlight_zoning/parcels/lookup",
        "/api/v1/townlight_zoning/rules/use",
        "/api/v1/townlight_zoning/rules/dimensional",
        "/api/v1/townlight_zoning/standards/process-explanation",
        "/api/v1/townlight_zoning/questions/answer",
        "/api/v1/townlight_zoning/staff/questions/answer",
        "/townlight_zoning/staff",
    )
    for path in denied_paths:
        probe.add_api_route(path, lambda: {"ok": True}, methods=["GET"])

    unprotected = build_public_openapi(
        probe,
        allowed_exact=PUBLIC_ROUTES,
        allowed_prefixes=("/townlight_zoning", "/api/v1/townlight_zoning"),
        denied_prefixes=(),
    )
    assert set(unprotected["paths"]) == set(denied_paths)

    protected = build_public_openapi(
        probe,
        allowed_exact=PUBLIC_ROUTES,
        allowed_prefixes=("/townlight_zoning", "/api/v1/townlight_zoning"),
        denied_prefixes=_OPENAPI_DENIED_PREFIXES,
    )
    assert protected["paths"] == {}
    for path in denied_paths:
        assert path not in protected["paths"], path


def test_human_only_gate_blocks_agent_tokens_on_excluded_and_control_routes() -> None:
    operator_client = _operator_client()
    minted = operator_client.post(
        "/api/v1/agent/tokens",
        headers=STAFF_HEADERS,
        json={"name": "human-gate-agent", "scopes": ["read"]},
    )
    assert minted.status_code == 201
    agent_headers = {"Authorization": f"Bearer {minted.json()['bearer_token']}"}
    agent_client = _client("198.51.100.25")

    for method, path, payload in (
        *EXCLUDED_ROUTES,
        ("GET", "/api/v1/agent/policy", None),
        ("PUT", "/api/v1/agent/policy", {}),
        ("GET", "/api/v1/agent/tokens", None),
        ("POST", "/api/v1/agent/tokens", {"name": "x", "scopes": ["read"]}),
        ("DELETE", "/api/v1/agent/tokens/tok-001", None),
        ("GET", "/api/v1/agent/audit", None),
        ("GET", "/openapi.json", None),
        ("GET", "/docs", None),
        ("GET", "/redoc", None),
        ("GET", "/docs/oauth2-redirect", None),
    ):
        response = agent_client.request(method, path, headers=agent_headers, json=payload)
        assert response.status_code == 403, f"{method} {path} returned {response.status_code}"
        assert response.json()["detail"] == "This operation requires a human operator session."

    for path in (
        "/health",
        "/robots.txt",
        "/llms.txt",
        "/api/v1/public/openapi.json",
        "/",
        "/townlight_zoning",
    ):
        assert agent_client.get(path, headers=agent_headers).status_code == 200, path
    for path, payload in PUBLIC_POST_ROUTES.items():
        response = agent_client.post(path, headers=agent_headers, json=payload)
        assert response.status_code == 200, f"{path} returned {response.status_code}: {response.text}"


def test_lookup_routes_human_only_and_public_compute_stateless_with_database_configured(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    db_path = tmp_path / "zoning-agent-ready.db"
    db_url = f"sqlite+pysqlite:///{db_path.as_posix()}"
    monkeypatch.setenv("TOWNLIGHT_ZONING_PARCEL_RULE_DB_URL", db_url)
    main_module._reset_configured_repositories()
    main_module._parcel_rule_db_url = None
    try:
        operator_client = _operator_client()
        minted = operator_client.post(
            "/api/v1/agent/tokens",
            headers=STAFF_HEADERS,
            json={"name": "persistence-gate-agent", "scopes": ["read"]},
        )
        assert minted.status_code == 201, minted.text
        agent_headers = {"Authorization": f"Bearer {minted.json()['bearer_token']}"}
        agent_client = _client("198.51.100.27")

        for method, path, payload in EXCLUDED_ROUTES:
            blocked = agent_client.request(method, path, headers=agent_headers, json=payload)
            assert blocked.status_code == 403, path
            assert blocked.json()["detail"] == "This operation requires a human operator session."

        for path, payload in PUBLIC_POST_ROUTES.items():
            public_response = agent_client.post(path, headers=agent_headers, json=payload)
            assert public_response.status_code == 200, f"{path}: {public_response.text}"
        for path in ("/", "/townlight_zoning", "/llms.txt", "/api/v1/public/openapi.json"):
            assert agent_client.get(path, headers=agent_headers).status_code == 200, path
        assert not db_path.exists(), "Public routes must not open or create the configured database."

        # Unauthenticated lookup and question routes stay reachable for the public page
        # but use the sample dataset only and never open or write the configured database.
        lookup = agent_client.post(
            "/api/v1/townlight_zoning/parcels/lookup",
            json={"parcel_number": "100-200-300"},
        )
        assert lookup.status_code == 200, lookup.text
        assert lookup.json()["source"].startswith("Sample fixture")
        assert not db_path.exists(), "Unauthenticated lookup must not open the configured database."

        question = agent_client.post(
            "/api/v1/townlight_zoning/questions/answer",
            json={"zone_code": "R-2", "question": "Can I build an ADU?"},
        )
        assert question.status_code == 200, question.text
        assert question.json()["ledger_record_id"] is None
        assert not db_path.exists(), "Unauthenticated Q&A must not open the configured database."

        # Authenticated staff lookup opens/seeds the configured database.
        staff_lookup = operator_client.post(
            "/api/v1/townlight_zoning/parcels/lookup",
            headers=STAFF_HEADERS,
            json={"parcel_number": "100-200-300"},
        )
        assert staff_lookup.status_code == 200, staff_lookup.text
        assert db_path.exists()

        # Authenticated staff question answers record a ledger entry when the database is configured.
        staff_question = operator_client.post(
            "/api/v1/townlight_zoning/questions/answer",
            headers=STAFF_HEADERS,
            json={"zone_code": "R-2", "question": "Can I build an ADU?"},
        )
        assert staff_question.status_code == 200, staff_question.text
        assert staff_question.json()["ledger_record_id"] is not None
    finally:
        main_module._reset_configured_repositories()
        main_module._parcel_rule_db_url = None


def test_staff_lookup_routes_and_staff_page_require_trusted_staff_headers() -> None:
    operator_client = _operator_client()
    untrusted_client = _client("203.0.113.11")

    routes = (
        ("POST", "/api/v1/townlight_zoning/rules/use", {"zone_code": "R-2", "use": "adu"}),
        (
            "POST",
            "/api/v1/townlight_zoning/rules/dimensional",
            {"zone_code": "R-2", "rule_type": "front_setback"},
        ),
        (
            "POST",
            "/api/v1/townlight_zoning/standards/process-explanation",
            {"question": "Variance question about my side setback", "zone_code": "R-2"},
        ),
        ("GET", "/townlight_zoning/staff", None),
    )
    for method, path, payload in routes:
        missing = operator_client.request(method, path, json=payload)
        assert missing.status_code == 401, (path, missing.status_code, missing.text)
        spoofed = untrusted_client.request(method, path, headers=STAFF_HEADERS, json=payload)
        assert spoofed.status_code == 403, (path, spoofed.status_code, spoofed.text)
        assert "approved proxy" in spoofed.json()["detail"]["message"]
        allowed = operator_client.request(method, path, headers=STAFF_HEADERS, json=payload)
        assert allowed.status_code == 200, (path, allowed.status_code, allowed.text)


def test_process_source_returns_none_without_townlight_code(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import builtins

    real_import = builtins.__import__

    def fake_import(name: str, *args: Any, **kwargs: Any) -> Any:
        if name == "townlight_code" or name.startswith("townlight_code."):
            raise ImportError("townlight_code is not installed")
        return real_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", fake_import)
    assert main_module._process_source("18.20.050") is None


def test_operator_auth_requires_trusted_staff_proxy_headers() -> None:
    client = _operator_client()
    missing = client.get("/api/v1/agent/policy")
    assert missing.status_code == 401
    assert "X-Townlight-Zoning-Principal" in missing.json()["detail"]["fix"]

    wrong_role = client.get(
        "/api/v1/agent/policy",
        headers={
            "X-Townlight-Zoning-Principal": "resident@example.gov",
            "X-Townlight-Zoning-Role": "resident",
        },
    )
    assert wrong_role.status_code == 403
    assert wrong_role.json()["detail"]["required_roles"] == [
        "planner",
        "staff",
        "zoning_admin",
    ]

    untrusted = TestClient(app, client=("203.0.113.10", 50000))
    spoofed = untrusted.get("/api/v1/agent/policy", headers=STAFF_HEADERS)
    assert spoofed.status_code == 403
    assert "approved proxy" in spoofed.json()["detail"]["message"]

    allowed = client.get("/api/v1/agent/policy", headers=STAFF_HEADERS)
    assert allowed.status_code == 200
    assert allowed.json()["public_agents_enabled"] is True

    agent_token_headers = {"Authorization": "Bearer tl_agent_not-a-real-token"}
    agent_policy = client.get("/api/v1/agent/policy", headers=agent_token_headers)
    assert agent_policy.status_code == 403
    assert agent_policy.json()["detail"] == "This operation requires a human operator session."

    app.dependency_overrides[require_agent_operator] = lambda: "override-operator"
    try:
        overridden = client.get("/api/v1/agent/policy")
        assert overridden.status_code == 200
    finally:
        app.dependency_overrides.pop(require_agent_operator, None)


def test_env_policy_typo_fails_closed_and_sidecar_precedence(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    policy = load_policy_from_env("TOWNLIGHT_ZONING")
    assert policy.public_agents_enabled is True
    assert policy.ai_training_allowed is False
    assert policy.delegated_agents_enabled is False
    assert policy.rate_limit_per_minute == 60

    monkeypatch.setenv("TOWNLIGHT_ZONING_PUBLIC_AGENTS_ENABLED", "tru")
    typo_policy = load_policy_from_env("TOWNLIGHT_ZONING")
    assert typo_policy.public_agents_enabled is False

    override = tmp_path / "override.json"
    profile_root = tmp_path / "profile"
    monkeypatch.setenv("TOWNLIGHT_ZONING_AGENT_ACCESS_PATH", str(override))
    monkeypatch.setenv("TOWNLIGHT_PROFILE_ROOT", str(profile_root))
    assert resolve_agent_access_path() == override

    monkeypatch.delenv("TOWNLIGHT_ZONING_AGENT_ACCESS_PATH")
    assert resolve_agent_access_path() == profile_root / "agent-access" / "townlight-zoning.json"

    monkeypatch.delenv("TOWNLIGHT_PROFILE_ROOT")
    monkeypatch.setenv("TOWNLIGHT_ZONING_TESTING", "1")
    testing_path = resolve_agent_access_path()
    assert testing_path.parent.name == "townlight-agent-access"
    assert testing_path.name.startswith("townlight-zoning-")

    monkeypatch.delenv("TOWNLIGHT_ZONING_TESTING")
    monkeypatch.delenv("LOCALAPPDATA", raising=False)
    assert resolve_agent_access_path().name == "townlight-zoning.json"


def test_mount_uses_townlight_zoning_env_prefix_for_default_policy(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    assert ENV_PREFIX == "TOWNLIGHT_ZONING"
    monkeypatch.setenv("TOWNLIGHT_ZONING_AGENT_ACCESS_PATH", str(tmp_path / "agent-access.json"))
    monkeypatch.setenv("TOWNLIGHT_ZONING_PUBLIC_AGENTS_ENABLED", "false")
    monkeypatch.setenv("TOWNLIGHT_ZONING_AI_TRAINING_ALLOWED", "true")
    monkeypatch.setenv("TOWNLIGHT_ZONING_DELEGATED_AGENTS_ENABLED", "true")
    monkeypatch.setenv("TOWNLIGHT_ZONING_AGENT_RATE_LIMIT_PER_MINUTE", "17")

    fresh_app = FastAPI()
    store = mount_zoning_agent_ready(fresh_app)
    policy = store.policy()
    assert policy.public_agents_enabled is False
    assert policy.ai_training_allowed is True
    assert policy.delegated_agents_enabled is True
    assert policy.rate_limit_per_minute == 17

    other = load_policy_from_env("OTHER_MODULE")
    assert other.public_agents_enabled is True
    assert other.ai_training_allowed is False
    assert other.delegated_agents_enabled is False
    assert other.rate_limit_per_minute == 60


def test_root_path_prefix_enforces_public_policy_and_mcp() -> None:
    operator_client = _operator_client()
    minted = operator_client.post(
        "/api/v1/agent/tokens",
        headers=STAFF_HEADERS,
        json={"name": "root-path-agent", "scopes": ["read"]},
    )
    assert minted.status_code == 201, minted.text
    token = minted.json()["bearer_token"]
    enabled = operator_client.put(
        "/api/v1/agent/policy",
        headers=STAFF_HEADERS,
        json={"delegated_agents_enabled": True, "public_agents_enabled": False},
    )
    assert enabled.status_code == 200

    prefixed = TestClient(app, client=("198.51.100.30", 50000), root_path="/zoning")
    for path in ("/zoning/townlight_zoning", "/zoning/llms.txt"):
        off_page = prefixed.get(path)
        assert off_page.status_code == 403, (path, off_page.text)
        assert off_page.json()["error"]["code"] == "public_agents_disabled"
    off_post = prefixed.post(
        "/zoning/api/v1/townlight_zoning/planner-review/classify",
        json=PUBLIC_POST_ROUTES["/api/v1/townlight_zoning/planner-review/classify"],
    )
    assert off_post.status_code == 403, off_post.text
    assert off_post.json()["error"]["code"] == "public_agents_disabled"

    mcp = prefixed.post(
        "/zoning/api/v1/agent/mcp",
        headers={"Authorization": f"Bearer {token}"},
        json={"jsonrpc": "2.0", "id": 1, "method": "tools/list"},
    )
    assert mcp.status_code == 200, mcp.text
    assert {tool["name"] for tool in mcp.json()["result"]["tools"]} == {"zoning_health"}


def test_trusted_proxy_isolates_resident_public_rate_limit_buckets() -> None:
    from uvicorn.middleware.proxy_headers import ProxyHeadersMiddleware

    operator_client = _operator_client()
    policy = operator_client.put(
        "/api/v1/agent/policy",
        headers=STAFF_HEADERS,
        json={"rate_limit_per_minute": 1},
    )
    assert policy.status_code == 200

    proxied = ProxyHeadersMiddleware(app, trusted_hosts=["172.30.0.1"])
    gateway_client = TestClient(proxied, client=("172.30.0.1", 50000))
    resident_a = gateway_client.get(
        "/townlight_zoning",
        headers={"X-Forwarded-For": "203.0.113.10"},
    )
    assert resident_a.status_code == 200
    resident_b = gateway_client.get(
        "/townlight_zoning",
        headers={"X-Forwarded-For": "203.0.113.11"},
    )
    assert resident_b.status_code == 200
    resident_a_again = gateway_client.get(
        "/townlight_zoning",
        headers={"X-Forwarded-For": "203.0.113.10"},
    )
    assert resident_a_again.status_code == 429
    assert resident_a_again.json()["error"]["code"] == "public_rate_limited"

    untrusted = TestClient(proxied, client=("198.51.100.40", 50000))
    first = untrusted.get(
        "/townlight_zoning",
        headers={"X-Forwarded-For": "203.0.113.20"},
    )
    assert first.status_code == 200
    second = untrusted.get(
        "/townlight_zoning",
        headers={"X-Forwarded-For": "203.0.113.21"},
    )
    assert second.status_code == 429
    assert second.json()["error"]["code"] == "public_rate_limited"


def test_trailing_newline_path_cannot_bypass_public_policy_or_rate_limit() -> None:
    operator_client = _operator_client()
    off = operator_client.put(
        "/api/v1/agent/policy",
        headers=STAFF_HEADERS,
        json={"public_agents_enabled": False},
    )
    assert off.status_code == 200

    client = _client("198.51.100.41")
    for path in (
        "/townlight_zoning%0A",
        "/llms.txt%0A",
        "/api/v1/public/openapi.json%0A",
    ):
        response = client.get(path)
        assert response.status_code == 403, path
        assert response.json()["error"]["code"] == "public_agents_disabled"
    for path, payload in PUBLIC_POST_ROUTES.items():
        response = client.post(path + "%0A", json=payload)
        assert response.status_code == 403, path
        assert response.json()["error"]["code"] == "public_agents_disabled"

    enabled = operator_client.put(
        "/api/v1/agent/policy",
        headers=STAFF_HEADERS,
        json={"public_agents_enabled": True, "rate_limit_per_minute": 1},
    )
    assert enabled.status_code == 200
    app.state.public_rate_limiter.reset()

    limited_client = _client("198.51.100.42")
    first = limited_client.post(
        "/api/v1/townlight_zoning/planner-review/classify%0A",
        json=PUBLIC_POST_ROUTES["/api/v1/townlight_zoning/planner-review/classify"],
    )
    assert first.status_code in {200, 404}, first.text
    for _ in range(2):
        limited = limited_client.post(
            "/api/v1/townlight_zoning/planner-review/classify%0A",
            json=PUBLIC_POST_ROUTES["/api/v1/townlight_zoning/planner-review/classify"],
        )
        assert limited.status_code == 429, limited.text
        assert limited.json()["error"]["code"] == "public_rate_limited"

    other = _client("198.51.100.43")
    first_page = other.get("/townlight_zoning%0A")
    assert first_page.status_code in {200, 404}, first_page.text
    second_page = other.get("/townlight_zoning%0A")
    assert second_page.status_code == 429
    assert second_page.json()["error"]["code"] == "public_rate_limited"


def test_trailing_slash_root_path_enforces_public_policy_rate_limit_and_mcp() -> None:
    operator_client = _operator_client()
    minted = operator_client.post(
        "/api/v1/agent/tokens",
        headers=STAFF_HEADERS,
        json={"name": "trailing-slash-root-agent", "scopes": ["read"]},
    )
    assert minted.status_code == 201, minted.text
    token = minted.json()["bearer_token"]
    off = operator_client.put(
        "/api/v1/agent/policy",
        headers=STAFF_HEADERS,
        json={"delegated_agents_enabled": True, "public_agents_enabled": False},
    )
    assert off.status_code == 200

    prefixed = TestClient(app, client=("198.51.100.31", 50000), root_path="/zoning/")
    for path in (
        "/zoning//townlight_zoning",
        "/zoning//llms.txt",
        "/zoning//api/v1/public/openapi.json",
    ):
        response = prefixed.get(path)
        assert response.status_code == 403, (path, response.text)
        assert response.json()["error"]["code"] == "public_agents_disabled"
    for path, payload in PUBLIC_POST_ROUTES.items():
        response = prefixed.post("/zoning/" + path, json=payload)
        assert response.status_code == 403, (path, response.text)
        assert response.json()["error"]["code"] == "public_agents_disabled"

    mcp = prefixed.post(
        "/zoning//api/v1/agent/mcp",
        headers={"Authorization": f"Bearer {token}"},
        json={"jsonrpc": "2.0", "id": 1, "method": "tools/list"},
    )
    assert mcp.status_code == 200, mcp.text
    assert {tool["name"] for tool in mcp.json()["result"]["tools"]} == {"zoning_health"}

    enabled = operator_client.put(
        "/api/v1/agent/policy",
        headers=STAFF_HEADERS,
        json={"public_agents_enabled": True, "rate_limit_per_minute": 1},
    )
    assert enabled.status_code == 200
    app.state.public_rate_limiter.reset()
    limited = TestClient(app, client=("198.51.100.32", 50000), root_path="/zoning/")
    first = limited.post(
        "/zoning//api/v1/townlight_zoning/planner-review/classify",
        json=PUBLIC_POST_ROUTES["/api/v1/townlight_zoning/planner-review/classify"],
    )
    assert first.status_code != 429, first.text
    for _ in range(2):
        blocked = limited.post(
            "/zoning//api/v1/townlight_zoning/planner-review/classify",
            json=PUBLIC_POST_ROUTES["/api/v1/townlight_zoning/planner-review/classify"],
        )
        assert blocked.status_code == 429, blocked.text
        assert blocked.json()["error"]["code"] == "public_rate_limited"


class _UvicornRootPath:
    """Simulate uvicorn setting scope['path'] = root_path + request path."""

    def __init__(self, app: Any, root_path: str) -> None:
        self.app = app
        self.root_path = root_path

    async def __call__(self, scope: Any, receive: Any, send: Any) -> None:
        if scope["type"] == "http":
            scope = dict(scope)
            scope["root_path"] = self.root_path
            scope["path"] = self.root_path + scope["path"]
        await self.app(scope, receive, send)


def test_odd_root_path_values_enforce_public_policy_and_rate_limit() -> None:
    operator_client = _operator_client()
    off = operator_client.put(
        "/api/v1/agent/policy",
        headers=STAFF_HEADERS,
        json={"public_agents_enabled": False},
    )
    assert off.status_code == 200

    for index, root_path in enumerate(("zoning", "zoning/", "//zoning", "/a//b")):
        wrapped = _UvicornRootPath(app, root_path)
        client = TestClient(wrapped, client=(f"198.51.100.{60 + index}", 50000))
        for path in ("/", "/townlight_zoning"):
            response = client.get(path)
            assert response.status_code == 403, (root_path, path, response.text)
            assert response.json()["error"]["code"] == "public_agents_disabled"
        post_response = client.post(
            "/api/v1/townlight_zoning/planner-review/classify",
            json=PUBLIC_POST_ROUTES["/api/v1/townlight_zoning/planner-review/classify"],
        )
        assert post_response.status_code == 403, (root_path, post_response.text)
        assert post_response.json()["error"]["code"] == "public_agents_disabled"

    enabled = operator_client.put(
        "/api/v1/agent/policy",
        headers=STAFF_HEADERS,
        json={"public_agents_enabled": True, "rate_limit_per_minute": 1},
    )
    assert enabled.status_code == 200
    for index, root_path in enumerate(("zoning", "zoning/", "//zoning", "/a//b")):
        app.state.public_rate_limiter.reset()
        wrapped = _UvicornRootPath(app, root_path)
        client = TestClient(wrapped, client=(f"198.51.100.{70 + index}", 50000))
        first = client.get("/townlight_zoning")
        assert first.status_code == 200, (root_path, first.text)
        second = client.get("/townlight_zoning")
        assert second.status_code == 429, (root_path, second.text)
        assert second.json()["error"]["code"] == "public_rate_limited"


def test_agent_token_newline_paths_do_not_get_human_only_403() -> None:
    operator_client = _operator_client()
    minted = operator_client.post(
        "/api/v1/agent/tokens",
        headers=STAFF_HEADERS,
        json={"name": "newline-human-gate-agent", "scopes": ["read"]},
    )
    assert minted.status_code == 201, minted.text
    agent_headers = {"Authorization": f"Bearer {minted.json()['bearer_token']}"}
    agent_client = _client("198.51.100.37")

    page = agent_client.get("/townlight_zoning%0A", headers=agent_headers)
    assert page.status_code in {200, 404}, page.text
    health = agent_client.get("/health%0A", headers=agent_headers)
    assert health.status_code in {200, 404}, health.text
    public_post = agent_client.post(
        "/api/v1/townlight_zoning/planner-review/classify%0A",
        headers=agent_headers,
        json=PUBLIC_POST_ROUTES["/api/v1/townlight_zoning/planner-review/classify"],
    )
    assert public_post.status_code in {200, 404}, public_post.text

    for method, path, payload in (
        ("GET", "/townlight_zoning/staff%0A", None),
        ("GET", "/api/v1/townlight_zoning/staff/precedents/historic-adu%0A", None),
        (
            "POST",
            "/api/v1/townlight_zoning/questions/answer%0A",
            {"zone_code": "R-2", "question": "Can I build an ADU?"},
        ),
        ("POST", "/api/v1/townlight_zoning/parcels/lookup%0A", {"parcel_number": "100-200-300"}),
    ):
        blocked = agent_client.request(method, path, headers=agent_headers, json=payload)
        assert blocked.status_code == 403, (path, blocked.status_code, blocked.text)
        assert blocked.json()["detail"] == "This operation requires a human operator session."
