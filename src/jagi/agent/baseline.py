from typing import Any

from jagi.core.agent import Agent
from jagi.core.models import FoundationModel


class BaselineAgent(Agent):
    """
    Agent that passes the entire interaction history to the Foundation Model.
    Simulates standard unbounded LLM context.
    """
    def __init__(self, model: FoundationModel):
        self.model = model
        self.history: list[str] = []

    def step(self, observation: Any) -> Any:
        self.history.append(f"Observation: {observation}")
        prompt = "\n".join(self.history) + "\nWhat is your next action?"

        action = self.model.generate(prompt)
        self.history.append(f"Action: {action}")
        return action

    def run_episode(self, environment: Any) -> Any:
        obs = environment.reset()
        done = False
        while not done and environment.steps < 100:
            action = self.step(obs)
            obs, reward, done = environment.step(action)
        return environment.steps
