import logging
import uuid

import hydra
from omegaconf import DictConfig, OmegaConf

from jagi.benchmark.core import BenchmarkEnv, Evaluator
from jagi.benchmark.tracking import AgentStepTrace, ExecutionTrace
from jagi.core.agent import Agent
from jagi.core.tracking import LocalTracker

log = logging.getLogger(__name__)

@hydra.main(version_base=None, config_path="../configs", config_name="exp_001")
def run_experiment(cfg: DictConfig) -> None:
    log.info("Starting EXP-001 Benchmark Run: %s", cfg.experiment_name)

    tracker = LocalTracker(experiment_name=cfg.experiment_name)
    tracker.log_params(OmegaConf.to_container(cfg, resolve=True)) # type: ignore

    # Initialize benchmark components
    env: BenchmarkEnv = hydra.utils.instantiate(cfg.env)
    evaluator: Evaluator = hydra.utils.instantiate(cfg.evaluator)
    agent: Agent = hydra.utils.instantiate(cfg.agent)

    # Initialize execution trace
    trace = ExecutionTrace(
        experiment_id=str(uuid.uuid4()),
        benchmark_name=env.__class__.__name__,
        agent_name=agent.__class__.__name__,
        seed=cfg.env_params.seed
    )

    log.info("Running agent: %s on %s", agent.__class__.__name__, env.__class__.__name__)

    # Run episode manually to track detailed steps
    obs, state = env.reset()
    done = False

    while not done:
        # Agent decides action
        action = agent.step(obs.text)  # For now, pass the text directly

        # Step environment
        next_obs, next_state, done = env.step(action)

        # Record trace
        step_trace = AgentStepTrace(
            step_number=state.steps_taken, # Use state from before step
            observation=obs,
            workspace_contents=getattr(agent, "workspace", []),
            selected_action=action
        )
        trace.add_step(step_trace)

        # Evaluate step
        evaluator.evaluate_step(action, next_state, done)

        obs = next_obs
        state = next_state

    # Finalize evaluation
    result = evaluator.finalize_evaluation()

    # Log benchmark metrics
    tracker.log_metric("task_success", 1.0 if result.task_success else 0.0)
    tracker.log_metric("steps_taken", float(result.steps_taken))
    tracker.log_metric("memory_dependency_distance", float(result.memory_dependency_distance))

    # Save the trace as an artifact
    import dataclasses
    import json
    import os
    trace_file = os.path.join(tracker.run_dir, "execution_trace.json")
    with open(trace_file, "w") as f:
        # Simplified serialization for dummy implementation
        f.write(json.dumps(dataclasses.asdict(trace), default=str))

    tracker.finish()
    log.info("Experiment finished. Success: %s | Failure Reason: %s",
             result.task_success, result.failure_reason)

if __name__ == "__main__":
    run_experiment()
