from typing import Any

from jagi.core.memory import Memory


class DummyMemory(Memory):
    def __init__(self) -> None:
        self.storage: dict[str, Any] = {}

    def write(self, key: str, value: Any, metadata: dict[str, Any] | None = None) -> None:
        self.storage[key] = value

    def read(self, query: str, limit: int = 5) -> list[Any]:
        return [self.storage.get(query)] if query in self.storage else []

    def forget(self, key: str) -> bool:
        if key in self.storage:
            del self.storage[key]
            return True
        return False

    def consolidate(self) -> None:
        pass
