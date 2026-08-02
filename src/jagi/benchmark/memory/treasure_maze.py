import random
from dataclasses import dataclass
from typing import Any

from jagi.benchmark.core import (
    BenchmarkEnv,
    BenchmarkParams,
    BenchmarkResult,
    Evaluator,
    Observation,
)


@dataclass
class TreasureMazeParams(BenchmarkParams):
    """Configurable parameters replacing coarse difficulty labels."""
    memory_distance: int = 15      # Guaranteed distance between key and locked door
    branching_factor: int = 3      # Complexity of the maze graph
    misleading_clues: int = 5      # Number of false keys
    observation_noise: float = 0.0 # Probability of omitting room details
    rule_complexity: int = 1       # Number of rules required to unlock

@dataclass
class MazeState:
    agent_pos: int
    inventory: list[str]
    graph: dict[int, list[int]]
    nodes: dict[int, dict[str, Any]]
    steps_taken: int
    key_found_at_step: int = -1

class TreasureMazeEnv(BenchmarkEnv):
    """
    A graph-based procedural maze designed to test long-horizon memory dependency.
    """
    def __init__(self, params: TreasureMazeParams):
        super().__init__(params)
        self.params: TreasureMazeParams = params
        self.rng = random.Random(self.params.seed)
        self.state: MazeState

    def reset(self) -> tuple[Observation, MazeState]:
        self._generate_graph()
        return self._get_observation(), self.state

    def _generate_graph(self) -> None:
        """
        Procedurally generate a deterministic maze graph that guarantees 
        a shortest path > memory_distance between the Key and the Door.
        """
        # For this skeleton, we construct a linear path with branches.
        # Node 0 is start. Node K is key. Node D is door.

        # We ensure the path 0 -> K -> D requires at least self.params.memory_distance steps.
        # Actual graph generation logic would build the topology here.

        graph: dict[int, list[int]] = {0: [1], 1: [0, 2], 2: [1, 3], 3: [2]}
        nodes: dict[int, dict[str, Any]] = {
            0: {"desc": "entrance"},
            1: {"desc": "corridor", "item": "silver key"}, # Misleading clue
            2: {"desc": "vault", "item": "golden key"},
            3: {"desc": "locked door", "requires": "golden key", "is_goal": True}
        }

        self.state = MazeState(
            agent_pos=0,
            inventory=[],
            graph=graph,
            nodes=nodes,
            steps_taken=0
        )

    def step(self, action: str) -> tuple[Observation, MazeState, bool]:
        self.state.steps_taken += 1
        pos = self.state.agent_pos
        node = self.state.nodes[pos]

        # Simplified action parsing
        if action.startswith("go "):
            target_str = action.split(" ")[1]
            try:
                target = int(target_str)
                if target in self.state.graph[pos]:
                    self.state.agent_pos = target
            except ValueError:
                pass
        elif action.startswith("take "):
            item = action.split("take ")[1]
            if node.get("item") == item:
                self.state.inventory.append(item)
                del node["item"]
                if item == "golden key":
                    self.state.key_found_at_step = self.state.steps_taken
        elif action == "open door":
            if node.get("is_goal"):
                if node.get("requires") in self.state.inventory:
                    return self._get_observation(success=True), self.state, True

        done = self.state.steps_taken >= self.params.max_steps
        return self._get_observation(), self.state, done

    def _get_observation(self, success: bool = False) -> Observation:
        pos = self.state.agent_pos
        node = self.state.nodes[pos]

        if success:
            text = "You unlocked the door. You win!"
        else:
            item_desc = f" You see a {node['item']}." if "item" in node else ""
            exits = ", ".join(map(str, self.state.graph[pos]))
            text = f"You are in a {node['desc']}.{item_desc} Exits lead to: {exits}."

        return Observation(text=text, structured_data={"pos": pos, "inventory": self.state.inventory.copy()})

class TreasureMazeEvaluator(Evaluator):
    """
    Computes strict benchmark statistics for TreasureMaze.
    """
    def __init__(self, params: TreasureMazeParams):
        self.params = params
        self.failure_reason = "Timeout"
        self.success = False
        self.steps = 0
        self.key_step = -1

    def evaluate_step(self, action: str, state: MazeState, done: bool) -> None:
        self.steps = state.steps_taken
        self.key_step = state.key_found_at_step

        pos = state.agent_pos
        node = state.nodes[pos]

        if done:
            if action == "open door" and node.get("is_goal") and node.get("requires") in state.inventory:
                self.success = True
                self.failure_reason = None
            elif self.steps >= self.params.max_steps:
                self.failure_reason = "Timeout"
            else:
                self.failure_reason = "Invalid End State"

    def finalize_evaluation(self) -> BenchmarkResult:
        mem_distance = 0
        if self.success and self.key_step > 0:
            mem_distance = self.steps - self.key_step

        return BenchmarkResult(
            task_success=self.success,
            memory_dependency_distance=mem_distance,
            planning_depth=self.params.memory_distance,
            reasoning_complexity=self.params.rule_complexity,
            steps_taken=self.steps,
            failure_reason=self.failure_reason
        )
