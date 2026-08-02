
from jagi.workspace.pcw.interfaces import PriorityEstimator, SignalScore


class LinearPriorityEstimator(PriorityEstimator):
    """Computes a simple weighted sum of signal scores."""

    def __init__(self, weights: dict[str, float]):
        self.weights = weights

    def estimate_priority(self, scores: list[SignalScore]) -> float:
        total = 0.0
        for s in scores:
            weight = self.weights.get(s.scorer_name, 0.0)
            total += s.value * weight
        return total
