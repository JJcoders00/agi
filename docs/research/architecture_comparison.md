# AGI Architecture Comparison

This document analyzes the common architectural components, recurring themes, and conflicting ideas found across the three AGI research reports.

## Common Architectural Components
Despite different approaches (theoretical neuroscience vs. pragmatism vs. deep learning critiques), all three reports converge on a remarkably similar modular structure for an AGI system. A monolithic network is universally rejected in favor of the following components:

1. **Perception/Normalization Layer (System 1)**
   - Responsible for compressing raw, high-dimensional sensory data into normalized latent representations or discrete symbols.
   - Claude's report calls this the "Perception Layer"; Gemini calls it "Neural Encoders"; ChatGPT calls it the "Generative World Model / Continuous Attractors".
   
2. **Working Memory (Short-Term Buffer)**
   - A bounded workspace holding current goals, recent context, and salient facts. It is explicitly separated from the model's weights.
   - Required for temporal credit assignment and maintaining state across a single episode without relying solely on a sliding context window.

3. **Long-Term Memory (LTM) & Consolidation**
   - Universally divided into two mechanisms:
     - **Episodic Store**: Fast, single-shot recording of events (e.g., Vector Database or Hippocampal buffer).
     - **Semantic Store / Weights**: Slow consolidation of facts and schemas (e.g., Knowledge Graph, Neocortical Sieve, or periodic LoRA fine-tuning).

4. **World Model (Simulation Engine)**
   - An internal dynamics model used to simulate counterfactual actions ("if I do X, Y happens") without executing them in the real world.
   - Crucial for sample efficiency and safe planning.

5. **Planner / Deliberation (System 2)**
   - Explicit, multi-step reasoning algorithms (MCTS, ReAct, Graph Search, Logic Solvers) that operate over the Working Memory and query the World Model.

6. **Critic / Metacognition (Self-Model)**
   - Evaluates the success of actions, calculates prediction errors (surprise), and tracks the agent's confidence/calibration.
   - Essential for intrinsic motivation and deciding *when* to deliberate vs. react.

7. **Action / Embodiment Interface**
   - The strict boundary where internal plans are translated into physical or digital execution (tool use, motor control).

## Conflicting Ideas & Divergent Paradigms

While the modules are agreed upon, *how* they are implemented and trained is heavily contested:

### 1. Representation: Dense Vectors vs. Explicit Graphs
- **The Conflict:** Gemini's GMCS and parts of the NSIA propose building explicit, discrete Knowledge Graphs where concepts are strictly symbolic nodes. Claude relies on open-weight LLMs (dense vectors) for representation. ChatGPT's AES suggests Vector Symbolic Architectures (dense vectors that behave algebraically like symbols).
- **Research Impact:** Do we force the AGI to build human-readable graphs, or do we rely on latent spaces and hope they remain structured?

### 2. Learning Mechanism: Global Backpropagation vs. Local Updates
- **The Conflict:** Deep Learning paradigms assume global backpropagation is necessary. ChatGPT's report (Predictive Processing) and Gemini's HPCA argue strongly against backpropagation, stating it is biologically implausible and causes catastrophic forgetting. They advocate for local, Hebbian-style prediction error minimization.
- **Research Impact:** Can an architecture entirely devoid of backpropagation achieve the feature-extraction quality of a Transformer?

### 3. The Objective Function: Reward vs. Free Energy
- **The Conflict:** Standard RL assumes the agent maximizes an external scalar reward. Active Inference (ChatGPT) and HPCA (Gemini) argue that there is no external reward; the agent's *only* objective is to minimize Variational Free Energy (surprise/prediction error).
- **Research Impact:** This fundamentally changes the training loop. Instead of RL algorithms (PPO), the system uses variational inference.

### 4. Development: Static Training vs. Evolutionary/Open-Ended Curricula
- **The Conflict:** Current paradigms train a model and deploy it. The evolutionary approaches (EMLA in Gemini, Open-Ended Autopoiesis in ChatGPT) argue that the architecture and curriculum must evolve dynamically alongside the agent.
- **Research Impact:** Requires vastly different infrastructure—a static benchmark suite is insufficient; we need procedural generation of infinite tasks.

## Conclusion for our AGI Research Platform
Because these conflicts exist, our `jagi` platform must remain utterly agnostic.
- We must be able to swap an LLM-based Planner (dense vectors) with a Symbolic Logic Planner (discrete graphs).
- We must be able to swap an RL-based Critic with an Active Inference Critic (minimizing surprise).
- We must support both global weight updates (LoRA consolidation) and episodic vector storage.
