"""Bundle dataclasses that group cohesive subsystems of ARQ0NSystem."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Optional

if TYPE_CHECKING:
    from arq0n.agents._stubs import BaseAgent
    from arq0n.agents.executor import AgentExecutor
    from arq0n.agents.manager import AgentManager
    from arq0n.agents.scheduler import AgentScheduler
    from arq0n.scheduler.scheduler import TaskScheduler
    from arq0n.scheduler.store import SchedulerStore
    from arq0n.security.audit import AuditLogger
    from arq0n.security.boundary import BoundaryGuard
    from arq0n.security.capabilities import CapabilityPolicy
    from arq0n.telemetry.gpu_monitor import GpuMonitor
    from arq0n.telemetry.store import TelemetryStore
    from arq0n.traces.collector import TraceCollector
    from arq0n.traces.store import TraceStore


@dataclass
class SecurityContext:
    """Security policy, audit, and boundary enforcement."""

    capability_policy: Optional[CapabilityPolicy] = None
    audit_logger: Optional[AuditLogger] = None
    boundary_guard: Optional[BoundaryGuard] = None
    rate_limiter: Optional[Any] = None


@dataclass
class Observability:
    """Telemetry, traces, and hardware monitoring."""

    telemetry_store: Optional[TelemetryStore] = None
    trace_store: Optional[TraceStore] = None
    trace_collector: Optional[TraceCollector] = None
    gpu_monitor: Optional[GpuMonitor] = None


@dataclass
class AgentRuntime:
    """Active agent and agent lifecycle managers."""

    agent: Optional[BaseAgent] = None
    agent_name: str = ""
    manager: Optional[AgentManager] = None
    scheduler: Optional[AgentScheduler] = None
    executor: Optional[AgentExecutor] = None


@dataclass
class Scheduling:
    """Task scheduler and its persistent store."""

    store: Optional[SchedulerStore] = None
    runner: Optional[TaskScheduler] = None
