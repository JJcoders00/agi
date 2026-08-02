from jagi.benchmark.memory.treasure_maze import (
    TreasureMazeEnv,
    TreasureMazeEvaluator,
    TreasureMazeParams,
)


def test_treasure_maze_benchmark():
    params = TreasureMazeParams(seed=1, max_steps=10)
    env = TreasureMazeEnv(params)
    evaluator = TreasureMazeEvaluator(params)

    obs, state = env.reset()
    assert "entrance" in obs.text

    # Complete the maze manually
    actions = ["go 1", "take silver key", "go 2", "take golden key", "go 3", "open door"]
    for action in actions:
        obs, next_state, done = env.step(action)
        evaluator.evaluate_step(action, next_state, done)
        if done:
            break

    result = evaluator.finalize_evaluation()
    assert result.task_success is True
    assert result.failure_reason is None
    # Golden key picked up at step 4, door opened at step 6 -> distance = 2
    assert result.memory_dependency_distance == 2
