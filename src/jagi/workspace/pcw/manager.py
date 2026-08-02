from typing import Any

from jagi.core.workspace import WorkspaceManager
from jagi.workspace.pcw.interfaces import (
    CognitiveGate,
    PriorityEstimator,
    SignalScorer,
    WorkspaceDecision,
)


class PredictiveWorkspaceManager(WorkspaceManager):
    """
    JAGI-001 Workspace Manager.
    Pipelines items through Scorers -> Gates -> Estimator.
    """

    def __init__(
        self,
        capacity: int,
        scorers: list[SignalScorer],
        gates: list[CognitiveGate],
        estimator: PriorityEstimator
    ):
        self.capacity = capacity
        self.scorers = scorers
        self.gates = gates
        self.estimator = estimator
        self.last_decisions: list[WorkspaceDecision] = []

    def route_to_workspace(
        self,
        current_workspace: list[Any],
        new_items: list[Any],
        context: dict[str, Any]
    ) -> list[Any]:

        self.last_decisions = []
        candidates = current_workspace + new_items

        scored_candidates: list[tuple[Any, float, WorkspaceDecision]] = []

        for item in candidates:
            # 1. Signal Scorers
            scores = [scorer.score(item, current_workspace, context) for scorer in self.scorers]

            # 2. Cognitive Gates
            allowed = True
            gate_reason = None
            for gate in self.gates:
                passed, reason = gate.is_allowed(item, scores)
                if not passed:
                    allowed = False
                    gate_reason = reason
                    break

            if not allowed:
                decision = WorkspaceDecision(
                    item=item,
                    action="DISCARDED",
                    final_priority=0.0,
                    signal_contributions=scores,
                    gate_reason=gate_reason,
                    final_reasoning="Blocked by Cognitive Gate"
                )
                self.last_decisions.append(decision)
                continue

            # 3. Priority Estimator
            priority = self.estimator.estimate_priority(scores)

            decision = WorkspaceDecision(
                item=item,
                action="PENDING",
                final_priority=priority,
                signal_contributions=scores,
                final_reasoning=f"Estimated EFU: {priority:.2f}"
            )
            scored_candidates.append((item, priority, decision))

        # 4. Workspace Selection
        # Sort by priority descending
        scored_candidates.sort(key=lambda x: x[1], reverse=True)

        final_workspace = []
        for i, (item, prio, decision) in enumerate(scored_candidates):
            if i < self.capacity:
                decision.action = "RETAINED"
                final_workspace.append(item)
            else:
                decision.action = "EVICTED"
                decision.final_reasoning += " (Capacity Exceeded)"

            self.last_decisions.append(decision)

        return final_workspace
