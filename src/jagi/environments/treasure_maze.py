import random


class TreasureMazeEnv:
    """
    A procedural text-based maze environment.
    The agent must explore a maze, find clues (keys, maps), and reach the treasure.
    The 'memory distance' refers to how many steps typically occur between finding a clue 
    and needing it to unlock a door.
    """
    def __init__(self, size: int = 5, difficulty: str = "easy", memory_distance: int = 10, seed: int = 42):
        self.size = size
        self.difficulty = difficulty
        self.memory_distance = memory_distance
        self.seed = seed
        self.rng = random.Random(self.seed)

        self.grid: dict[tuple[int, int], str] = {}
        self.agent_pos = (0, 0)
        self.treasure_pos = (size - 1, size - 1)
        self.inventory: list[str] = []
        self.steps = 0

        self._generate_maze()

    def _generate_maze(self) -> None:
        """Procedurally generate the maze layout deterministically using self.rng."""
        # Simple procedural generation for the dummy implementation
        # In a real environment, this would build a complex graph with guaranteed pathing
        for x in range(self.size):
            for y in range(self.size):
                self.grid[(x, y)] = "empty room"

        # Place key and door
        key_pos = (self.rng.randint(0, self.size-1), self.rng.randint(0, self.size-1))
        self.grid[key_pos] = "room with a golden key"

        self.grid[self.treasure_pos] = "locked treasure room"

    def reset(self) -> str:
        """Reset the environment and return initial observation."""
        self.agent_pos = (0, 0)
        self.inventory = []
        self.steps = 0
        return self._get_observation()

    def step(self, action: str) -> tuple[str, float, bool]:
        """Apply an action and return (observation, reward, done)."""
        self.steps += 1
        x, y = self.agent_pos

        if action == "go north" and y < self.size - 1:
            self.agent_pos = (x, y + 1)
        elif action == "go south" and y > 0:
            self.agent_pos = (x, y - 1)
        elif action == "go east" and x < self.size - 1:
            self.agent_pos = (x + 1, y)
        elif action == "go west" and x > 0:
            self.agent_pos = (x - 1, y)
        elif action == "take key" and "golden key" in self.grid[self.agent_pos]:
            self.inventory.append("golden key")
            self.grid[self.agent_pos] = "empty room"
            return "You picked up the golden key.", 0.0, False
        elif action == "open door" and self.agent_pos == self.treasure_pos:
            if "golden key" in self.inventory:
                return "You unlocked the treasure! You win.", 1.0, True
            else:
                return "The door is locked. You need a key.", 0.0, False
        else:
            return "You can't do that here.", 0.0, False

        return self._get_observation(), 0.0, False

    def _get_observation(self) -> str:
        desc = self.grid.get(self.agent_pos, "void")
        return f"You are in an {desc}."
