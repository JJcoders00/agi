import time
from dataclasses import dataclass, field
from typing import Any


@dataclass
class AgentStepTrace:
    """Records a single cognitive cycle of the agent."""
    step_number: int
    observation: Any  # Can be the generic Observation object
    workspace_contents: list[Any]
    selected_action: str
    reasoning_summary: str | None = None
    memory_modifications: list[str] | None = None
    workspace_decisions: list[Any] | None = None
    timestamp: float = field(default_factory=time.time)

@dataclass
class ExecutionTrace:
    """Records the complete trajectory of an agent within a benchmark episode."""
    experiment_id: str
    benchmark_name: str
    agent_name: str
    seed: int
    steps: list[AgentStepTrace] = field(default_factory=list)

    def add_step(self, trace: AgentStepTrace) -> None:
        self.steps.append(trace)
