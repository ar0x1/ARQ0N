"""ARQ0NAgent — routes channel messages (Telegram) through the ARQ0N brain.

The brain adds Gmail (read + approval-gated send) and live data tools on top
of the OmniRoute cloud combo; see ``arq0n.server.arq0n_brain``.
"""

from __future__ import annotations

from typing import Any, Optional

from arq0n.agents._stubs import AgentContext, AgentResult, BaseAgent
from arq0n.core.registry import AgentRegistry


@AgentRegistry.register("arq0n")
class ARQ0NAgent(BaseAgent):
    agent_id = "arq0n"

    def run(
        self, input: str, context: Optional[AgentContext] = None, **kwargs: Any
    ) -> AgentResult:
        from arq0n.engine._openai_compat import messages_to_dicts
        from arq0n.server.arq0n_brain import reply

        self._emit_turn_start(input)
        messages = messages_to_dicts(self._build_messages(input, context))
        # ponytail: one draft slot for the channel; Telegram is locked to one chat.
        text, _ = reply("telegram", messages)
        from arq0n.engine.openai_compat_engines import OmniRouteEngine

        text = OmniRouteEngine._persona(text)  # name swapped in by the channel
        self._emit_turn_end(content_length=len(text))
        return AgentResult(content=text, turns=1)


__all__ = ["ARQ0NAgent"]
