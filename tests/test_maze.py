from jagi.benchmark.memory.treasure_maze import TreasureMazeEnv, TreasureMazeParams

def test_maze_generator_respects_memory_distance():
    # Test generation and validation with a known seed
    params = TreasureMazeParams(seed=43, max_steps=50, memory_distance=5, branching_factor=1)
    env = TreasureMazeEnv(params)
    
    # Generates and validates automatically
    obs, state = env.reset()
    
    # Verify nodes
    key_pos = -1
    door_pos = -1
    for nid, node in state.nodes.items():
        if node.get("item") == "golden key":
            key_pos = nid
        if node.get("is_goal"):
            door_pos = nid
            
    assert key_pos != -1
    assert door_pos != -1
    
    # Manual BFS to verify distance
    from collections import deque
    def bfs_dist(start, target):
        queue = deque([(start, 0)])
        visited = {start}
        while queue:
            curr, d = queue.popleft()
            if curr == target: return d
            for n in state.graph[curr]:
                if n not in visited:
                    visited.add(n)
                    queue.append((n, d + 1))
        return -1
        
    dist = bfs_dist(key_pos, door_pos)
    assert dist >= params.memory_distance
