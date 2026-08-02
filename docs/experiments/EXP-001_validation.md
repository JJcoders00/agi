# EXP-001 Validation & Statistical Plan

This document serves as the scientific validation protocol for EXP-001 (Bounded Working Memory vs. Unbounded Context). Before collecting any data, we must rigorously define our statistical methods, identify all confounding variables, and design our evaluation reports to ensure the results are scientifically meaningful.

## 1. Benchmark Review & Confounding Variables

To isolate the effect of *bounded working memory*, we must control for the following confounding variables:

1. **Model Randomness (Temperature):**
   * *Bias:* If the LLM generates actions stochastically, performance differences might stem from lucky rollouts rather than memory architecture.
   * *Control:* Set `temperature=0.0` (greedy decoding) for all models during the experiment to ensure deterministic generation given the same context.
2. **Prompt Differences:**
   * *Bias:* The Baseline Agent sees "Observation: X", while the Bounded Agent might see a different formatting due to the Workspace Manager.
   * *Control:* The exact string formatting of the prompt prefix and suffix must be structurally identical across all three agents. Only the *contents* of the history payload may differ.
3. **Maze Generation Bias:**
   * *Bias:* The procedural generation might accidentally create easier paths for one agent if evaluated sequentially.
   * *Control:* Generate exactly $N$ identical mazes using fixed seeds. Every agent must run the exact same set of $N$ mazes.
4. **Exploration Randomness:**
   * *Bias:* If an agent randomly guesses paths, it might stumble upon the treasure, obscuring reasoning ability.
   * *Control:* The `TreasureMazeEnv` is deterministic. Since `temperature=0.0`, the agent's path is a pure function of its policy and memory.
5. **Workspace Implementation Bias (Information Leakage):**
   * *Bias:* The `GoalSimilarityWorkspaceManager` might inject "clues" or meta-information into the prompt just by the way it filters.
   * *Control:* The WorkspaceManager must strictly filter existing strings; it is forbidden from appending metadata, summaries, or hidden hints to the chunks.

## 2. Statistical Plan

To ensure we are detecting a genuine effect rather than noise, we define the following statistical parameters:

* **Number of Episodes ($N$):** $N = 100$ independent maze seeds per agent.
* **Random Seeds:** Seeds 1000 to 1099 for environment generation.
* **Minimum Detectable Effect (MDE):** We aim to detect a 15% absolute difference in Success Rate.
* **Statistical Tests:**
  * *Primary:* McNemar's Test (for paired nominal data, comparing success/failure on the exact same mazes between two agents).
  * *Secondary:* Paired t-test or Wilcoxon signed-rank test for Average Token Usage and Execution Time.
* **Significance Threshold ($\alpha$):** 0.05.
* **Confidence Intervals:** 95% Clopper-Pearson intervals for Success Rates.

## 3. Evaluation Report Design

The `jagi.core.tracking` system will automatically compile the following summary table at the end of the experiment suite:

| Metric | BaselineAgent | FIFOWorkspaceAgent | DynamicWorkspaceAgent |
| :--- | :--- | :--- | :--- |
| **Success Rate (%)** | 0.0% | 0.0% | 0.0% |
| **Failure Rate (%)** | 0.0% | 0.0% | 0.0% |
| **Avg. Episode Length (Steps)**| 0.0 | 0.0 | 0.0 |
| **Avg. Token Usage (Total)** | 0 | 0 | 0 |
| **Avg. Workspace Occupancy** | N/A | 0.0 items | 0.0 items |
| **Memory Replacement Freq.** | 0.0 / step | 1.0 / step | 0.4 / step |
| **Execution Time (per episode)**| 0.0s | 0.0s | 0.0s |

### Failure Categories
Failures will be automatically parsed into:
1. *Timeout:* Reached maximum steps (100) without finding the treasure.
2. *Syntax Error:* Outputted an invalid action string.
3. *Looping:* Repeated the exact same sequence of 4 actions three times.

## 4. Visualization Design

The tracker will output the following plots to the `runs/EXP-001_{timestamp}/plots/` directory:

1. **Success Rate Comparison:** Bar chart with 95% error bars comparing the three agents.
2. **Token Usage Trajectory:** Line graph showing cumulative tokens consumed over episode steps (Baseline should be quadratic; Bounded should be linear).
3. **Workspace Occupancy Over Time:** Line graph showing how quickly the FIFO and Dynamic agents fill their capacity.
4. **Memory Replacement Heatmap:** Visualizing *when* in the episode the WorkspaceManager decided to evict items.
5. **Reasoning Timeline:** A Gantt chart tracing a single episode, showing exactly which observation was held in memory at which step.

## 5. Reproducibility Checklist

Every experiment run must satisfy this checklist before being published to the research log:
- [ ] `temperature` strictly set to 0.0.
- [ ] Git commit hash logged in the tracker.
- [ ] Environment seed list saved to `seeds.json`.
- [ ] Full configuration dumped via Hydra to `params.yaml`.
- [ ] Raw JSONL trajectories for every episode saved to disk.
- [ ] Hardware specs (CPU/GPU) logged.

---

## Conclusion & Recommendation

**Recommendation: NOT READY TO EXECUTE.**

While the statistical plan and reporting designs are rigorous, EXP-001 is not scientifically ready to execute for the following reason:

The current `TreasureMazeEnv` (implemented in Phase 7) is a basic placeholder. It does not actually guarantee that early clues are necessary to unlock late-game doors, nor does it procedurally generate a complex graph that prevents lucky random walks. If we run the experiment now, the agents might solve it trivially, violating the required Minimum Detectable Effect. 

**Required Action before Execution:** We must upgrade `TreasureMazeEnv` to guarantee a true long-horizon dependency (e.g., the key is spawned $D$ steps away from the door, requiring the agent to remember the key's location or hold it in memory while navigating a maze to the door). We also need to implement the automated Evaluation Report and Visualization generators in our tracker.
