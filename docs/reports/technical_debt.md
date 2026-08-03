# Technical Debt Review

This document tracks identified architectural weaknesses, bottlenecks, and maintenance issues discovered during the Final Verification Phase prior to EXP-001.

## 1. Rigid Heuristic Scraping (PCW Scorers)
* **Priority:** High
* **Description:** The current Signal Scorers (`InformationValueScorer`, `CausalImportanceScorer`, etc.) rely heavily on hardcoded string matching (e.g., `if "key" in text`). 
* **Impact:** This deeply couples the PCW algorithm to the `TreasureMazeEnv` vocabulary. If the environment description changes to "Artifact" instead of "Key", the scorers will fail silently.
* **Recommended Solution:** Transition to embedding-based semantic similarity or small local LLM evaluation (e.g., a lightweight classification prompt) for the scorers.
* **Estimated Implementation Effort:** 1-2 Days.

## 2. Benchmark Evaluation Tight Coupling
* **Priority:** Medium
* **Description:** `Evaluator.evaluate_step()` expects the exact `action` string and `done` flag per step. It parses actions manually (e.g., `action.split(" ")[1]`).
* **Impact:** Complex or multi-step reasoning outputs (Chain-of-Thought) will break the evaluator unless strictly formatted.
* **Recommended Solution:** Introduce an `ActionParser` layer that separates the agent's raw textual reasoning from the discrete action submitted to the environment.
* **Estimated Implementation Effort:** 4 Hours.

## 3. Excessive File I/O for Execution Traces
* **Priority:** Medium
* **Description:** The experiment runner writes out an individual JSON file for every seed `trace_epN_seedM.json`. For 1,000+ episode experiments, this will generate thousands of tiny files.
* **Impact:** Will quickly clutter the filesystem and make aggregate trace analysis slow.
* **Recommended Solution:** Group traces into a single JSON Lines (`.jsonl`) file per run or utilize an SQLite database.
* **Estimated Implementation Effort:** 4 Hours.

## 4. Lack of Asynchronous API Calls
* **Priority:** Low
* **Description:** `LiteLLMModel` calls are entirely synchronous.
* **Impact:** Running 100 seeds happens sequentially, which could take hours when hitting external APIs.
* **Recommended Solution:** Migrate `run_exp_001.py` to use `asyncio` and call `litellm.acompletion()` to run multiple seeds concurrently.
* **Estimated Implementation Effort:** 1 Day.
