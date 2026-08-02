from typing import Any

from jagi.core.agent import Agent
from jagi.core.models import FoundationModel
from jagi.workspace.pcw.manager import PredictiveWorkspaceManager


class PCWAgent(Agent):
    """
    Agent that uses the Predictive Cognitive Workspace (JAGI-001).
    """
    def __init__(self, model: FoundationModel, workspace_manager: PredictiveWorkspaceManager):
        self.model = model
        self.workspace_manager = workspace_manager
        self.workspace: list[str] = []

    def step(self, observation: Any) -> Any:
        context = {"goal": "Explore and solve the environment"}

        # 1. Route Observation
        self.workspace = self.workspace_manager.route_to_workspace(
            current_workspace=self.workspace,
            new_items=[f"Observation: {observation}"],
            context=context
        )

        # 2. Action Generation
        prompt = "\n".join(self.workspace) + "\nWhat is your next action?"
        action = self.model.generate(prompt)

        # 3. Route Action
        self.workspace = self.workspace_manager.route_to_workspace(
            current_workspace=self.workspace,
            new_items=[f"Action: {action}"],
            context=context
        )
        return action

    def run_episode(self, environment: Any) -> Any:
        # Benchmark environments use separate evaluation, this is for testing compatibility
        pass
