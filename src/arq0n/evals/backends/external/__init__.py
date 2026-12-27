"""External-framework subprocess backends (Hermes Agent, OpenClaw)."""

from arq0n.evals.backends.external.hermes_agent import HermesBackend
from arq0n.evals.backends.external.openclaw import OpenClawBackend

__all__ = ["HermesBackend", "OpenClawBackend"]
