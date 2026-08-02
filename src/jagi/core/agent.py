from abc import ABC, abstractmethod
from typing import Any

from jagi.core.memory import Memory
from jagi.core.planner import Planner
from jagi.core.reasoning import ReasoningEngine
from jagi.core.learning import LearningAlgorithm
from jagi.core.world_model import WorldModel

class Agent(ABC):
    """Abstract interface for the orchestrating Agent."""
    
    memory: Memory
    planner: Planner
    reasoning: ReasoningEngine
    learning: LearningAlgorithm
    world_model: WorldModel

    @abstractmethod
    def step(self, observation: Any) -> Any:
        """Execute one cognitive step (perceive, think, act)."""
        pass
        
    @abstractmethod
    def run_episode(self, environment: Any) -> Any:
        """Run a full episode in an environment."""
        pass
