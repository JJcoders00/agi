# EXP-001 Statistical Protocol

## Objective
To rigorously compare the cognitive performance of three memory architectures (Baseline, FIFO, and PCW) in environments requiring long-horizon dependency resolution.

## Experimental Design
- **Number of Episodes:** 100
- **Random Seeds:** Identical across all agents (e.g., seeds 1 to 100).
- **Environment:** `TreasureMazeEnv`
- **Benchmark Parameters:** Identical across all agents (e.g., memory_distance=15, branching_factor=3, misleading_clues=5).
- **Model Temperature:** 0.0 (Greedy decoding) to eliminate model stochasticity. All variance must come from the workspace algorithm.
- **Model:** Identical across all agents (e.g., `meta-llama/Llama-3-8B-Instruct` via LiteLLM).
- **Prompts:** Identical system prompts and basic instruction sets.

## Primary Metrics
1. **Task Success Rate:** Percentage of the 100 episodes successfully completed.
2. **Average Steps:** Mean number of steps to success (calculated only on successful episodes).
3. **Token Usage:** Mean total context tokens processed per episode.
4. **Workspace Occupancy:** Mean number of items in the workspace across steps.
5. **Memory Replacements:** Mean number of times an item was evicted and replaced in the workspace.
6. **Failure Categories:** Breakdown of failures into `timeout` (reasoning failure), `invalid_action` (reasoning failure), `infra_failure` (API/Model crash), `benchmark_failure` (generation crash).

## Secondary Metrics
1. **Average Reasoning Latency:** Time taken per action generation (seconds).
2. **Average Workspace Decision Time:** Time taken by the PCW scorers to route observations.
3. **Average Scorer Contributions:** Mean normalized score produced by each PCW signal across an episode.
4. **Average Retrieval Count:** If applicable, how many times the agent successfully recovered a deeply buried memory.

## Statistical Analyses
To determine if differences between Baseline, FIFO, and PCW are statistically significant, the following tests will be performed:

### 1. Success Rate Comparison
- **Test:** McNemar's test for paired nominal data (since seeds are identical across the three agents, the outcomes are paired).
- **Interpretation:** If $p < 0.05$, the difference in success rate is statistically significant.
- **Effect Size:** Odds ratio.

### 2. Average Steps Comparison
- **Test:** Paired Samples t-test (or Wilcoxon signed-rank test if data is non-normally distributed).
- **Interpretation:** If $p < 0.05$, the difference in path efficiency is statistically significant.
- **Effect Size:** Cohen's $d$.

### 3. Confidence Intervals
- 95% Confidence Intervals will be reported for all continuous metrics (Steps, Token Usage, Latencies) to estimate the true population mean.

## Reporting Rules
All experimental runs must output an automatic Markdown report into `runs/<timestamp>/` containing:
- Experiment objective and hypothesis
- Full configuration parameters
- Aggregated primary and secondary metrics
- Results of the statistical tests
- Interpretation guidelines
- Logged failure modes
- Execution traces (`.json`) and raw data (`.csv`) for independent verification
