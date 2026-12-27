"""External anonymous usage analytics.

Sends anonymized events to PostHog so the ARQ0N team can measure
setup success, retention, feature usage, and churn — without ever
collecting chat content, prompts, file paths, emails, IPs, or hardware
identifiers.

Distinct from :mod:`arq0n.telemetry`, which stores local FLOPs and
energy metrics in a SQLite DB and never leaves the machine.

Disable: set ``[analytics] enabled = false`` in ``~/.arq0n/config.toml``.
"""

from arq0n.analytics.aggregator import SessionAggregator
from arq0n.analytics.bridge import EventBridge
from arq0n.analytics.client import AnalyticsClient
from arq0n.analytics.identity import (
    get_or_create_anon_id,
    is_analytics_enabled,
    reset_anon_id,
)
from arq0n.analytics.redaction import hash_id, redact

__all__ = [
    "AnalyticsClient",
    "EventBridge",
    "SessionAggregator",
    "get_or_create_anon_id",
    "is_analytics_enabled",
    "reset_anon_id",
    "redact",
    "hash_id",
]
