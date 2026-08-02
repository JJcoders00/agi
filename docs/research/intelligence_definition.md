# Defining Intelligence

Before building Artificial General Intelligence, we must define what we are trying to build. This document surveys scientific definitions of intelligence, compares them, and identifies their shortcomings in the context of engineering an AGI.

## 1. What is Intelligence?

Across cognitive science, biology, and computer science, intelligence is generally understood not as a single property, but as a system's capacity to interact with complex environments. It encompasses learning, reasoning, problem-solving, and adaptation. Crucially, "general" intelligence implies the ability to transfer skills across novel, vastly different domains without explicit retraining.

## 2. Scientific Definitions

### A. The Information-Theoretic / Universal AI Definition (Legg & Hutter)
*Definition:* Intelligence measures an agent's ability to achieve goals in a wide range of environments.
*Formalism:* AIXI, Solomonoff Induction.
*Focus:* Optimal behavior in computable environments, maximizing expected reward.

### B. The Biological / Active Inference Definition (Friston)
*Definition:* Intelligence is the capacity of a self-organizing system to maintain its structural and functional integrity (autopoiesis) in a changing environment by minimizing surprise.
*Formalism:* The Free Energy Principle; Variational Free Energy.
*Focus:* Survival, intrinsic motivation, and unifying perception with action.

### C. The Psychometric Definition (Spearman, Cattell)
*Definition:* Intelligence is a quantifiable cognitive capability (the *g* factor), divided into fluid intelligence (novel problem solving) and crystallized intelligence (accumulated knowledge).
*Formalism:* IQ tests, ARC-AGI benchmark.
*Focus:* Measurement of human cognitive abilities and analogical reasoning.

### D. The Embodied / Enactive Definition (Varela, Thompson)
*Definition:* Cognition and intelligence are deeply rooted in the body's interactions with the world; meaning is enacted through physical engagement.
*Formalism:* Morphological computation, dynamical systems theory.
*Focus:* Sensorimotor contingencies, situatedness, avoiding disembodied symbol-manipulation.

## 3. Comparison of Definitions

| Definition | Primary Drive | Key Strength | Key Weakness for AGI Engineering |
| :--- | :--- | :--- | :--- |
| **Universal AI (AIXI)** | Reward Maximization | Mathematically rigorous and theoretically optimal. | Uncomputable; assumes the environment can be perfectly modeled by Turing machines. |
| **Active Inference** | Surprise Minimization | Provides intrinsic motivation; biologically plausible. | Tractability; calculating exact free energy for continuous, high-dimensional spaces is extremely difficult. |
| **Psychometric** | Benchmark Optimization | Defines clear, measurable testing standards (like ARC). | Descriptive rather than prescriptive; doesn't provide the *algorithms* to build the mind. |
| **Embodied** | Environmental Coupling | Explains robust adaptability and physical common sense. | Difficult to simulate efficiently; sim-to-real gap prevents rapid software iteration. |

## 4. Shortcomings of Current Definitions

The major shortcoming in current AGI research is the over-reliance on the **Psychometric** and **Universal AI** definitions, leading to:
1. **The Benchmark Fallacy:** Believing that an LLM that passes a human bar exam possesses general intelligence, ignoring the fact that it required trillions of tokens to learn what a human learns in a fraction of the data.
2. **The Reward Maximization Trap:** Assuming that intelligence requires an external scalar reward. Humans and animals exhibit profound intelligence through play, curiosity, and survival drives, without external scorekeepers.

## 5. Toward a Working Definition for the `jagi` Project

For this research platform, we define AGI structurally and operationally, borrowing from Active Inference and Developmental Psychology:

> **General Intelligence is the capacity of a system to autonomously build, maintain, and update a causal world model, and to use that model to efficiently adapt to out-of-distribution novelties with sample efficiency comparable to biological organisms, driven by intrinsic motivations rather than external reward.**

This definition shifts our evaluation criteria away from *static benchmark scores* and toward *sample efficiency*, *continual learning*, and *causal adaptation*.
