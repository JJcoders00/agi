from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any, Tuple


@dataclass
class SignalScore:
    scorer_name: str
    value: float
    reasoning: str | None = None

class SignalScorer(ABC):
    """Computes a specific cognitive signal for an observation."""
    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @abstractmethod
    def score(self, item: Any, workspace: list[Any], context: dict[str, Any]) -> SignalScore:
        pass

class CognitiveGate(ABC):
    """Filters items before priority estimation based on hard constraints."""
    @abstractmethod
    def is_allowed(self, item: Any, scores: list[SignalScore]) -> Tuple[bool, str]:
        """Returns (Allowed, Reason)"""
        pass

class PriorityEstimator(ABC):
    """Aggregates multiple signal scores into a single scalar priority."""
    @abstractmethod
    def estimate_priority(self, scores: list[SignalScore]) -> float:
        pass

@dataclass
class WorkspaceDecision:
    """Explainability record for a workspace routing decision."""
    item: Any
    action: str  # "RETAINED", "DISCARDED", "EVICTED"
    final_priority: float
    signal_contributions: list[SignalScore]
    gate_reason: str | None = None
    final_reasoning: str = ""
