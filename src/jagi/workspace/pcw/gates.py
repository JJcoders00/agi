from typing import Any

from jagi.workspace.pcw.interfaces import CognitiveGate, SignalScore


class MinimumInformationGate(CognitiveGate):
    """Discards items that have zero information value."""
    def is_allowed(self, item: Any, scores: list[SignalScore]) -> tuple[bool, str]:
        for s in scores:
            if s.scorer_name == "InformationValue" and s.value < 0.05:
                return False, "Information value too low"
        return True, "Passed minimum info threshold"

class NoisyObservationGate(CognitiveGate):
    """Filters out purely noisy/irrelevant environmental artifacts."""
    def is_allowed(self, item: Any, scores: list[SignalScore]) -> tuple[bool, str]:
        if "wall" in str(item).lower():
            return False, "Blocked routine noise"
        return True, "Not noise"
