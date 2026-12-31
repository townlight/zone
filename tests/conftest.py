"""Test isolation for Townlight Zoning Agent-Ready tests."""

import os
import tempfile
from pathlib import Path

import pytest

for _var in (
    "TOWNLIGHT_PROFILE_ROOT",
    "TOWNLIGHT_ZONING_PARCEL_RULE_DB_URL",
    "TOWNLIGHT_ZONING_PUBLIC_AGENTS_ENABLED",
    "TOWNLIGHT_ZONING_AI_TRAINING_ALLOWED",
    "TOWNLIGHT_ZONING_DELEGATED_AGENTS_ENABLED",
    "TOWNLIGHT_ZONING_AGENT_RATE_LIMIT_PER_MINUTE",
    "TOWNLIGHT_ZONING_STAFF_TRUSTED_PROXY_CIDRS",
    "TOWNLIGHT_ZONING_STAFF_AUTH_PROVIDER",
    "TOWNLIGHT_ZONING_STAFF_PRINCIPAL_HEADER",
    "TOWNLIGHT_ZONING_STAFF_ROLES_HEADER",
):
    os.environ.pop(_var, None)
os.environ["TOWNLIGHT_ZONING_AGENT_ACCESS_PATH"] = str(
    Path(tempfile.gettempdir())
    / "townlight-agent-access"
    / f"townlight-zoning-test-{os.getpid()}.json"
)
os.environ["TOWNLIGHT_ZONING_TESTING"] = "1"

import townlight_zoning.main as main_module  # noqa: E402


@pytest.fixture(autouse=True)
def _reset_agent_ready_state():
    limiter = getattr(main_module.app.state, "public_rate_limiter", None)
    if limiter is not None:
        limiter.reset()
    main_module._reset_configured_repositories()
    main_module._parcel_rule_db_url = None
    yield
    if limiter is not None:
        limiter.reset()
    main_module._reset_configured_repositories()
    main_module._parcel_rule_db_url = None
