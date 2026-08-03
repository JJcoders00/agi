import re
from typing import Any

from jagi.workspace.pcw.interfaces import SignalScore, SignalScorer


def _extract_words(text: str) -> set[str]:
    """Extract lowercase words from text, ignoring basic punctuation."""
    return set(re.findall(r'\b\w+\b', str(text).lower()))


class GoalRelevanceScorer(SignalScorer):
    @property
    def name(self) -> str: return "GoalRelevance"

    def score(self, item: Any, workspace: list[Any], context: dict[str, Any]) -> SignalScore:
        goal_text = str(context.get("goal", ""))
        item_text = str(item)

        goal_words = _extract_words(goal_text)
        item_words = _extract_words(item_text)

        if not goal_words:
            return SignalScore(self.name, 0.0, "No goal specified")

        overlap = goal_words.intersection(item_words)
        score_val = len(overlap) / len(goal_words)

        return SignalScore(self.name, score_val, f"Lexical overlap: {len(overlap)}/{len(goal_words)}")


class SurpriseScorer(SignalScorer):
    @property
    def name(self) -> str: return "Surprise"

    def score(self, item: Any, workspace: list[Any], context: dict[str, Any]) -> SignalScore:
        item_str = str(item).lower()
        if "you are in a" in item_str:
            return SignalScore(self.name, 1.0, "Room transition detected")
        return SignalScore(self.name, 0.1, "Static or minor observation")


class InformationValueScorer(SignalScorer):
    @property
    def name(self) -> str: return "InformationValue"

    def score(self, item: Any, workspace: list[Any], context: dict[str, Any]) -> SignalScore:
        item_str = str(item).lower()
        if "key" in item_str or "requires" in item_str:
            return SignalScore(self.name, 1.0, "High recovery cost item detected")
        return SignalScore(self.name, 0.0, "Generic text")


class CausalImportanceScorer(SignalScorer):
    @property
    def name(self) -> str: return "CausalImportance"

    def score(self, item: Any, workspace: list[Any], context: dict[str, Any]) -> SignalScore:
        item_str = str(item).lower()
        if "unlocked" in item_str or "win" in item_str:
            return SignalScore(self.name, 0.8, "State resolution detected")
        return SignalScore(self.name, 0.2, "No direct causal resolution")
