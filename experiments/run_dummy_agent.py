import hydra
from omegaconf import DictConfig, OmegaConf
from jagi.core.agent import Agent
from jagi.core.tracking import LocalTracker
import logging

log = logging.getLogger(__name__)

@hydra.main(version_base=None, config_path="../configs", config_name="config")
def run_experiment(cfg: DictConfig) -> None:
    log.info("Starting experiment: %s", cfg.experiment_name)
    
    # Initialize tracker
    tracker = LocalTracker(experiment_name=cfg.experiment_name)
    tracker.log_params(OmegaConf.to_container(cfg, resolve=True)) # type: ignore
    
    # Instantiate agent from config
    agent: Agent = hydra.utils.instantiate(cfg.agent)
    
    # Run a dummy episode
    result = agent.run_episode(environment="dummy_env")
    log.info("Episode Result: %s", result)
    
    # Log metrics
    tracker.log_metric("success", 1.0)
    tracker.finish()
    log.info("Experiment finished successfully.")

if __name__ == "__main__":
    run_experiment()
