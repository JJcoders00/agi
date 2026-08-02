from typing import Any, Dict, List
from jagi.core.planner import Planner

class DummyPlanner(Planner):
    def generate_plan(self, goal: str, context: Dict[str, Any]) -> List[str]:
        return [f"step_1_for_{goal}", f"step_2_for_{goal}"]

    def update_plan(self, current_plan: List[str], feedback: Any) -> List[str]:
        return current_plan[1:]
