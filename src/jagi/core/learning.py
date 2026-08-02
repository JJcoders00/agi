from abc import ABC, abstractmethod
from typing import Any


class LearningAlgorithm(ABC):
    """Abstract interface for learning and parameter updates."""

    @abstractmethod
    def update_parameters(self, experience: Any) -> None:
        """Update internal parameters based on experience (e.g. gradient step or rule update)."""
        pass

    @abstractmethod
    def process_feedback(self, feedback: float | str) -> None:
        """Process scalar reward or linguistic feedback."""
        pass
