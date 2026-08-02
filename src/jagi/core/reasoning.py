from abc import ABC, abstractmethod
from typing import Any, Dict

class ReasoningEngine(ABC):
    """Abstract interface for reasoning and logic modules."""

    @abstractmethod
    def evaluate_state(self, state: Dict[str, Any]) -> Any:
        """Evaluate a state for logical consistency or value."""
        pass

    @abstractmethod
    def reflect(self, history: list[Any]) -> str:
        """Perform metacognitive reflection on a trajectory."""
        pass

    @abstractmethod
    def infer(self, premises: list[str]) -> str:
        """Derive new information from given premises."""
        pass
