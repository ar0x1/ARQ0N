"""Benchmarking framework for ARQ0N inference engines."""

from __future__ import annotations

from arq0n.bench._stubs import BaseBenchmark, BenchmarkResult, BenchmarkSuite
from arq0n.core.registry import BenchmarkRegistry


def ensure_registered() -> None:
    """Ensure all benchmark implementations are registered."""
    from arq0n.bench.energy import ensure_registered as _reg_energy
    from arq0n.bench.latency import ensure_registered as _reg_latency
    from arq0n.bench.throughput import ensure_registered as _reg_throughput

    _reg_latency()
    _reg_throughput()
    _reg_energy()


# Trigger registration on import
ensure_registered()

__all__ = [
    "BaseBenchmark",
    "BenchmarkRegistry",
    "BenchmarkResult",
    "BenchmarkSuite",
    "ensure_registered",
]
