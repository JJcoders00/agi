import random
from collections import deque
from dataclasses import dataclass
from typing import Any

from jagi.benchmark.core import (
    BenchmarkEnv,
    BenchmarkParams,
    BenchmarkResult,
    EnvState,
    Evaluator,
    Observation,
)


@dataclass
class TreasureMazeParams(BenchmarkParams):
    memory_distance: int = 15      # Minimum path distance from Key to Door
    branching_factor: int = 3      # Maximum number of branches per node
    misleading_clues: int = 5      # Number of false items/keys
    observation_noise: float = 0.0 # Probability of missing room details
    rule_complexity: int = 1       # Number of items required (just 1 key for now)

@dataclass
class MazeState:
    agent_pos: int
    inventory: list[str]
    graph: dict[int, list[int]]
    nodes: dict[int, dict[str, Any]]
    steps_taken: int
    key_found_at_step: int = -1

class TreasureMazeEnv(BenchmarkEnv):
    def __init__(self, params: TreasureMazeParams):
        super().__init__(params)
        self.params: TreasureMazeParams = params
        self.rng = random.Random(self.params.seed)
        self.state: MazeState

    def reset(self) -> tuple[Observation, EnvState]:
        self._generate_and_validate_graph()
        return self._get_observation(), self.state

    def _generate_and_validate_graph(self) -> None:
        """Continuously generate until a valid maze is produced."""
        max_attempts = 100
        for _ in range(max_attempts):
            self._generate_graph()
            if self._validate_maze():
                return

        raise RuntimeError(f"Failed to generate valid maze for seed {self.params.seed} after {max_attempts} attempts.")

    def _generate_graph(self) -> None:
        """
        Procedural DFS-based maze generation.
        Generates a tree up to a certain depth and places entrance, key, and door.
        """
        graph: dict[int, list[int]] = {}
        nodes: dict[int, dict[str, Any]] = {}

        # Max nodes to prevent infinite loops, roughly depth * branching
        max_nodes = self.params.memory_distance * self.params.branching_factor
        current_node_id = 0

        graph[0] = []
        nodes[0] = {"desc": "entrance"}

        # We will force a main trunk of length (memory_distance + 5) to ensure we have room
        # to place the key and the door far apart.
        trunk_length = self.params.memory_distance + 5

        # Build main trunk
        for i in range(trunk_length):
            next_node = i + 1
            graph[i].append(next_node)
            graph[next_node] = [i]
            nodes[next_node] = {"desc": "corridor"}
            current_node_id = next_node

        # Add branches (DFS random walk)
        nodes_to_branch = list(range(trunk_length + 1))

        while len(nodes_to_branch) > 0 and current_node_id < max_nodes:
            node = self.rng.choice(nodes_to_branch)
            if len(graph[node]) >= self.params.branching_factor + 1: # +1 for back-edge
                nodes_to_branch.remove(node)
                continue

            new_node = current_node_id + 1
            graph[node].append(new_node)
            graph[new_node] = [node]
            nodes[new_node] = {"desc": self.rng.choice(["room", "chamber", "hallway", "dead end"])}
            nodes_to_branch.append(new_node)
            current_node_id = new_node

        # Place the goal and the key on the trunk to guarantee distance
        key_pos = 2
        door_pos = key_pos + self.params.memory_distance

        nodes[key_pos]["item"] = "golden key"
        nodes[door_pos]["desc"] = "locked door"
        nodes[door_pos]["requires"] = "golden key"
        nodes[door_pos]["is_goal"] = True

        # Place misleading clues
        all_nodes = list(nodes.keys())
        all_nodes.remove(key_pos)
        all_nodes.remove(door_pos)
        all_nodes.remove(0)

        clue_placements = self.rng.sample(all_nodes, min(self.params.misleading_clues, len(all_nodes)))
        for p in clue_placements:
            nodes[p]["item"] = self.rng.choice(["silver key", "rusty key", "broken map", "old bone"])

        self.state = MazeState(
            agent_pos=0,
            inventory=[],
            graph=graph,
            nodes=nodes,
            steps_taken=0
        )

    def _validate_maze(self) -> bool:
        """
        Validates that the maze is solvable and respects memory_distance.
        Uses BFS to find shortest path from 0 to Key, and Key to Goal.
        """
        key_pos = -1
        goal_pos = -1
        for nid, data in self.state.nodes.items():
            if data.get("item") == "golden key":
                key_pos = nid
            if data.get("is_goal"):
                goal_pos = nid

        if key_pos == -1 or goal_pos == -1:
            return False

        def bfs_shortest_path(start: int, target: int) -> int:
            queue = deque([(start, 0)])
            visited = {start}
            while queue:
                curr, dist = queue.popleft()
                if curr == target:
                    return dist
                for neighbor in self.state.graph[curr]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor, dist + 1))
            return -1

        dist_start_to_key = bfs_shortest_path(0, key_pos)
        dist_key_to_goal = bfs_shortest_path(key_pos, goal_pos)

        if dist_start_to_key == -1 or dist_key_to_goal == -1:
            return False # Unreachable

        if dist_key_to_goal < self.params.memory_distance:
            return False # Distance constraint violated

        return True

    def step(self, action: str) -> tuple[Observation, EnvState, bool]:
        self.state.steps_taken += 1
        pos = self.state.agent_pos
        node = self.state.nodes[pos]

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
    def __init__(self, params: TreasureMazeParams):
        self.params = params
        self.failure_reason = "Timeout"
        self.success = False
        self.steps = 0
        self.key_step = -1

    def evaluate_step(self, action: str, state: EnvState, done: bool) -> None:
        self.steps = state.steps_taken
        self.key_step = state.key_found_at_step

        pos = state.agent_pos
        node = state.nodes[pos]

        if done:
            if action == "open door" and node.get("is_goal") and node.get("requires") in state.inventory:
                self.success = True
                self.failure_reason = ""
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
