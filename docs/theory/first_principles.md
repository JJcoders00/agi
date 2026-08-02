# Fundamental First Principles

This document extracts the fundamental computational principles of intelligence that appear repeatedly across neuroscience, cognitive science, and machine learning. These principles form the theoretical foundation of the JAGI architecture.

## 1. The Principle of Predictive Processing
**Explanation:** The brain is not a passive receiver of sensory input; it is a proactive prediction engine. It constantly generates top-down hypotheses about the world and updates its internal model based entirely on bottom-up prediction errors (surprise).
**Evidence:** The hierarchical structure of the neocortex; success of self-supervised learning (next-token prediction, masked auto-encoding) in LLMs.
**Competing Viewpoints:** Pure Reinforcement Learning, which argues that behavior is shaped purely by external scalar rewards rather than internal prediction errors.
**Unresolved Questions:** How can predictive coding be scaled to replace backpropagation entirely in artificial neural networks?

## 2. The Principle of Bounded Working Memory
**Explanation:** Conscious reasoning (System 2) operates over a highly restricted, capacity-limited workspace. This forces the brain to drastically compress sensory data into abstract, high-level representations (chunking) before manipulating them.
**Evidence:** Miller's Law (7±2 items); the Global Workspace Theory of consciousness; the computational expense of quadratic attention mechanisms over infinite context windows.
**Competing Viewpoints:** Infinite Context Windows in LLMs, which suggest that if compute allows, the network should attend to all historical tokens equally.
**Unresolved Questions:** What is the exact routing mechanism that decides which continuous vectors are "salient" enough to enter the working memory bottleneck?

## 3. The Principle of Dual-System Memory Consolidation
**Explanation:** Memory must be separated into a fast, episodic system (Hippocampus) that records single-shot events, and a slow, semantic system (Neocortex) that integrates these events into generalized rules over time.
**Evidence:** Patient HM (loss of hippocampus prevented new episodic memories but spared old semantic ones); the phenomenon of catastrophic forgetting in standard neural networks.
**Competing Viewpoints:** End-to-end monolithic learning, where all parameters are updated uniformly on every forward pass.
**Unresolved Questions:** What governs the consolidation threshold? How does the brain replay experiences offline (dreams) to update the semantic weights without destroying them?

## 4. The Principle of Counterfactual Simulation (World Modeling)
**Explanation:** Intelligent agents do not learn exclusively by trial and error in the physical world (which is slow and fatal). They learn by building an internal simulation of the world's physics and running counterfactuals ("if I do X, what happens?").
**Evidence:** Mental rotation tasks in humans; the success of AlphaZero (MCTS) and Dreamer (Latent World Models) in RL.
**Competing Viewpoints:** Model-Free RL, which maps observations directly to actions without learning the environmental dynamics.
**Unresolved Questions:** How can an agent prevent its internal world model from hallucinating or experiencing latent state collapse during very long simulation rollouts?

## 5. The Principle of Intrinsic Motivation (Curiosity)
**Explanation:** In the absence of external goals, intelligent systems are driven to explore environments that maximize their learning progress (reducing uncertainty).
**Evidence:** Infant play; the Free Energy Principle.
**Competing Viewpoints:** The Reward Hypothesis, which states that all goals can be framed as maximizing an external scalar reward.
**Unresolved Questions:** How do we mathematically formulate "interestingness" to prevent the agent from staring at pure white noise (which has maximum entropy/unpredictability)?
