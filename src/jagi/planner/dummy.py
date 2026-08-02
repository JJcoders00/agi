from typing import Any

from jagi.core.planner import Planner


class DummyPlanner(Planner):
    def generate_plan(self, goal: str, context: dict[str, Any]) -> list[str]:
        return [f"step_1_for_{goal}", f"step_2_for_{goal}"]

    def update_plan(self, current_plan: list[str], feedback: Any) -> list[str]:
        return current_plan[1:]
