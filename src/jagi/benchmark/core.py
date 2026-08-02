from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any, TypeVar


@dataclass
class Observation:
    """
    A modality-independent observation.
    Can contain text descriptions, structured dictionaries, or image tensors.
    """
    text: str
    structured_data: dict[str, Any] | None = None
    multimodal_data: Any | None = None

@dataclass
class BenchmarkParams:
    """Base class for benchmark-specific configurable parameters."""
    seed: int
    max_steps: int

@dataclass
class BenchmarkResult:
    """Standardized metrics returned by the Evaluator after an episode."""
    task_success: bool
    memory_dependency_distance: int
    planning_depth: int
    reasoning_complexity: int
    steps_taken: int
    failure_reason: str | None = None
    additional_metrics: dict[str, Any] | None = None

# Type variable for environment state to remain agnostic
EnvState = TypeVar("EnvState")

class BenchmarkEnv(ABC):
    """
    Abstract interface for environments in the Benchmark Suite.
    Environments are responsible ONLY for simulation, not evaluation.
    """
    def __init__(self, params: BenchmarkParams):
        self.params = params

    @abstractmethod
    def reset(self) -> tuple[Observation, EnvState]:
        """Reset the simulation and return the initial observation and raw state."""
        pass

    @abstractmethod
    def step(self, action: str) -> tuple[Observation, EnvState, bool]:
        """Apply an action. Returns (Observation, Raw State, Done)."""
        pass

class Evaluator(ABC):
    """
    Abstract interface for evaluating an agent's performance in a benchmark.
    Computes success, failure reasons, and benchmark-specific statistics.
    """
    @abstractmethod
    def evaluate_step(self, action: str, state: EnvState, done: bool) -> None:
        """Called every step to track planning depth, memory distance, etc."""
        pass

    @abstractmethod
    def finalize_evaluation(self) -> BenchmarkResult:
        """Called when the episode terminates to compute the final metrics."""
        pass
