from abc import ABC, abstractmethod
from typing import Any


class Planner(ABC):
    """Abstract interface for planning algorithms."""

    @abstractmethod
    def generate_plan(self, goal: str, context: dict[str, Any]) -> list[str]:
        """Generate a sequence of actions to achieve a goal."""
        pass

    @abstractmethod
    def update_plan(self, current_plan: list[str], feedback: Any) -> list[str]:
        """Update the plan based on environmental feedback."""
        pass
