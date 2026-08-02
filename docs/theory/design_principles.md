# JAGI Engineering Design Principles

Based on the theoretical first principles and the shortcomings of modern deep learning, every future module implemented in the JAGI platform must adhere to the following engineering design principles.

## 1. Strict Modularity (The Society of Mind)
No monolithic networks. The architecture must be explicitly divided into functional components: Perception, Working Memory, Episodic Memory, World Model, Planner, and Critic.
* **Why:** Monoliths suffer from catastrophic forgetting and are uninterpretable black boxes. Modularity allows us to ablate, swap, and formally verify individual cognitive algorithms.
* **Rule:** Modules must communicate via well-defined interfaces (`jagi.core`) and never directly mutate each other's internal state.

## 2. Separation of State and Weights
An agent's current context, episodic memories, and active goals must exist structurally separated from the neural network's parameter weights.
* **Why:** Updating weights via backpropagation is too slow for single-shot learning and causes catastrophic forgetting. 
* **Rule:** Use external vector databases or explicit memory buffers for episodic storage. Weight updates should be reserved for slow, offline consolidation (semantic learning).

## 3. Explicit Deliberative Reasoning (System 2)
The platform must support algorithms that can "pause and think." A single forward pass through a neural network (System 1) is insufficient for exact logic, planning, and causal deduction.
* **Why:** Feedforward prediction hallucinates when extrapolating. Look-ahead search (like MCTS) grounds the policy in simulated reality.
* **Rule:** The `Planner` module must be capable of executing multi-step search algorithms (e.g., Tree of Thoughts, Graph Search) by repeatedly querying the `WorldModel` *before* outputting an action to the environment.

## 4. Agnosticism to Representation
The platform must remain agnostic to how data is represented internally. We must be able to swap discrete symbolic graphs with continuous dense vectors.
* **Why:** The debate between Neuro-Symbolic AI and Connectionism is unresolved. We must support both to find the optimal hybrid.
* **Rule:** Abstract interfaces must use generic typing (`Any`, `Dict`) for internal state, allowing a `Planner` to operate on either text tokens, discrete symbols, or continuous embeddings.

## 5. Intrinsic Objective Functions
Agents should not require task-specific reward engineering to learn.
* **Why:** Reward hacking is inevitable, and physical reality does not provide scalar rewards.
* **Rule:** Implement intrinsic motivations (e.g., Prediction Error Minimization, Information Gain) in the `Critic` module to drive exploration independently of environmental rewards.

## 6. Reproducibility First
AGI is a scientific endeavor, not just an engineering one. Negative results are as important as positive ones.
* **Why:** We need to know *why* an architecture fails to rule out bad hypotheses.
* **Rule:** Every run must be tracked (via `ExperimentTracker`), logging all hyperparameters, prompts, and random seeds. Randomness must be deterministically seeded.
