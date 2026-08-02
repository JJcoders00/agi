# Definition of Intelligence for JAGI

To build Artificial General Intelligence (AGI), we must establish a precise, operational definition of what intelligence is. This document outlines a rigorous working definition tailored for engineering, comparing it against historical viewpoints.

## 1. Comparing Existing Definitions

### The Universal AI Definition (AIXI / Legg & Hutter)
* **Definition:** Intelligence is an agent's ability to achieve goals in a wide range of environments, formalizing the expected reward.
* **Strengths:** Mathematically rigorous and provides a theoretical upper bound for rationality (Solomonoff Induction).
* **Weaknesses:** Uncomputable in practice. Furthermore, it assumes an external reward signal is always present, which is false for biological intelligence (which relies heavily on intrinsic motivation).

### The Psychometric Definition (Spearman's *g* / ARC-AGI)
* **Definition:** Intelligence is a general cognitive ability measurable by tasks that require abstraction, logic, and reasoning outside of rote training data.
* **Strengths:** Easily testable via standardized benchmarks; distinguishes between fluid (novel) and crystallized (learned) intelligence.
* **Weaknesses:** Highly descriptive but completely non-prescriptive. It tells us *how to test* intelligence, but offers zero insight into the *computational mechanisms* required to build it.

### The Active Inference Definition (Friston)
* **Definition:** Intelligence is the capacity of a system to maintain its boundaries and survive by minimizing the difference (surprise/free energy) between its internal world model and sensory inputs.
* **Strengths:** Biologically plausible, naturally balances exploration vs. exploitation without arbitrary reward functions.
* **Weaknesses:** Computing exact free energy for high-dimensional, continuous state spaces is computationally intractable for deep planning horizons.

## 2. Our Proposed Working Definition

> **Intelligence is the computational capacity of a system to autonomously construct, maintain, and compress a causal model of its environment, and to use that model to adapt to novel, out-of-distribution situations with maximum sample efficiency, driven by the intrinsic minimization of prediction error.**

## 3. Why This Definition is Better for Engineering

This definition shifts the focus from **optimization of static benchmarks** to **causal adaptation and sample efficiency**. 

1. **Focuses on Mechanisms, Not Just Outcomes:** By explicitly demanding the construction of a "causal model," we dictate a necessary architectural component (a World Model).
2. **Rejects the Scaling Fallacy:** Emphasizing "maximum sample efficiency" directly combats the modern trend of brute-forcing intelligence with trillions of tokens. A true AGI must learn a novel concept from a handful of exposures, just like a human.
3. **Eliminates the Reward Bottleneck:** By anchoring the agent's drive in the "intrinsic minimization of prediction error" (surprise), we do not need to manually design scalar reward functions for every environment we wish to test. The agent is inherently curious and self-correcting.
4. **Highlights Out-Of-Distribution (OOD) Adaptation:** Standard deep learning interpolation is insufficient. The definition demands adaptation to *novel* situations, requiring explicit reasoning (System 2) rather than pattern matching (System 1).
