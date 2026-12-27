"""Skill source resolvers — Hermes, OpenClaw, generic GitHub."""

from arq0n.skills.sources.base import ResolvedSkill, SourceResolver
from arq0n.skills.sources.github import GitHubResolver
from arq0n.skills.sources.hermes import HERMES_REPO_URL, HermesResolver
from arq0n.skills.sources.openclaw import OPENCLAW_REPO_URL, OpenClawResolver

__all__ = [
    "GitHubResolver",
    "HERMES_REPO_URL",
    "HermesResolver",
    "OPENCLAW_REPO_URL",
    "OpenClawResolver",
    "ResolvedSkill",
    "SourceResolver",
]
