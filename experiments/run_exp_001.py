import csv
import dataclasses
import json
import logging
import os
import traceback
import uuid
from datetime import datetime
from typing import Any

import hydra
from omegaconf import DictConfig, OmegaConf

from jagi.benchmark.core import BenchmarkEnv, Evaluator
from jagi.benchmark.tracking import AgentStepTrace, ExecutionTrace
from jagi.core.agent import Agent

log = logging.getLogger(__name__)

def generate_markdown_report(run_dir: str, cfg: Any, metrics: list[dict], summary: dict) -> None:
    report_path = os.path.join(run_dir, "report.md")
    success_rate = (summary["success"] / summary["total"]) * 100 if summary["total"] > 0 else 0
    
    with open(report_path, "w") as f:
        f.write(f"# EXP-001 Automatic Experiment Report\n\n")
        f.write(f"**Date:** {datetime.now().isoformat()}\n")
        f.write(f"**Agent:** {cfg.agent._target_}\n")
        f.write(f"**Model:** {cfg.model._target_} (Temp: 0.0)\n\n")
        
        f.write("## Objective\n")
        f.write("Compare the cognitive performance of memory architectures in environments requiring long-horizon dependency resolution.\n\n")
        
        f.write("## Configuration\n```yaml\n")
        f.write(OmegaConf.to_yaml(cfg))
        f.write("\n```\n\n")
        
        f.write("## Summary Metrics\n")
        f.write(f"- **Total Episodes:** {summary['total']}\n")
        f.write(f"- **Success Rate:** {success_rate:.2f}%\n")
        f.write(f"- **Failures (Reasoning):** {summary['failure_reasoning']}\n")
        f.write(f"- **Failures (Infrastructure):** {summary['failure_infra']}\n")
        f.write(f"- **Failures (Benchmark):** {summary['failure_benchmark']}\n\n")
        
        f.write("## Next Steps\n")
        f.write("- Run remaining baseline/PCW architectures using identical seeds for statistical tests.\n")
        f.write("- Perform McNemar's test on Success Rate and Paired t-test on Average Steps.\n")

@hydra.main(version_base=None, config_path="../configs", config_name="exp_001")
def run_experiment(cfg: DictConfig) -> None:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    run_dir = os.path.join("runs", f"{cfg.experiment_name}_{timestamp}")
    os.makedirs(run_dir, exist_ok=True)

    log.info("Starting EXP-001 Benchmark Run: %s", cfg.experiment_name)
    log.info("Output Directory: %s", run_dir)

    num_episodes = cfg.get("num_episodes", 100)
    
    metrics = []
    summary = {
        "total": num_episodes,
        "success": 0,
        "failure_reasoning": 0,
        "failure_infra": 0,
        "failure_benchmark": 0,
    }

    for episode_idx in range(num_episodes):
        seed = episode_idx + 1 # Deterministic seeds 1 to N
        log.info(f"--- Starting Episode {episode_idx + 1}/{num_episodes} (Seed: {seed}) ---")
        
        # Override seed for this episode
        episode_cfg = OmegaConf.to_container(cfg, resolve=True)
        episode_cfg["env_params"]["seed"] = seed # type: ignore
        
        episode_metrics = {
            "episode": episode_idx + 1,
            "seed": seed,
            "status": "unknown",
            "steps": 0,
            "error": None
        }
        
        trace = None
        try:
            env: BenchmarkEnv = hydra.utils.instantiate(episode_cfg["env"]) # type: ignore
            evaluator: Evaluator = hydra.utils.instantiate(episode_cfg["evaluator"]) # type: ignore
            agent: Agent = hydra.utils.instantiate(episode_cfg["agent"]) # type: ignore
            
            trace = ExecutionTrace(
                experiment_id=str(uuid.uuid4()),
                benchmark_name=env.__class__.__name__,
                agent_name=agent.__class__.__name__,
                seed=seed
            )

            try:
                obs, state = env.reset()
            except Exception as e:
                log.error(f"Benchmark generation failed for seed {seed}: {e}")
                summary["failure_benchmark"] += 1
                episode_metrics["status"] = "failure_benchmark"
                episode_metrics["error"] = str(e)
                metrics.append(episode_metrics)
                continue

            done = False
            while not done:
                try:
                    action = agent.step(obs.text)
                except NotImplementedError as e:
                    # Model mock errors out or agent throws reasoning impasse
                    log.error(f"Reasoning failure at step {state.steps_taken}: {e}")
                    summary["failure_reasoning"] += 1
                    episode_metrics["status"] = "failure_reasoning"
                    episode_metrics["error"] = str(e)
                    break
                except Exception as e:
                    # API Timeout, network error, parsing error
                    log.error(f"Infrastructure failure at step {state.steps_taken}: {e}")
                    summary["failure_infra"] += 1
                    episode_metrics["status"] = "failure_infra"
                    episode_metrics["error"] = str(e)
                    break

                next_obs, next_state, done = env.step(action)

                step_trace = AgentStepTrace(
                    step_number=state.steps_taken,
                    observation=obs,
                    workspace_contents=getattr(agent, "workspace", []),
                    selected_action=action
                )
                trace.add_step(step_trace)
                
                evaluator.evaluate_step(action, next_state, done)
                obs = next_obs
                state = next_state

            if episode_metrics["status"] == "unknown":
                result = evaluator.finalize_evaluation()
                episode_metrics["steps"] = result.steps_taken
                if result.task_success:
                    summary["success"] += 1
                    episode_metrics["status"] = "success"
                else:
                    summary["failure_reasoning"] += 1
                    episode_metrics["status"] = "failure_reasoning"
                    episode_metrics["error"] = result.failure_reason
                
        except Exception as e:
            log.error(f"Fatal infrastructure failure during episode setup: {e}\n{traceback.format_exc()}")
            summary["failure_infra"] += 1
            episode_metrics["status"] = "failure_infra"
            episode_metrics["error"] = str(e)

        metrics.append(episode_metrics)
        
        if trace:
            trace_file = os.path.join(run_dir, f"trace_ep{episode_idx+1}_seed{seed}.json")
            with open(trace_file, "w") as f:
                f.write(json.dumps(dataclasses.asdict(trace), default=str, indent=2))

    # Output aggregate files
    with open(os.path.join(run_dir, "summary.json"), "w") as f:
        json.dump(summary, f, indent=2)

    with open(os.path.join(run_dir, "metrics.csv"), "w", newline='') as f:
        writer = csv.DictWriter(f, fieldnames=["episode", "seed", "status", "steps", "error"])
        writer.writeheader()
        writer.writerows(metrics)

    generate_markdown_report(run_dir, cfg, metrics, summary)
    
    log.info("Experiment finished. Results saved to %s", run_dir)
    log.info("Summary: %s", summary)

if __name__ == "__main__":
    run_experiment()
