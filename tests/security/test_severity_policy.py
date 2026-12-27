from __future__ import annotations


def test_severity_policy_block():
    from arq0n.security.severity_policy import SeverityPolicy
    from arq0n.security.types import ThreatLevel

    policy = SeverityPolicy()
    assert policy.action_for(ThreatLevel.CRITICAL) == "block"


def test_severity_policy_warn():
    from arq0n.security.severity_policy import SeverityPolicy
    from arq0n.security.types import ThreatLevel

    policy = SeverityPolicy()
    assert policy.action_for(ThreatLevel.HIGH) == "warn"


def test_severity_policy_sanitize():
    from arq0n.security.severity_policy import SeverityPolicy
    from arq0n.security.types import ThreatLevel

    policy = SeverityPolicy()
    assert policy.action_for(ThreatLevel.MEDIUM) == "sanitize"


def test_severity_policy_log():
    from arq0n.security.severity_policy import SeverityPolicy
    from arq0n.security.types import ThreatLevel

    policy = SeverityPolicy()
    assert policy.action_for(ThreatLevel.LOW) == "log"
