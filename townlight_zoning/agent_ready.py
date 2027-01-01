"""ForkCommons Agent-Ready Standard v1.0 wiring for Townlight Zoning."""

from __future__ import annotations

import os
import tempfile
import threading
import uuid
from pathlib import Path
from typing import Any

from fastapi import FastAPI, Request
from fastapi.routing import APIRoute, request_response
from starlette.concurrency import run_in_threadpool
from starlette.responses import JSONResponse, PlainTextResponse, Response
from starlette.routing import get_route_path
from townlight_core.agent_ready import (
    AgentAccessStore,
    HumanOnlyAccessError,
    SlidingWindowRateLimiter,
    assert_human_only_route,
    load_policy_from_env,
    mount_agent_ready,
)
from townlight_core.agent_ready.openapi import (
    DEFAULT_OPENAPI_EXACT,
    DEFAULT_PRIVATE_PREFIXES,
    DEFAULT_PUBLIC_PREFIXES,
    matches_public_path,
)

ENV_PREFIX = "TOWNLIGHT_ZONING"
AGENT_ROUTES_PREFIX = "/api/v1/agent"
PUBLIC_ROUTES = (
    "/health",
    "/",
    "/townlight_zoning",
    "/api/v1/townlight_zoning/planner-review/classify",
)
_PUBLIC_POST_ROUTES = ("/api/v1/townlight_zoning/planner-review/classify",)
_EXCLUDED_PREFIXES = (
    "/api/v1/townlight_zoning/parcels",
    "/api/v1/townlight_zoning/rules",
    "/api/v1/townlight_zoning/standards",
    "/api/v1/townlight_zoning/questions",
    "/api/v1/townlight_zoning/staff",
)
_OPENAPI_DENIED_PREFIXES = (*_EXCLUDED_PREFIXES, "/townlight_zoning/staff")
_DISCOVERY_EXACT_PATHS = frozenset(
    {
        "/",
        "/health",
        "/robots.txt",
        "/llms.txt",
        "/api/v1/public/openapi.json",
    }
)
_SELF_HANDLED_PATHS = frozenset({"/robots.txt", "/health"})
_RATE_LIMITED_DISCOVERY_PATHS = frozenset({"/llms.txt", "/api/v1/public/openapi.json"})
_ALLOWED_EXACT = tuple(dict.fromkeys([*DEFAULT_OPENAPI_EXACT, *PUBLIC_ROUTES]))
_ALLOWED_PREFIXES = tuple(dict.fromkeys(DEFAULT_PUBLIC_PREFIXES))
_DENIED_PREFIXES = tuple(
    dict.fromkeys([*DEFAULT_PRIVATE_PREFIXES, *_EXCLUDED_PREFIXES, "/townlight_zoning/staff"])
)
_LLMS_STATUS_SECTION = (
    "\n## Operator Control Surface Status\n"
    "- Agent Access policy, token, and audit controls are API-only on unreleased `main`; "
    "a dedicated Agent Access UI panel or CLI is pending. They require trusted staff proxy "
    "headers (`X-Townlight-Zoning-Principal` and `X-Townlight-Zoning-Role` with role "
    "`planner`, `staff`, or `zoning_admin`) from `TOWNLIGHT_ZONING_STAFF_TRUSTED_PROXY_CIDRS` "
    "(loopback by default).\n"
    "- Turning public agent access off also returns 403 `public_agents_disabled` on the shared "
    "public routes (`/`, `/townlight_zoning`, and the public zoning compute POST route "
    "`/api/v1/townlight_zoning/planner-review/classify`) for human visitors until it is turned "
    "back on; `/health` and `/robots.txt` remain available, and the excluded lookup, question, "
    "and staff routes keep their own access rules (staff proxy headers on the staff shell, "
    "staff APIs, and the rule/standards routes; sample-dataset lookup and question answers for "
    "the public page).\n"
    "- Public rate limiting uses one shared per-client bucket across discovery (`/llms.txt`, "
    "`/api/v1/public/openapi.json`) and the public routes (`/`, `/townlight_zoning`, and the "
    "public zoning compute POST route).\n"
)


def resolve_agent_access_path() -> Path:
    """Resolve the persistent AgentAccessStore sidecar path for Townlight Zoning."""
    override = os.environ.get("TOWNLIGHT_ZONING_AGENT_ACCESS_PATH", "").strip()
    if override:
        return Path(override).expanduser()
    profile_root = os.environ.get("TOWNLIGHT_PROFILE_ROOT", "").strip()
    if profile_root:
        return Path(profile_root).expanduser() / "agent-access" / "townlight-zoning.json"
    if os.environ.get("TOWNLIGHT_ZONING_TESTING", "").strip().lower() in {
        "1",
        "true",
        "yes",
        "on",
    }:
        return Path(tempfile.gettempdir()) / "townlight-agent-access" / (
            f"townlight-zoning-{os.getpid()}-{uuid.uuid4().hex[:8]}.json"
        )
    if os.name == "nt":
        local_app_data = os.environ.get("LOCALAPPDATA") or str(Path.home() / "AppData" / "Local")
        return Path(local_app_data) / "CivicSuite" / "agent-access" / "townlight-zoning.json"
    return (
        Path.home()
        / ".local"
        / "state"
        / "townlight"
        / "agent-access"
        / "townlight-zoning.json"
    )


def is_public_agent_read_path(path: str) -> bool:
    """Return True for discovery, public read-only, public compute, and core agent routes."""
    if path in _DISCOVERY_EXACT_PATHS:
        return True
    if path == AGENT_ROUTES_PREFIX or path.startswith(AGENT_ROUTES_PREFIX + "/"):
        return True
    return path in PUBLIC_ROUTES


def require_agent_operator(request: Request) -> str:
    """Operator dependency: trusted staff proxy headers with a planner/staff/admin role."""
    from townlight_zoning.main import _require_staff_access

    principal = _require_staff_access(request)
    return principal.subject or "zoning-staff"


def _zoning_health() -> dict[str, Any]:
    from townlight_core import __version__ as core_version

    from townlight_zoning import __version__

    return {
        "status": "ok",
        "service": "townlight_zoning",
        "version": __version__,
        "townlight_core_version": core_version,
    }


class _PublicRateLimiter:
    """Shared public sliding-window limiter with a test-only reset hook."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._limiter = SlidingWindowRateLimiter()

    def check(self, key: str, *, limit_per_minute: int) -> tuple[bool, int]:
        with self._lock:
            return self._limiter.check(key, limit_per_minute=limit_per_minute)

    def reset(self) -> None:
        with self._lock:
            self._limiter = SlidingWindowRateLimiter()


def _make_llms_wrapper(original: Any) -> Any:
    def _llms_with_status(request: Request) -> Response:
        response = original(request)
        if not isinstance(response, PlainTextResponse) or response.status_code != 200:
            return response
        text = response.body.decode("utf-8")
        text = text.replace(
            "host module supplies operator UI controls",
            "operator controls are API-only on unreleased `main`, dedicated UI/CLI pending",
        )
        text = text.replace(
            "- Operator controls (human operator session only): ",
            "- Operator controls (human operator session only; API-only on unreleased `main`, "
            "dedicated UI/CLI pending; requires trusted staff proxy headers "
            "`X-Townlight-Zoning-Principal` and `X-Townlight-Zoning-Role` with role `planner`, "
            "`staff`, or `zoning_admin` from `TOWNLIGHT_ZONING_STAFF_TRUSTED_PROXY_CIDRS`, "
            "loopback by default): ",
        )
        text = text.replace(
            "Municipal publication windows, policy changes, and token administration",
            "Policy changes and token administration",
        )
        text = text.replace(
            "- Policy changes and token administration require an authenticated human operator "
            "session and are blocked for agent Bearer tokens.",
            "- Policy changes and token administration require an authenticated human operator "
            "session and are blocked for agent Bearer tokens.\n"
            "- Staff workflow routes (`/townlight_zoning/staff` and "
            "`/api/v1/townlight_zoning/staff/*`) are blocked for agent Bearer tokens and require "
            "trusted staff proxy headers (`X-Townlight-Zoning-Principal` and "
            "`X-Townlight-Zoning-Role` with role `planner`, `staff`, or `zoning_admin`) from "
            "`TOWNLIGHT_ZONING_STAFF_TRUSTED_PROXY_CIDRS` (loopback by default).\n"
            "- Deterministic lookup and question routes (`POST /api/v1/townlight_zoning/parcels/"
            "lookup`, `POST /api/v1/townlight_zoning/rules/use`, `POST /api/v1/townlight_zoning/"
            "rules/dimensional`, `POST /api/v1/townlight_zoning/standards/process-explanation`, "
            "`POST /api/v1/townlight_zoning/questions/answer`) are blocked for agent Bearer "
            "tokens. `rules/use`, `rules/dimensional`, and `standards/process-explanation` "
            "require trusted staff proxy headers (`X-Townlight-Zoning-Principal` and "
            "`X-Townlight-Zoning-Role` with role `planner`, `staff`, or `zoning_admin`) from "
            "`TOWNLIGHT_ZONING_STAFF_TRUSTED_PROXY_CIDRS` (loopback by default). "
            "`parcels/lookup` and `questions/answer` stay reachable without login for the "
            "public page and use the sample dataset only; they open or write the configured "
            "`TOWNLIGHT_ZONING_PARCEL_RULE_DB_URL` database (creating or reading parcel, rule, "
            "and question-ledger tables, and recording resident answers in the question "
            "ledger) only for callers presenting trusted staff proxy headers. The public page "
            "needs `parcels/lookup` and `questions/answer`. If you use that page, add a rate "
            "limit at the gateway. Do not block them.\n"
            "- API docs (`/openapi.json`, `/docs`, `/redoc`, `/docs/oauth2-redirect`) are "
            "blocked for agent Bearer tokens.",
        )
        for route in _PUBLIC_POST_ROUTES:
            text = text.replace(f"- `{route}`\n", f"- POST `{route}`\n")
        if "## Operator Control Surface Status" not in text:
            status_block = _LLMS_STATUS_SECTION.lstrip("\n")
            if "## References" in text:
                text = text.replace("## References", status_block + "\n## References", 1)
            else:
                text = text.rstrip("\n") + "\n" + _LLMS_STATUS_SECTION
        if "- Agent API guide:" not in text:
            text = text.rstrip("\n") + (
                "\n- Agent API guide: https://github.com/townlight/zone/blob/main/docs/AGENT-API.md\n"
            )
        return PlainTextResponse(
            text,
            status_code=response.status_code,
            media_type=response.media_type,
        )

    _llms_with_status._townlight_zoning_llms_wrapped = True  # type: ignore[attr-defined]
    return _llms_with_status


def _wrap_llms_route(app: FastAPI) -> None:
    """Adjust core /llms.txt wording for Townlight Zoning's staff-proxy operator surface."""
    for route in app.router.routes:
        if not isinstance(route, APIRoute) or route.path != "/llms.txt":
            continue
        if "GET" not in route.methods:
            continue
        if getattr(route.endpoint, "_townlight_zoning_llms_wrapped", False):
            return
        wrapper = _make_llms_wrapper(route.endpoint)
        route.endpoint = wrapper
        route.dependant.call = wrapper
        route.app = request_response(route.get_route_handler())
        return


def _request_app_paths(request: Request) -> tuple[str, str]:
    """Return the router path and normalized public app path for a request."""
    route_path = get_route_path(request.scope)
    if is_public_agent_read_path(route_path):
        return route_path, route_path
    raw_path = route_path.removesuffix("\n")
    # Spare normalization guard: get_route_path already strips root_path; keep the
    # leading-slash normalization defensive for odd ASGI root_path values.
    app_path = "/" + raw_path.lstrip("/")
    return raw_path, app_path


def mount_zoning_agent_ready(app: FastAPI) -> AgentAccessStore:
    """Mount Level 0-3 Agent-Ready discovery, policy, MCP, and audit routes."""
    from townlight_zoning import __version__

    store = AgentAccessStore(
        resolve_agent_access_path(),
        valid_scopes=("read",),
        default_policy=load_policy_from_env(ENV_PREFIX),
    )
    app.state.agent_access_store = store
    public_limiter = _PublicRateLimiter()
    app.state.public_rate_limiter = public_limiter

    @app.middleware("http")
    async def _human_only_gate(request: Request, call_next: Any) -> Any:
        _raw_path, app_path = _request_app_paths(request)
        if not is_public_agent_read_path(app_path):
            try:
                assert_human_only_route(request)
            except HumanOnlyAccessError as exc:
                return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})
        return await call_next(request)

    @app.middleware("http")
    async def _public_policy_and_rate_limit(request: Request, call_next: Any) -> Any:
        raw_path, app_path = _request_app_paths(request)
        if not is_public_agent_read_path(app_path) or app_path in _SELF_HANDLED_PATHS:
            return await call_next(request)
        # Spare guard: is_public_agent_read_path above already restricts this
        # branch to public reads, and matches_public_path re-checks the exact set.
        enforce_policy = app_path in _RATE_LIMITED_DISCOVERY_PATHS or matches_public_path(
            raw_path,
            allowed_exact=_ALLOWED_EXACT,
            allowed_prefixes=_ALLOWED_PREFIXES,
            denied_prefixes=_DENIED_PREFIXES,
        )
        if not enforce_policy:
            return await call_next(request)
        policy = await run_in_threadpool(store.policy)
        if not policy.public_agents_enabled:
            return JSONResponse(
                status_code=403,
                content={
                    "error": {
                        "code": "public_agents_disabled",
                        "message": "Public agent access is disabled by the operator.",
                    }
                },
            )
        client_key = request.client.host if request.client and request.client.host else "unknown"
        allowed, retry_after = public_limiter.check(
            client_key,
            limit_per_minute=policy.rate_limit_per_minute,
        )
        if not allowed:
            return JSONResponse(
                status_code=429,
                content={
                    "error": {
                        "code": "public_rate_limited",
                        "message": "Too many public agent requests. Please slow down.",
                    }
                },
                headers={"Retry-After": str(retry_after)},
            )
        return await call_next(request)

    mount_agent_ready(
        app,
        product_name="Townlight Zoning",
        version=__version__,
        summary="Parcel-aware zoning and land-use Q&A for Townlight.",
        store=store,
        require_operator=require_agent_operator,
        public_routes=PUBLIC_ROUTES,
        # /townlight_zoning is allowed by default (no Disallow prefix matches);
        # omitting an explicit Allow avoids overlapping /townlight_zoning/staff
        # under first-match robots parsers.
        allow_robot_paths=(
            "/api/v1/public/",
            "/health",
            "/llms.txt",
            "/api/v1/townlight_zoning/planner-review/classify",
        ),
        disallow_robot_paths=(
            "/api/v1/agent/",
            "/api/v1/townlight_zoning/parcels",
            "/api/v1/townlight_zoning/rules",
            "/api/v1/townlight_zoning/standards",
            "/api/v1/townlight_zoning/questions",
            "/api/v1/townlight_zoning/staff",
            "/townlight_zoning/staff",
            "/openapi.json",
            "/docs",
            "/redoc",
        ),
        mcp_tools={
            "zoning_health": (
                "read",
                "Return Townlight Zoning health status and version.",
                _zoning_health,
            ),
        },
        enforce_public_policy=False,
        public_rate_limit=False,
        # Spare guard: _OPENAPI_DENIED_PREFIXES is also in _DENIED_PREFIXES above.
        openapi_denied_prefixes=_OPENAPI_DENIED_PREFIXES,
        docs_url="https://townlight.org/manuals/zoning.html",
        repository_url="https://github.com/townlight/zone",
    )
    _wrap_llms_route(app)
    return store
