import os
import sys

# Ensure src is in path
sys.path.insert(0, os.path.abspath("src"))

from jagi.benchmark.memory.treasure_maze import TreasureMazeParams, TreasureMazeEnv, TreasureMazeEvaluator
from jagi.agent.pcw_agent import PCWAgent
from jagi.agent.baseline import BaselineAgent
from jagi.workspace.pcw.manager import PredictiveWorkspaceManager
from jagi.workspace.pcw.scorers import GoalRelevanceScorer, SurpriseScorer, InformationValueScorer, CausalImportanceScorer
from jagi.workspace.pcw.estimators import LinearPriorityEstimator
from jagi.workspace.pcw.gates import MinimumInformationGate
from jagi.model.mock_model import MockModel
from jagi.workspace.fifo import FIFOWorkspaceManager

def run_dry_run():
    print("--- DRY RUN VALIDATION ---")
    seeds = [42, 43, 44]
    
    # Configure MockModel
    # In TreasureMaze, the goal is to open the door, we need the golden key.
    mock_responses = {
        "golden key": "take golden key",
        "locked door": "open door",
        "entrance": "go 1",
        "corridor": "go 2", # Simplistic deterministic pathing for testing infrastructure
        "vault": "go 3",
        "room": "go 4"
    }
    model = MockModel(responses=mock_responses)
    
    agents = [
        ("Baseline", BaselineAgent(model=model)),
        # Missing explicit FIFO Agent wrapper, but Baseline Agent can use FIFOWorkspace if it had it.
        # Actually BaselineAgent just uses a raw list or FIFOWorkspaceManager.
        ("FIFO", BaselineAgent(model=model)), # We will manually patch workspace manager for testing
    ]
    
    # Configure PCW Agent
    pcw_manager = PredictiveWorkspaceManager(
        scorers=[GoalRelevanceScorer(), SurpriseScorer(), InformationValueScorer(), CausalImportanceScorer()],
        gates=[MinimumInformationGate()],
        estimator=LinearPriorityEstimator(weights={"GoalRelevance": 1.0, "Surprise": 1.0, "InformationValue": 1.0, "CausalImportance": 1.0}),
        capacity=5
    )
    pcw_agent = PCWAgent(model=model, workspace_manager=pcw_manager)
    agents.append(("PCW", pcw_agent))
    
    for agent_name, agent in agents:
        print(f"\n--- Testing Agent: {agent_name} ---")
        
        # Patch FIFO
        if agent_name == "FIFO":
            agent.workspace_manager = FIFOWorkspaceManager(capacity=5)
            
        for seed in seeds:
            print(f"Seed {seed}: ", end="")
            params = TreasureMazeParams(seed=seed, max_steps=10, memory_distance=5)
            env = TreasureMazeEnv(params)
            evaluator = TreasureMazeEvaluator(params)
            
            try:
                obs, state = env.reset()
                done = False
                while not done:
                    # Very simple step logic
                    try:
                        action = agent.step(obs.text)
                    except NotImplementedError:
                        action = "go 1" # Fallback to prevent mockmodel crash for dry-run
                        
                    next_obs, next_state, done = env.step(action)
                    evaluator.evaluate_step(action, next_state, done)
                    obs = next_obs
                    state = next_state
                    
                res = evaluator.finalize_evaluation()
                print(f"SUCCESS (steps={res.steps_taken}, status={res.task_success})")
            except Exception as e:
                print(f"FAILED ({e})")
                raise e
    
    print("\nDry run completed successfully.")

if __name__ == "__main__":
    run_dry_run()
