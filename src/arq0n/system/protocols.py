"""Structural protocols for substituting fakes in place of ARQ0NSystem."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, List, Optional, Protocol

if TYPE_CHECKING:
    from arq0n.core.config import ARQ0NConfig
    from arq0n.core.events import EventBus
    from arq0n.engine._stubs import InferenceEngine
    from arq0n.security.capabilities import CapabilityPolicy
    from arq0n.sessions.session import SessionStore
    from arq0n.tools._stubs import BaseTool
    from arq0n.tools.storage._stubs import MemoryBackend
    from arq0n.traces.collector import TraceCollector
    from arq0n.traces.store import TraceStore


class OrchestratorDeps(Protocol):
    """Minimum surface of ARQ0NSystem that QueryOrchestrator depends on.

    Tests can satisfy this with a lightweight class — no need to construct
    the full ARQ0NSystem dataclass or materialize every subsystem.
    """

    config: ARQ0NConfig
    bus: EventBus
    engine: InferenceEngine
    engine_key: str
    model: str
    agent_name: str
    tools: List[BaseTool]
    memory_backend: Optional[MemoryBackend]
    capability_policy: Optional[CapabilityPolicy]
    rate_limiter: Optional[Any]
    session_store: Optional[SessionStore]
    trace_store: Optional[TraceStore]
    trace_collector: Optional[TraceCollector]  # written by _run_agent

    # Optional attribute (getattr with default) — declared for type clarity.
    _skill_few_shot_examples: Any
