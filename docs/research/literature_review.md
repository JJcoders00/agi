# AGI Literature Review and Major Ideas

This document analyzes the major ideas extracted from the three foundational AGI research reports (ChatGPT's AES Architecture, Gemini's Deep Research Survey, and Claude's Experimental Roadmap). The focus is on extracting these ideas as hypotheses for our own research, detailing why they succeed or fail, and identifying opportunities for novel AGI theories.

## 1. Neuro-Symbolic Integration (Dual-Process Cognition)
**Explanation:** Combining continuous, differentiable neural networks (System 1: fast pattern recognition, perception) with discrete symbolic logic (System 2: slow, deliberative reasoning, causal inference).
**Why it succeeds:** Solves the hallucination and logical extrapolation failures of pure deep learning. By routing neural embeddings into a symbolic workspace (like Vector Symbolic Architectures or Knowledge Graphs), the agent can verify facts and perform exact arithmetic or multi-step logic.
**Limitations:** The "symbol grounding problem" at the interface. Converting continuous vectors to discrete symbols often loses vital gradient information, context, and nuance.
**Unanswered Questions:** How can we backpropagate efficiently through a discrete symbolic domain-specific language? What is the optimal topological routing between the neural and symbolic systems?
**Opportunities:** Creating a truly differentiable knowledge graph or a continuous attractor network that natively supports symbolic operations (Multiply-Add-Permute) without requiring a hard discrete bottleneck.
**New Research Hypothesis:** *Differentiable Vector Symbolic Routing*: If we implement a Vector Symbolic Architecture (VSA) as the explicit routing layer between perception and action, we can achieve exact logical reasoning without losing end-to-end differentiability.

## 2. Predictive Processing and Active Inference (Free Energy Principle)
**Explanation:** The brain acts as a hierarchical prediction machine, constantly minimizing the mismatch (prediction error) between top-down expectations and bottom-up sensory input. Active Inference extends this to action: agents act to change the world to match their predictions, mathematically formalized as minimizing Expected Free Energy (balancing pragmatic goal-seeking with epistemic information-seeking).
**Why it succeeds:** Provides a unified, biologically plausible objective function that naturally balances exploration (curiosity) and exploitation (survival) without requiring arbitrary external reward functions.
**Limitations:** Computationally intractable for deep time horizons in continuous spaces. Exact calculation of Expected Free Energy across large state spaces requires massive approximations.
**Unanswered Questions:** How do we scale predictive coding hierarchies to the size of modern Transformers? How do we perform amortized inference efficiently over long planning horizons?
**Opportunities:** Replacing standard backpropagation with local, Hebbian-like predictive coding updates. This could allow for continuous, online learning at the edge without catastrophic forgetting.
**New Research Hypothesis:** *Local Predictive Coding for Continual Learning*: If we replace global backpropagation with local predictive coding error minimization, the agent will exhibit zero catastrophic forgetting during online adaptation.

## 3. Complementary Learning Systems (Hierarchical Memory)
**Explanation:** Inspired by the mammalian brain (Hippocampus + Neocortex), this idea separates memory into a fast, single-shot episodic buffer (for raw trajectories) and a slow, consolidating semantic store (for abstractions and schemas).
**Why it succeeds:** Directly addresses catastrophic forgetting. The fast buffer prevents new data from destroying old weights, while offline replay slowly integrates knowledge into the core model.
**Limitations:** Current artificial implementations struggle with dynamic routing. Searching over a lifetime of unpruned episodic memory leads to context pollution and retrieval hallucination.
**Unanswered Questions:** What is the artificial equivalent of dopaminergic gating? How does the agent decide *what* to consolidate and *what* to forget?
**Opportunities:** Implementing a dedicated "Metacognitive Critic" that grades episodic traces, only sending high-surprise or high-value trajectories to the slow consolidation loop (e.g., via periodic LoRA updates).
**New Research Hypothesis:** *Surprise-Gated Memory Consolidation*: If episodic consolidation is gated by the World Model's prediction error (surprise), the agent will learn causal schemas faster and with less parameter saturation than uniform consolidation.

## 4. Open-Ended Evolutionary Curricula
**Explanation:** AGI cannot be achieved via static datasets. It requires an open-ended curriculum (like MAP-Elites or POET) that continuously generates novel challenges situated exactly at the agent's current competence frontier.
**Why it succeeds:** Escapes local optima and naturally prevents reward hacking. Promotes the discovery of highly diverse, creative strategies (Quality-Diversity).
**Limitations:** Computationally ruinous. Simulating thousands of parallel environments to evaluate evolutionary fitness is currently impractical for massive neural architectures.
**Unanswered Questions:** Can we perform Quality-Diversity search *internally* within the agent's hallucinated World Model rather than in the physical environment?
**Opportunities:** Using a generative world model to simulate counterfactual evolutionary niches, allowing the agent to "evolve" strategies in its head (Internal Quality-Diversity).
**New Research Hypothesis:** *Latent Space Evolution*: If we run an evolutionary algorithm (e.g., MAP-Elites) purely over the latent action trajectories within a learned World Model, the agent will discover robust zero-shot solutions to out-of-distribution physical tasks.

## 5. Modular Orchestration vs. Monolithic Scaling
**Explanation:** Rather than a single massive Transformer, the mind is a society of specialized, swappable modules (Perception, Working Memory, Planner, Critic) coordinated by a thin orchestrator or global workspace.
**Why it succeeds:** Allows for ablation, interpretability, and the explicit injection of algorithms (e.g., Monte Carlo Tree Search for planning) where pure neural networks fail.
**Limitations:** The communication bottleneck between modules. If modules only communicate via text/JSON (as in current LLM agents), they lose the high-bandwidth latent communication present in the brain.
**Unanswered Questions:** How do modules develop their own intrinsic motivations while serving the global orchestrator? Can modules learn to communicate via continuous vectors rather than discrete text?
**Opportunities:** Designing a multi-agent internal architecture where modules compete for access to a central "Global Workspace," governed by a learned attention mechanism.
**New Research Hypothesis:** *Continuous Vector Workspace*: If independent cognitive modules communicate via a shared continuous vector space rather than discrete text tokens, the system will exhibit faster task transfer and fewer translation errors during hierarchical planning.
