"""A bounded tool-using agent loop."""
from __future__ import annotations

import json
from typing import Any

from .models import ChatModel
from .tools import ToolRegistry


class Agent:
    def __init__(
        self,
        model: ChatModel,
        tools: ToolRegistry,
        system_prompt: str = "You are a careful assistant. Use tools when they help. Be concise and honest.",
        max_steps: int = 6,
    ) -> None:
        if max_steps < 1:
            raise ValueError("max_steps must be at least 1")
        self.model = model
        self.tools = tools
        self.system_prompt = system_prompt
        self.max_steps = max_steps

    def run(self, user_input: str) -> str:
        messages: list[dict[str, Any]] = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": user_input},
        ]
        for _ in range(self.max_steps):
            message = self.model.complete(messages, self.tools.schemas())
            tool_calls = message.get("tool_calls") or []
            if not tool_calls:
                return message.get("content") or ""
            messages.append(message)
            for call in tool_calls:
                function = call.get("function", {})
                result = self.tools.execute(function.get("name", ""), function.get("arguments", "{}"))
                messages.append({
                    "role": "tool",
                    "tool_call_id": call.get("id", ""),
                    "content": result,
                })
        return "Stopped: maximum tool steps reached. Please narrow the task or increase max_steps."
