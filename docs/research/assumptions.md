# Assumptions in Current AI Systems

To discover new AGI architectures, we must first unearth and critically examine the assumptions that the current deep learning paradigm takes for granted. Many of these assumptions are likely false or insufficient for genuine AGI.

## 1. Prevailing Assumptions in Modern AI

*   **The Scaling Hypothesis:** Intelligence emerges automatically as a function of compute, parameter count, and dataset size. Bigger is always better.
*   **The Data Assumption:** Intelligence can be learned passively from static, offline datasets (e.g., scraping the entire internet).
*   **The Architecture Assumption:** The Transformer's global attention mechanism and feedforward MLP blocks are close to optimal for all cognitive tasks.
*   **The Representation Assumption:** High-dimensional dense vectors (embeddings) are sufficient to capture all causal, logical, and semantic meaning. Explicit symbols are obsolete.
*   **The Objective Assumption:** Next-token prediction (or masked auto-encoding) is a sufficient objective function to learn a robust, causal world model.
*   **The Modularity Assumption (Fodorian):** Intelligence is best built as a single, monolithic, end-to-end differentiable black box, rather than interacting specialized modules.

## 2. Weak Assumptions That Must Be Challenged

1.  **The Scaling Hypothesis is weak.** We are approaching the limits of available human-generated text, and returns on scale are diminishing. Biological brains operate on ~20 watts and learn language from vastly less data.
2.  **Next-token prediction is weak.** It learns statistical correlations and surface-level syntax, but struggles to learn deep causal physics or exact logic without hallucination. It is interpolative, not extrapolative.
3.  **Passive learning is weak.** True cognitive development requires *active* interventions in the environment to discover causality (as described by Judea Pearl's calculus).
4.  **Monolithic end-to-end training is weak.** It suffers from catastrophic forgetting and lacks the architectural separation needed for working memory, long-term consolidation, and System 2 deliberation.

## 3. Assumptions That Deserve Rigorous Testing

Our research platform (`jagi`) is designed specifically to test the following counter-assumptions:

### Testable Assumption A: Separation of Memory
*Hypothesis:* Intelligence requires the physical/architectural separation of working memory, episodic memory, and semantic weights. A single weight matrix cannot handle both rapid learning and long-term stability.

### Testable Assumption B: Explicit Deliberation
*Hypothesis:* Reasoning cannot be solved by simply adding layers to a feedforward network. It requires a distinct architectural loop (System 2) that can pause, simulate, backtrack, and perform logic independent of perception.

### Testable Assumption C: Intrinsic Motivation
*Hypothesis:* General intelligence cannot emerge from supervised labels or sparse external rewards. It requires intrinsic objective functions like prediction error minimization (surprise) or empowerment.

### Testable Assumption D: Modularity
*Hypothesis:* A heterogeneous architecture composed of independently operating modules (a society of mind) communicating via a central workspace will outperform a homogeneous monolithic network on transfer learning and out-of-distribution tasks, at matched compute.
