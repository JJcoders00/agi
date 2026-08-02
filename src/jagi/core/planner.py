from abc import ABC, abstractmethod
from typing import Any, Dict, List

class Planner(ABC):
    """Abstract interface for planning algorithms."""

    @abstractmethod
    def generate_plan(self, goal: str, context: Dict[str, Any]) -> List[str]:
        """Generate a sequence of actions to achieve a goal."""
        pass

    @abstractmethod
    def update_plan(self, current_plan: List[str], feedback: Any) -> List[str]:
        """Update the plan based on environmental feedback."""
        pass
