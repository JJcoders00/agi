# Design Study: JAGI Workspace Algorithms

This document permanently logs the analysis of baseline workspace selection strategies and the initial formulation of SGTM and CIB, which eventually informed JAGI-001.

## 1. Analysis of Existing Strategies

| Strategy | Computational Complexity | Cognitive Assumption | Strengths & Weaknesses | Where it Fails |
| :--- | :--- | :--- | :--- | :--- |
| **FIFO (First In, First Out)** | $O(1)$ | Intelligence is purely a function of immediate recency. | **+** Zero overhead.<br>**-** Blind to semantic importance. | Fails in long-horizon environments (TreasureMaze) because early clues are evicted before they are needed. |
| **Goal Similarity (Embeddings)** | $O(N \cdot d)$ | Relevance is defined purely by semantic distance to the goal string. | **+** Good for explicit information retrieval.<br>**-** Fails at abstract/latent dependencies. | Fails when a necessary item ("silver key") has low semantic cosine similarity to the ultimate goal ("escape maze"). |
| **LLM Scoring / Reflection** | $O(N)$ LLM calls | High-level reasoning is required to evaluate the utility of every memory. | **+** Highest accuracy for complex dependencies.<br>**-** Prohibitively slow and expensive. | Fails on scale. Evaluating every new observation with a full LLM call bottlenecks the cognitive cycle. |
| **Prediction Error (Surprise)** | $O(M)$ model eval | Intelligence prioritizes anomalies; predictable states don't need to be consciously held. | **+** Extremely token efficient.<br>**-** Requires a well-calibrated forward model. | Fails if the environment is highly stochastic (noisy), filling the workspace with irrelevant "surprises." |

## 2. Early Proposals (Pre-JAGI-001)

### Proposal A: Surprise-Gated Topological Memory (SGTM)
**Intuition:** Only store observations that significantly violate the World Model's forward prediction, OR observations that form a critical structural bottleneck (e.g., a locked door).

### Proposal B: Causal-Impasse Backchaining (CIB)
**Intuition:** Leave the workspace empty. When the agent hits a Causal Impasse, trigger a WorkspaceManager interrupt to query episodic memory for the missing causal link and load only that chunk.
