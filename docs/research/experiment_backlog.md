# Experiment Backlog

Every future experiment on the `jagi` platform must be tracked here with a unique ID, ensuring scientific rigor and traceability.

---

## EXP-001: Working Memory Ablation
**Objective:** Determine if an explicit Working Memory module improves long-horizon task success compared to a raw sliding context window.
**Hypothesis Being Tested:** HYP-001 (Modular Working Memory vs. Context Window)
**Required Modules:** `Agent`, `WorkingMemory`, `DummyPlanner`
**Success Metrics:** 
- Task success rate on a multi-step text-based environment (e.g., ALFWorld subset).
- Total tokens consumed.
**Expected Outcomes:** The modular memory agent will achieve equal or better success rates using significantly fewer tokens than the baseline context-window agent.
**Current Status:** PLANNED

## EXP-002: Surprise-Gated Memory Storage
**Objective:** Evaluate the efficiency of filtering Episodic Memory writes using prediction error.
**Hypothesis Being Tested:** HYP-002 (Prediction Error as a Memory Gate)
**Required Modules:** `WorldModel` (for prediction), `Critic` (for error calculation), `EpisodicMemory`
**Success Metrics:**
- Memory size (number of records stored).
- Retrieval accuracy (precision/recall of relevant facts for future tasks).
**Expected Outcomes:** The surprise-gated agent will store 80% fewer memories while maintaining a statistically equivalent task success rate to an agent that stores every step.
**Current Status:** PLANNED

## EXP-003: Vector Workspace Communication
**Objective:** Test if modules can coordinate tasks by passing continuous embeddings instead of text.
**Hypothesis Being Tested:** HYP-003 (Continuous Vector Workspace)
**Required Modules:** `VectorPlanner`, `VectorCritic`, custom projection layers.
**Success Metrics:**
- Loss of information across module boundaries.
- Task completion time.
**Expected Outcomes:** Reduced latency and higher retention of nuance, provided the projection layers are trained correctly.
**Current Status:** PARKED (Pending hardware/compute availability)

## EXP-004: Explicit World Model vs. Implicit Planning
**Objective:** Compare an agent that simulates rollouts in an isolated World Model against an agent that relies on standard Chain-of-Thought planning.
**Hypothesis Being Tested:** HYP-004 (Independent Explicit World Model)
**Required Modules:** `WorldModel` (Text-based transition simulator), `MCTSPlanner` (Monte Carlo Tree Search over text states).
**Success Metrics:**
- Task success rate on novel physical reasoning puzzles.
- Calibration error (does the agent correctly predict when it will fail?).
**Expected Outcomes:** The explicit MCTS + World Model agent will vastly outperform standard CoT on tasks requiring look-ahead and backtracking.
**Current Status:** PLANNED
