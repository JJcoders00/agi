from typing import Any, Dict
from jagi.core.reasoning import ReasoningEngine

class DummyReasoningEngine(ReasoningEngine):
    def evaluate_state(self, state: Dict[str, Any]) -> Any:
        return True

    def reflect(self, history: list[Any]) -> str:
        return "Reflection completed."

    def infer(self, premises: list[str]) -> str:
        return "Inferred conclusion."
