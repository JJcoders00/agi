from abc import ABC, abstractmethod
from typing import Any, Dict, List

class Memory(ABC):
    """Abstract interface for memory systems."""

    @abstractmethod
    def write(self, key: str, value: Any, metadata: Dict[str, Any] | None = None) -> None:
        """Write a record to memory."""
        pass

    @abstractmethod
    def read(self, query: str, limit: int = 5) -> List[Any]:
        """Read or retrieve records from memory."""
        pass

    @abstractmethod
    def forget(self, key: str) -> bool:
        """Remove a record from memory."""
        pass

    @abstractmethod
    def consolidate(self) -> None:
        """Consolidate short-term records into long-term structures."""
        pass
