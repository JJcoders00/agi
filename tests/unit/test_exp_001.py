from jagi.environments.treasure_maze import TreasureMazeEnv
from jagi.workspace.fifo import FIFOWorkspaceManager


def test_treasure_maze():
    env = TreasureMazeEnv(size=5, seed=42)
    obs = env.reset()
    assert "You are in an " in obs

    # Simple navigation test
    obs, rew, done = env.step("go east")
    assert not done

def test_fifo_workspace():
    manager = FIFOWorkspaceManager(capacity=3)
    workspace = ["A", "B", "C"]

    # Adding one item should push A out
    new_workspace = manager.route_to_workspace(workspace, ["D"], {})
    assert new_workspace == ["B", "C", "D"]

    # Adding three items should replace everything
    new_workspace = manager.route_to_workspace(workspace, ["X", "Y", "Z"], {})
    assert new_workspace == ["X", "Y", "Z"]
