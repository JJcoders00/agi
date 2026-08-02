from typing import Any

from jagi.core.agent import Agent
from jagi.core.models import FoundationModel
from jagi.core.workspace import WorkspaceManager


class DynamicWorkspaceAgent(Agent):
    """
    Agent that uses a dynamically configurable WorkspaceManager for intelligent routing.
    """
    def __init__(self, model: FoundationModel, workspace_manager: WorkspaceManager):
        self.model = model
        self.workspace_manager = workspace_manager
        self.workspace: list[str] = []

    def step(self, observation: Any) -> Any:
        # Route new observation into the workspace
        self.workspace = self.workspace_manager.route_to_workspace(
            current_workspace=self.workspace,
            new_items=[f"Observation: {observation}"],
            context={"goal": "Find the treasure"}
        )

        prompt = "\n".join(self.workspace) + "\nWhat is your next action?"
        action = self.model.generate(prompt)

        # Route action into the workspace
        self.workspace = self.workspace_manager.route_to_workspace(
            current_workspace=self.workspace,
            new_items=[f"Action: {action}"],
            context={"goal": "Find the treasure"}
        )
        return action

    def run_episode(self, environment: Any) -> Any:
        obs = environment.reset()
        done = False
        while not done and environment.steps < 100:
            action = self.step(obs)
            obs, reward, done = environment.step(action)
        return environment.steps
