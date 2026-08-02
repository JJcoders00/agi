from typing import Any
from jagi.core.agent import Agent
from jagi.core.memory import Memory
from jagi.core.planner import Planner
from jagi.core.reasoning import ReasoningEngine
from jagi.core.learning import LearningAlgorithm
from jagi.core.world_model import WorldModel

class DummyAgent(Agent):
    def __init__(self, 
                 memory: Memory, 
                 planner: Planner, 
                 reasoning: ReasoningEngine,
                 learning: LearningAlgorithm,
                 world_model: WorldModel):
        self.memory = memory
        self.planner = planner
        self.reasoning = reasoning
        self.learning = learning
        self.world_model = world_model

    def step(self, observation: Any) -> Any:
        # Dummy step logic
        plan = self.planner.generate_plan("dummy_goal", {"obs": observation})
        self.memory.write("last_plan", plan)
        return plan

    def run_episode(self, environment: Any) -> Any:
        return self.step("start")
