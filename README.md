# JAGI: Predictive Cognitive Workspace Research Platform

> **Disclaimer:** This is an experimental open-source AI research project. The goal of this repository is to systematically investigate, discover, and rigorously evaluate new cognitive architectures that could lead toward Artificial General Intelligence (AGI). This repository does *not* claim to have achieved AGI.

JAGI is a modular, extensible research laboratory designed to test novel hypotheses in machine cognition. Rather than treating an LLM as a passive conversational agent, JAGI embeds Foundation Models into a configurable cognitive architecture with explicit bounds on memory, planning, and world modeling.

## 🎯 Project Vision & Research Philosophy

The JAGI project operates on the belief that intelligence is not solely a function of scale, but of structural cognitive algorithms—specifically, how an agent dynamically routes, filters, and retains context over long horizons. 

**Core Principles:**
- **Strict Modularity:** Every major cognitive component (Memory, Planner, Reasoning, World Model) is an isolated module.
- **Configurability:** The entire architecture is driven by [Hydra](https://hydra.cc/), allowing researchers to instantly swap algorithms (e.g., changing workspace routing from FIFO to Predictive Error) via command-line arguments.
- **Reproducibility:** Experiments are tightly versioned, heavily tracked, and evaluated by independent modules to ensure scientifically meaningful results.
- **Zero Hardcoding:** No prompts, logic, or dependencies are inextricably linked to a specific Foundation Model.

## 🚀 Current Status & Features Completed

The platform is currently in **v0.1.0** (Research Phase). We have successfully laid the architectural foundation and implemented the first generation of original algorithms.

### 1. The JAGI Benchmark Suite
To ensure our algorithms actually improve long-horizon intelligence, we built a dedicated `jagi.benchmark` suite. 
- **TreasureMaze (Memory Benchmark):** A procedurally generated graph environment that enforces a configurable `memory_distance`. Random-walk agents cannot solve this maze; success requires the agent to remember critical clues (keys) acquired many steps prior to their causal use.
- **Separation of Concerns:** The environment only handles simulation physics. A distinct `Evaluator` computes strict metrics (Task Success, Planning Depth, Memory Dependency Distance).
- **Execution Tracing:** Every cognitive cycle is recorded in a highly granular `ExecutionTrace` JSON for post-run analysis.

### 2. JAGI-001: Predictive Cognitive Workspace (PCW)
Our first original cognitive algorithm. PCW hypothesizes that context window management should optimize for *Expected Future Usefulness (EFU)*. 
- Instead of relying on a single heuristic, PCW pipelines observations through a multi-stage routing system: **Signal Scorers** $\rightarrow$ **Cognitive Gates** $\rightarrow$ **Priority Estimators**.
- Available cognitive signals include *Surprise*, *Goal Relevance*, *Causal Importance*, *Information Value*, and *Novelty*.
- **Explainable by Design:** Every item retained or evicted from the workspace generates a `WorkspaceDecision` log detailing the exact mathematical and logical rationale for its routing.

## 🏗️ Repository Structure

```text
AGI/
├── configs/                  # Hydra configuration files (agents, workspaces, envs)
├── docs/                     # Research logs, theories, hypotheses, and experimental validation
│   ├── experiments/          # Evaluation plans (e.g., EXP-001_validation.md)
│   ├── research/             # Literature reviews and open problem formulations
│   └── theory/               # Fundamental design principles and definitions
├── experiments/              # Executable experiment scripts (e.g., run_exp_001.py)
├── src/jagi/                 # Core framework source code
│   ├── agent/                # Agent definitions (Baseline, PCW)
│   ├── benchmark/            # Environments and Evaluators (TreasureMaze)
│   ├── core/                 # Abstract Base Classes (Agent, WorkspaceManager, Models)
│   ├── model/                # Foundation Model wrappers (Local, OpenAI)
│   └── workspace/            # Workspace Manager implementations (FIFO, PCW Pipeline)
├── tests/                    # Pytest suite
└── pyproject.toml            # Python package and dependency configuration
```

## 🛠️ Technology Stack

- **Package Management:** `uv`
- **Configuration:** `Hydra` & `OmegaConf`
- **Logging & Tracking:** `structlog` & Custom JSONL Tracing
- **Static Analysis:** `mypy` (strict), `ruff`
- **Testing:** `pytest`
- **Build System:** `hatchling`

## 🏁 Installation & Development Setup

1. **Install uv:** (Windows example)
   ```powershell
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```
2. **Clone & Setup:**
   ```bash
   git clone https://github.com/your-org/AGI.git
   cd AGI
   uv sync
   ```
3. **Run the First Experiment (EXP-001):**
   ```bash
   uv run python experiments/run_exp_001.py
   ```
4. **Run Tests:**
   ```bash
   uv run pytest
   ```

## 🛣️ Roadmap & Long-Term Research Directions

Our immediate roadmap focuses on rigorously testing JAGI-001 within the Benchmark Suite:
1. **EXP-001 Data Collection:** Run 100-episode evaluations comparing Baseline (Unbounded context) vs. PCW across varying `memory_distance` complexities.
2. **PCW Ablation Studies:** Isolate the individual contributions of `Surprise` vs `CausalImportance`.
3. **Expand the Benchmark Suite:** Introduce `RuleSwitchMaze` (evaluating dynamic goal adaptation) and `FalseClueMaze` (evaluating context filtering).
4. **JAGI-002 Research:** Investigate dynamic graph-based long-term episodic memory injection (backchaining).

---
*License: MIT (or proprietary, pending repository release)*
