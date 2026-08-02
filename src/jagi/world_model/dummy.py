from typing import Any

from jagi.core.world_model import WorldModel


class DummyWorldModel(WorldModel):
    def simulate_action(self, state: dict[str, Any], action: str) -> dict[str, Any]:
        return {"simulated": True, "action": action}

    def predict_surprise(self, predicted_state: dict[str, Any], actual_state: dict[str, Any]) -> float:
        return 0.1
