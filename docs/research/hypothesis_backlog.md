# Hypothesis Backlog

This document maintains a prioritized list of specific, testable research hypotheses for the `jagi` platform. Each hypothesis represents a potential departure from standard deep learning paradigms.

---

## HYP-001: Modular Working Memory vs. Context Window
**Description:** Separating the context window into a bounded, salience-weighted Working Memory module will improve multi-step reasoning.
**Motivation:** Standard LLMs lose focus and suffer from the "lost in the middle" phenomenon as context grows. Human working memory holds ~7 chunks, forcing extreme abstraction.
**Expected Benefit:** Higher task success rate on long-horizon tasks and lower token/compute cost.
**Risk:** The heuristic used to score "salience" might discard crucial information.
**Difficulty:** Low
**Required Experiments:** EXP-001
**Status:** BACKLOG

## HYP-002: Prediction Error (Surprise) as a Memory Gate
**Description:** Using the World Model's prediction error to decide whether to save a state to Long-Term Memory (LTM) is more efficient than saving all states uniformly.
**Motivation:** The brain does not remember everything. We remember what violates our expectations (surprise).
**Expected Benefit:** Drastic reduction in LTM context pollution; faster retrieval of causally relevant memories.
**Risk:** The World Model may be poorly calibrated initially, leading to noisy gating.
**Difficulty:** Medium
**Required Experiments:** EXP-002
**Status:** BACKLOG

## HYP-003: Continuous Vector Workspace (Latent Communication)
**Description:** If independent cognitive modules (Planner, Critic, Memory) communicate via a shared continuous vector space rather than discrete text strings, translation errors and hallucination rates will drop.
**Motivation:** Current agent frameworks string LLM calls together with text. This is a massive information bottleneck compared to neural pathways.
**Expected Benefit:** Faster inference, richer context sharing between modules.
**Risk:** Requires training/fine-tuning an alignment projection between the modules; cannot be done zero-shot with off-the-shelf APIs.
**Difficulty:** High
**Required Experiments:** EXP-003
**Status:** PARKED (Requires compute for fine-tuning)

## HYP-004: Independent Explicit World Model Simulation
**Description:** An architecture with a dedicated, structurally separate World Model (trained only to predict next states) will outperform a monolithic LLM that tries to plan and act simultaneously.
**Motivation:** Separating "what will happen" from "what I should do" prevents the policy from polluting the physics model.
**Expected Benefit:** Better zero-shot planning in novel environments.
**Risk:** The World Model might suffer from compounding errors during deep rollouts (hallucination).
**Difficulty:** Medium-High
**Required Experiments:** EXP-004
**Status:** BACKLOG

## HYP-005: Hybrid Neuro-Symbolic Graph Memory
**Description:** Storing consolidated semantic memory as an explicit Knowledge Graph (where nodes are dense vectors and edges are logical relations) allows for exact logical queries while maintaining semantic fuzziness.
**Motivation:** Vector databases (RAG) fail at multi-hop logical queries. Pure symbolic graphs fail at fuzzy matching.
**Expected Benefit:** Near 100% accuracy on multi-step deductive reasoning tasks over stored facts.
**Risk:** Graph updating mechanisms are complex and error-prone.
**Difficulty:** High
**Required Experiments:** TBD
**Status:** BACKLOG
