from typing import Any, Dict
from jagi.core.world_model import WorldModel

class DummyWorldModel(WorldModel):
    def simulate_action(self, state: Dict[str, Any], action: str) -> Dict[str, Any]:
        return {"simulated": True, "action": action}

    def predict_surprise(self, predicted_state: Dict[str, Any], actual_state: Dict[str, Any]) -> float:
        return 0.1
