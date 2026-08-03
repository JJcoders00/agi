# PCW Measurement Protocol

This document defines the strict measurement protocols for the Predictive Cognitive Workspace (JAGI-001) Signal Scorers. Every implementation must mathematically match this specification.

---

## 1. Goal Relevance Scorer

### Definition
Measures how closely an observation aligns with the current overarching goal.

### Purpose
To ensure that items that directly contribute to the goal are retained in the workspace, preventing distraction.

### Inputs
- `item` (str): The observation or thought being scored.
- `context` (dict): Must contain the `"goal"` (str) key.

### Outputs
- `score` (float): Range [0.0, 1.0].

### Mathematical Formula
Let $E(text)$ be the dense vector embedding of the text using a lightweight deterministic encoder (e.g., TF-IDF or static mock for testing).
$$Score = \max(0, \text{cosine\_similarity}(E(item), E(goal)))$$

For EXP-001 (without full embeddings to save overhead), a deterministic fallback is used:
$$Score = \frac{|W_{item} \cap W_{goal}|}{|W_{goal}|}$$
where $W$ is the set of non-stop words.

### Range
[0.0, 1.0]. 1.0 indicates exact semantic match. 0.0 indicates orthogonal.

### Assumptions
- The goal is stated explicitly and remains constant during the episode.
- Lexical overlap is a sufficient proxy for semantic relevance in text-based benchmarks.

### Failure Cases
- Fails if the goal and item use synonymous words but share no lexical overlap (when using the fallback).

### Computational Complexity
- $O(N + M)$ where $N$ and $M$ are the token lengths of the item and goal.

### Worked Example
- Goal: "find the golden key"
- Item: "You see a golden key."
- Overlap words: {"golden", "key"}. Goal words: {"find", "golden", "key"}.
- Score: 2 / 3 = 0.66

### Unit Tests
- `test_exact_match_yields_one()`
- `test_no_overlap_yields_zero()`
- `test_partial_overlap_yields_fraction()`

---

## 2. Surprise Scorer

### Definition
Measures how unpredicted or novel an observation is compared to the agent's recent history.

### Purpose
To capture the informational "shock" of an event, which biologically triggers workspace flushing and memory consolidation.

### Inputs
- `item` (str): The observation.
- `context` (dict): Workspace context.

### Outputs
- `score` (float): Range [0.0, 1.0].

### Mathematical Formula
For EXP-001, Surprise is triggered strongly by state transitions (entering a new room).
$$Score = 1.0 \text{ if item contains "You are in a" else } 0.1$$

*Note: Future implementations will use $1 - P(Observation | State)$, but this deterministic heuristic maps to the procedural benchmark graph traversal.*

### Range
[0.0, 1.0].

### Assumptions
- In TreasureMaze, the primary surprising events are room transitions.

### Failure Cases
- Treats returning to an old room as equally surprising as entering a new one.

### Computational Complexity
- $O(1)$ substring check.

### Worked Example
- Item: "You are in a vault." -> Score = 1.0
- Item: "You unlocked the door." -> Score = 0.1

### Unit Tests
- `test_room_transition_yields_one()`
- `test_static_observation_yields_low()`

---

## 3. Information Value Scorer

### Definition
Estimates the future cost of losing an observation versus recovering it later.

### Purpose
To retain highly critical keys (like the exact door requirement) that are expensive to rediscover.

### Inputs
- `item` (str): The observation.
- `context` (dict): Workspace context.

### Outputs
- `score` (float): Range [0.0, 1.0].

### Mathematical Formula
$$Score = 1.0 \text{ if } ("key" \in item \text{ or } "requires" \in item) \text{ else } 0.0$$

### Range
[0.0, 1.0].

### Assumptions
- In TreasureMaze, the only items with high recovery costs are keys and locks.

### Failure Cases
- Will blindly prioritize misleading clues ("rusty key") equally to real ones.

### Computational Complexity
- $O(1)$ substring check.

### Worked Example
- Item: "locked door requires golden key" -> Score = 1.0
- Item: "Exits lead to: 1, 2" -> Score = 0.0

### Unit Tests
- `test_key_yields_one()`
- `test_door_requirement_yields_one()`
- `test_generic_text_yields_zero()`

---

## 4. Causal Importance Scorer

### Definition
Measures whether an item directly resolves a known impasse or forms a causal chain to the goal.

### Purpose
Prioritizes information that unblocks the agent (e.g., finding the key when the door is known to be locked).

### Inputs
- `item` (str): The observation.
- `context` (dict): Workspace context containing past impasses if any.

### Outputs
- `score` (float): Range [0.0, 1.0].

### Mathematical Formula
$$Score = 0.8 \text{ if } ("unlocked" \in item \text{ or } "win" \in item) \text{ else } 0.2$$

### Range
[0.0, 1.0].

### Assumptions
- Causal links in EXP-001 are represented by state resolution (unlocking).

### Failure Cases
- Rigid heuristic that doesn't dynamically track the causal graph yet.

### Computational Complexity
- $O(1)$ substring check.

### Worked Example
- Item: "You unlocked the door." -> Score = 0.8

### Unit Tests
- `test_resolution_yields_high()`
- `test_standard_item_yields_low()`
