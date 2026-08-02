from abc import ABC, abstractmethod
from typing import Any, Dict

class WorldModel(ABC):
    """Abstract interface for world models and simulation engines."""

    @abstractmethod
    def simulate_action(self, state: Dict[str, Any], action: str) -> Dict[str, Any]:
        """Simulate the next state given a current state and action."""
        pass

    @abstractmethod
    def predict_surprise(self, predicted_state: Dict[str, Any], actual_state: Dict[str, Any]) -> float:
        """Calculate prediction error or surprise."""
        pass
