# Open Problems and Limitations in AGI Research

This document synthesizes the critical limitations, failure modes, and open research questions identified across the three AGI reports. These represent the frontiers where our `jagi` platform should focus its experiments.

## 1. The Catastrophic Forgetting and Continual Learning Problem
Current neural networks are static; updating their weights on new data overwrites old capabilities.
- **Limitation:** AGI requires lifelong, online adaptation without returning to a datacenter for full retraining.
- **Open Problem:** How can we achieve "true forward transfer" (learning a new task improves performance on future tasks) while guaranteeing zero catastrophic forgetting?
- **Current Hacks:** Elastic Weight Consolidation, Experience Replay, or freezing weights and relying entirely on a vector database (RAG). None are biologically comparable.

## 2. The Symbol Grounding and Interface Problem
Neuro-symbolic AI seeks to combine the perceptual robustness of neural nets with the logical exactness of symbolic systems.
- **Limitation:** When converting a continuous vector into a discrete symbol (e.g., classifying a pixel cluster as "dog"), gradient information is destroyed. The system becomes non-differentiable at the boundary.
- **Open Problem:** How do we algorithmically decouple perception from causal inference without losing continuous gradient information across the cognitive divide?

## 3. Computational Tractability of Predictive Processing and Active Inference
Active Inference provides the most rigorous, biologically plausible objective function (minimizing Expected Free Energy).
- **Limitation:** Calculating Expected Free Energy over deep time horizons in continuous state spaces requires intractable integrals.
- **Open Problem:** How do we scale these hierarchical generative models via amortized inference and deep neural network approximations without losing their theoretical guarantees?

## 4. The Sim-to-Real Gap and Embodiment
True intelligence may require physical embodiment to ground semantics and learn physics natively.
- **Limitation:** Policies learned in pristine software simulations fail drastically when deployed on physical hardware due to friction, noise, and latency.
- **Open Problem:** Is disembodied AGI (like text-only LLMs) fundamentally limited in its causal understanding of the universe? Must the cognitive architecture inherently support sensorimotor contingencies?

## 5. Hallucination and Latent State Collapse in World Models
Agents use internal World Models to simulate actions and plan ahead.
- **Limitation:** In chaotic or out-of-distribution environments, small inaccuracies in the learned transition model compound exponentially. The hallucinated future collapses into noise or diverges wildly from physical reality.
- **Open Problem:** How do we maintain causal fidelity and temporal coherence over extremely long hallucinated horizons without the latent state degrading?

## 6. The Context Pollution of Unbounded Memory
Lifelong agents will accumulate billions of episodic memory traces.
- **Limitation:** Similarity-based retrieval (e.g., standard cosine similarity in vector databases) fails over long lifetimes, causing severe context pollution. The agent retrieves irrelevant or outdated memories that match textually but not causally.
- **Open Problem:** What is the mechanism for dynamic topological indexing, forgetting, and memory pruning? How does the agent compress thousands of episodes into a single abstract rule?

## 7. Auto-evaluation and the Measurement Problem
As models approach human intelligence, evaluating them becomes profoundly difficult.
- **Limitation:** Standard benchmarks (MMLU) are static and easily memorized. LLM-as-a-judge is a noisy, biased proxy.
- **Open Problem:** How do we design an adversarial, open-ended evaluation harness that accurately measures *genuine generalization* and *sample efficiency* rather than memorized pattern matching?

## 8. Goal Synthesis and Intrinsic Motivation
Current AI only optimizes what humans tell it to optimize.
- **Limitation:** Pure reward-driven RL suffers from specification gaming and wireheading. It lacks the internal drives required for autonomous survival and open-ended cognitive development.
- **Open Problem:** How do we program distributed systems to autonomously synthesize their own goals, driven by intrinsic motivations like curiosity or autopoiesis, without risking uncontrollable value drift?
