# Research Priorities

This document ranks the future research directions for the JAGI project. The priorities are based on a matrix of scientific importance, implementation difficulty, and expected impact.

## Rank 1: Modular Working Memory vs. Context Scaling
* **Scientific Importance:** High (Tests the fundamental assumption that infinite context is necessary).
* **Implementation Difficulty:** Low
* **Computational Cost:** Low
* **Expected Impact:** Massive reduction in compute; elimination of the "lost in the middle" phenomenon.
* **Dependencies:** None.
* **Rationale:** This is the lowest-hanging fruit. If we can prove that a bounded, explicitly managed working memory outperforms a massive context window on reasoning tasks, we invalidate a core assumption of the LLM scaling paradigm.

## Rank 2: Surprise-Gated Episodic Memory
* **Scientific Importance:** High (Tests intrinsic motivation as a memory filter).
* **Implementation Difficulty:** Medium
* **Computational Cost:** Low
* **Expected Impact:** Orders of magnitude reduction in vector database size and retrieval latency.
* **Dependencies:** Requires a functional World Model (to calculate prediction error/surprise).
* **Rationale:** Standard RAG systems store everything. Proving that an agent should only remember its prediction errors is a massive leap toward biological plausibility.

## Rank 3: Explicit World Model Simulation for Planning
* **Scientific Importance:** Critical (Tests System 2 deliberation vs. System 1 reaction).
* **Implementation Difficulty:** High (Requires integrating tree-search algorithms with generative models).
* **Computational Cost:** Medium (Inference time increases due to tree search).
* **Expected Impact:** Solving tasks that require backtracking, which currently break all standard Chain-of-Thought LLMs.
* **Dependencies:** Requires a functional World Model and Planner module.
* **Rationale:** Separating the environment simulator from the policy allows for safe, counterfactual planning—a hallmark of true intelligence.

## Rank 4: Local Predictive Coding vs. Backpropagation
* **Scientific Importance:** Critical (Challenges the core mechanism of deep learning).
* **Implementation Difficulty:** Extreme (Requires writing custom autograd/training loops).
* **Computational Cost:** High (Training from scratch).
* **Expected Impact:** Solving catastrophic forgetting entirely.
* **Dependencies:** N/A
* **Rationale:** While scientifically profound, this requires abandoning standard frameworks (PyTorch abstractions) and building custom learning algorithms. It should be attempted only after the higher-level architectural tests are complete.

## Rank 5: Latent Vector Communication
* **Scientific Importance:** High (Eliminates the text bottleneck in agent societies).
* **Implementation Difficulty:** High (Requires training projection layers between independent models).
* **Computational Cost:** High (Fine-tuning required).
* **Expected Impact:** Faster module-to-module communication and less translation hallucination.
* **Dependencies:** Requires multiple mature, fine-tuned modules.
* **Rationale:** A great optimization, but we must first prove that modularity works at all using text as the interface.
