from typing import Any

from jagi.core.learning import LearningAlgorithm


class DummyLearningAlgorithm(LearningAlgorithm):
    def update_parameters(self, experience: Any) -> None:
        pass

    def process_feedback(self, feedback: float | str) -> None:
        pass
