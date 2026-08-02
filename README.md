# JAGI: AGI Research Platform

> **Disclaimer:** This repository does *not* contain a completed Artificial General Intelligence. It is an experimental research platform designed to systematically discover, test, and evaluate novel computational principles of intelligence. 

## Project Vision & Mission

**Vision:** To discover the computational architecture required for genuine Artificial General Intelligence.

**Mission:** We reject the premise that simply scaling next-token prediction will spontaneously yield AGI. Instead, our mission is to isolate and resolve the fundamental weaknesses of the current deep learning paradigm (catastrophic forgetting, ungrounded reasoning, reliance on infinite context) by rigorously testing biologically-inspired and mathematically-grounded hypotheses. 

## Long-Term Goal
To engineer a modular, causal, and sample-efficient cognitive architecture capable of autonomous, open-ended learning and adaptation, driven by intrinsic motivations rather than external scalar rewards.

## Research Philosophy
1. **Architecture Science, Not Scale:** We prioritize sample efficiency and theoretical soundness over raw parameter count and compute.
2. **Strict Modularity:** Intelligence emerges from a society of specialized, swappable modules (Perception, Working Memory, Planning, LTM) rather than a monolithic black box.
3. **Reproducibility:** Negative results are as important as positive ones. Every experiment is deterministically logged.
4. **Theory-Driven:** Every line of code must test a specific, formalized scientific hypothesis.

## Current Status
**Phase:** Theory Formation and Infrastructure Setup.
The core modular architecture (abstract interfaces) and Hydra configuration systems are complete. We have formalized our theoretical definitions and prioritized a backlog of 5 core experiments. We are currently designing **EXP-001** (Bounded Working Memory vs. Unbounded Context).

## Repository Structure

The project is structured like a professional research laboratory:

```
├── configs/            # Hydra configuration files (modular experiment assembly)
├── docs/               
│   ├── research/       # Analysis of external papers and foundational reports
│   └── theory/         # Our internal theories, definitions, and experiment backlogs
├── experiments/        # Executable experiment scripts (e.g., run_EXP_001.py)
├── runs/               # Local tracking logs (metrics, params, artifacts) generated during experiments
├── src/jagi/           # The core package
│   ├── core/           # Abstract Base Classes defining the architecture (Memory, Planner, etc.)
│   └── [modules]/      # Concrete implementations of the interfaces (e.g., agents, memory)
└── tests/              # Pytest unit and integration tests
```

## Installation & Development Setup

We use `uv` for lightning-fast dependency management and virtual environments.

1. **Install `uv`**:
   - Unix/macOS: `curl -LsSf https://astral.sh/uv/install.sh | sh`
   - Windows (PowerShell): `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`

2. **Clone the Repository**:
   ```bash
   git clone https://github.com/your-org/AGI.git
   cd AGI
   ```

3. **Initialize Environment**:
   ```bash
   make setup
   ```
   This will create a virtual environment (`.venv`) and install `jagi` in editable mode with development tools.

4. **Run Verification**:
   ```bash
   make check
   ```
   Runs `ruff` (linting/formatting), `mypy` (strict type-checking), and `pytest`.

## Research & Experiment Workflow

### Research Workflow
1. Identify an open problem in `docs/theory/open_questions.md`.
2. Formulate a hypothesis and add it to `docs/theory/hypothesis_backlog.md`.
3. Propose an experiment and track it in `docs/research/experiment_backlog.md`.

### Experiment Workflow
1. Write a formal design document for the experiment.
2. Implement the required concrete modules in `src/jagi/`.
3. Create new configuration files in `configs/`.
4. Write the execution script in `experiments/` using `jagi.core.tracking` to log results to `runs/`.
5. Execute and document the results.

## Documentation Links
- [JAGI Intelligence Definition](docs/theory/intelligence.md)
- [First Principles](docs/theory/first_principles.md)
- [Design Principles](docs/theory/design_principles.md)
- [Experiment Backlog](docs/research/experiment_backlog.md)

## Roadmap
- [x] Phase 1: Foundational Research Analysis
- [x] Phase 2: Theory Formation
- [x] Phase 3: Infrastructure Setup (jagi)
- [ ] **Current:** Phase 4: Experiment 001 Execution (Bounded Working Memory)
- [ ] Phase 5: Experiment 002 Execution (Surprise-Gated Memory)
