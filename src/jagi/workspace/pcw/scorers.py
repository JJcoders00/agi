from typing import Any

from jagi.workspace.pcw.interfaces import SignalScore, SignalScorer


class GoalRelevanceScorer(SignalScorer):
    @property
    def name(self) -> str: return "GoalRelevance"

    def score(self, item: Any, workspace: list[Any], context: dict[str, Any]) -> SignalScore:
        # Dummy implementation: in reality, use embeddings
        return SignalScore(self.name, 0.5, "Dummy semantic match")

class SurpriseScorer(SignalScorer):
    @property
    def name(self) -> str: return "Surprise"

    def score(self, item: Any, workspace: list[Any], context: dict[str, Any]) -> SignalScore:
        # Dummy implementation: forward model error
        return SignalScore(self.name, 0.2, "Low prediction error")

class InformationValueScorer(SignalScorer):
    @property
    def name(self) -> str: return "InformationValue"

    def score(self, item: Any, workspace: list[Any], context: dict[str, Any]) -> SignalScore:
        # High value if losing this item requires expensive re-computation or prevents goal
        val = 0.8 if "key" in str(item).lower() else 0.1
        return SignalScore(self.name, val, "Estimated cost of loss")

class CausalImportanceScorer(SignalScorer):
    @property
    def name(self) -> str: return "CausalImportance"

    def score(self, item: Any, workspace: list[Any], context: dict[str, Any]) -> SignalScore:
        # Spikes during an impasse
        impasse = context.get("impasse", False)
        return SignalScore(self.name, 1.0 if impasse else 0.0, "Impasse flag status")
