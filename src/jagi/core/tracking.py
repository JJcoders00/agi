import json
import time
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any, Dict

class ExperimentTracker(ABC):
    """Abstract interface for experiment tracking (W&B, MLFlow, Local)."""

    @abstractmethod
    def log_metric(self, name: str, value: float, step: int | None = None) -> None:
        pass

    @abstractmethod
    def log_params(self, params: Dict[str, Any]) -> None:
        pass

    @abstractmethod
    def log_artifact(self, filepath: str | Path) -> None:
        pass

    @abstractmethod
    def finish(self) -> None:
        pass


class LocalTracker(ExperimentTracker):
    """A local file-based tracker that writes to runs/."""

    def __init__(self, experiment_name: str, base_dir: str = "runs"):
        self.timestamp = time.strftime("%Y%m%d_%H%M%S")
        self.run_dir = Path(base_dir) / f"{self.timestamp}_{experiment_name}"
        self.run_dir.mkdir(parents=True, exist_ok=True)
        self.metrics_file = self.run_dir / "metrics.jsonl"
        self.params_file = self.run_dir / "params.json"

    def log_metric(self, name: str, value: float, step: int | None = None) -> None:
        record = {"name": name, "value": value, "step": step, "time": time.time()}
        with open(self.metrics_file, "a") as f:
            f.write(json.dumps(record) + "\n")

    def log_params(self, params: Dict[str, Any]) -> None:
        with open(self.params_file, "w") as f:
            json.dump(params, f, indent=2)

    def log_artifact(self, filepath: str | Path) -> None:
        import shutil
        src = Path(filepath)
        dst = self.run_dir / src.name
        shutil.copy2(src, dst)

    def finish(self) -> None:
        with open(self.run_dir / "status.txt", "w") as f:
            f.write("COMPLETED")
