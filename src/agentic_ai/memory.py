"""A tiny in-memory conversation store (not persistent)."""
from collections import deque


class ConversationMemory:
    def __init__(self, max_messages: int = 20) -> None:
        if max_messages < 1:
            raise ValueError("max_messages must be positive")
        self._messages: deque[dict[str, str]] = deque(maxlen=max_messages)

    def add(self, role: str, content: str) -> None:
        if role not in {"user", "assistant"}:
            raise ValueError("Role must be user or assistant.")
        self._messages.append({"role": role, "content": content})

    def get(self) -> list[dict[str, str]]:
        return list(self._messages)

    def clear(self) -> None:
        self._messages.clear()
