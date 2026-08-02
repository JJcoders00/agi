# Engineering Roadmap: An Experimental AGI Research Platform for a Solo Developer

**Author role:** Chief Systems Architect
**Constraints:** one developer, open-weight models only, modest local hardware, occasional Colab GPU sessions
**Objective:** not to build AGI — to maximize *scientific progress* toward it, and to leave behind a body of reproducible, falsifiable findings regardless of where the project ends up.

---

## 0. Guiding Principles (why the whole design looks the way it does)

A solo developer cannot out-scale a frontier lab. Trying to compete on parameter count, pretraining compute, or raw benchmark SOTA is a losing strategy and will burn the project's real advantage: **speed of iteration and freedom to ask sharp questions nobody is funded to ask.**

The design below is built around three leverage points where one careful person on modest hardware *can* move the field forward:

1. **Architecture science, not scale.** Study what an "outer loop" (memory, planning, self-critique, tool use) adds on top of a fixed, already-strong open-weight base model. This is cheap to test and chronically under-explored because labs are busy scaling base models.
2. **Evaluation methodology.** Most "AGI" claims fail on bad measurement, not bad ideas. A rigorous, reproducible, adversarial evaluation harness is itself a scientific contribution — and it's the thing that lets every other experiment mean something.
3. **Reproducible negative results.** Given constrained compute, most experiments will fail or show no effect. That's fine — a well-documented null result ("modularizing memory didn't help on tasks X/Y/Z, here's why we think that is") is genuine scientific progress and is often more useful to the field than another leaderboard entry.

Every component below is judged against these three leverage points, not against "does this look like a real AGI lab."

---

## 1. Software Architecture

The codebase is a single Python monorepo, config-driven, with hard boundaries between five layers so that any one piece can be ripped out and replaced without touching the others.

```
agi-platform/
├── core/           # cognitive modules (Section 2)
├── interfaces/      # environment + tool adapters (Section 3)
├── infra/           # model backends, quantization, Colab runners
├── experiments/      # Hydra configs + entrypoints (Section 5)
├── eval/             # benchmark harnesses + scoring (Section 6)
├── tracking/          # run logging/DB (Section 12)
├── docs/               # ADRs, experiment log (Section 9)
└── tests/               # Section 8
```

| Layer | Why it exists | How it interacts | Success measure | Replacement path |
|---|---|---|---|---|
| **`core/`** | Houses the actual cognitive architecture as swappable, independently testable modules rather than one monolithic agent loop. This is what makes ablation studies possible at all. | Modules talk only through typed message schemas (Section 3), never by importing each other's internals. The orchestrator wires them together per-experiment via config. | A module can be unit-tested in isolation and swapped in a config with zero changes elsewhere in `core/`. | Any module (memory, planner, critic…) can be replaced wholesale as long as it implements the same interface contract. |
| **`infra/model_backend`** | Open-weight models change monthly; the research questions shouldn't be coupled to a specific checkpoint. A single abstract `ModelBackend` (generate, embed, tokenize) wraps whichever runtime is in use. | Every cognitive module calls the backend through this interface, never a specific library directly. | Swapping backends (e.g., llama.cpp → vLLM, or Qwen → Gemma) changes one config line and zero cognitive code. | Trivial by design — this is the seam built explicitly for churn. As of mid-2026 the practical options for modest local hardware are small dense or MoE open-weight models (e.g., the Qwen, Gemma, Llama, Mistral, and Phi families in their smaller variants), run quantized via llama.cpp/Ollama locally and via vLLM/HF Transformers on Colab for heavier sessions. Because the landscape moves fast, treat "which model" as a rotating experimental variable, not a fixed decision. |
| **`experiments/`** | Every experiment is a config, not a script. This forces every run to be declarative, diffable, and rerunnable. | Composes `core/` modules + `infra/` backend + `interfaces/` environment into one runnable unit via Hydra/OmegaConf. | A stranger (or future-you) can reproduce any run from `experiments/<name>.yaml` alone. | New experiment types are just new config schemas; the runner itself rarely changes. |
| **`eval/`** | Decouples "does it work" from "does it run." Scoring code is shared across experiments so results are comparable over time. | Consumes transcripts/logs produced by any experiment run; agnostic to which cognitive architecture produced them. | Benchmark scores are stable/reproducible across two runs of the same config (see Section 10). | New benchmarks are added as new scorer plugins without touching the harness. |
| **`tracking/`** | Solo research without structured tracking degenerates into un-recoverable ad hoc runs within weeks. | Every run writes a manifest (config hash, code commit, model hash, seed, metrics) here (Section 12). | Any past run's exact conditions can be reconstructed from `tracking/` alone. | The logging interface is thin; swapping W&B for self-hosted MLflow or flat files touches one adapter. |

**Design rule that ties the whole layer together:** nothing in `core/` is allowed to import from `infra/` directly, and nothing in `infra/` is allowed to know what a "planner" or "memory" is. This one rule is what prevents the project from calcifying into an unmodifiable monolith after month six — the single biggest risk for a solo long-running research codebase.

---

## 2. Modular Cognitive Architecture

This is the actual research object. It's a control-loop ("subsumption-with-a-blackboard") architecture, not a single giant model — the whole point of building it this way, rather than just prompting one LLM, is that *modularity is the independent variable* the project studies.

### 2.1 Perception / Normalization Layer
- **Why:** Raw environment output (text, tool return values, eventually images) needs to become one consistent internal `Observation` object so every downstream module can be agnostic to the source.
- **Interacts with:** feeds Working Memory directly; everything downstream only ever sees normalized `Observation`s.
- **Success measure:** zero downstream module ever needs source-specific branching logic; measured by a static check ("no `if source == ...`" in `core/`).
- **Replaceable by:** swap in a multimodal encoder later without touching anything past this layer.

### 2.2 Working Memory (short-term buffer)
- **Why:** Bounds what the agent attends to right now — recent turns, active sub-goal, salient facts — separate from the much larger long-term store. This is the single most important place to run early ablations, because "does bounded, salience-weighted working memory beat a naive sliding context window" is a cheap, sharp, testable question.
- **Interacts with:** written to by Perception and by Long-Term Memory retrieval; read by the Planner and Critic every step.
- **Success measure:** task success rate and token efficiency versus a raw-context-window baseline, at matched context length.
- **Replaceable by:** attention-based salience scoring, learned compression, or a small dedicated summarizer model.

### 2.3 Long-Term Memory (LTM)
- **Why:** The closest thing to continual learning available without retraining the base model. Split into an **episodic** store (logs of past experiences, retrievable by similarity) and a **semantic** store (distilled facts/skills the agent has extracted).
- **Interacts with:** vector store queried by the Planner ("have I solved something like this before?"); written to by the Critic after each episode.
- **Success measure:** performance on the *same* task distribution improves over repeated exposure without any weight updates (the "does memory alone produce learning" experiment — see Roadmap Phase 1).
- **Replaceable by:** graph-structured memory, learned retrieval policies, or — once compute allows — periodic LoRA fine-tuning that "consolidates" episodic memory into weights.

### 2.4 World Model
- **Why:** Distinguishes "the agent predicts what will happen" from "the agent just reacts." Start as cheap as possible: the base LLM simulating one step ahead in text ("if I do X, I expect Y"). This is deliberately the least mature module at launch — it is the highest-risk, highest-payoff research direction, not a solved problem to implement quickly.
- **Interacts with:** consulted by the Planner before committing to an action; corrected by the Critic when predictions and outcomes diverge (a genuine prediction-error signal).
- **Success measure:** calibration — how often the predicted outcome matches the actual outcome — tracked over time as its own metric, independent of task success.
- **Replaceable by:** a small learned dynamics model trained on the accumulated interaction logs, once there's enough data (a natural Year 2 experiment).

### 2.5 Planner / Deliberation
- **Why:** Decomposes a goal into sub-goals and chooses actions, using explicit search (ReAct-style interleaved reasoning/acting, or a lightweight tree search) rather than one-shot generation. This is the module most directly comparable to existing agent literature, which makes it the easiest one to benchmark against public baselines.
- **Interacts with:** reads Working Memory + LTM retrieval + World Model predictions; writes candidate actions to the Action Layer.
- **Success measure:** task success rate and steps-to-solution versus a no-planning (single LLM call) baseline, at matched compute budget.
- **Replaceable by:** MCTS-style search, learned value functions guiding search, or a separate smaller "fast" planner distilled from the slow one.

### 2.6 Self-Model / Metacognition
- **Why:** Tracks the agent's own confidence and past failure patterns. Without this, the system can't know when to defer, retry, or ask for help — arguably the single most AGI-relevant capability to actually measure, since general intelligence requires knowing the limits of your own competence.
- **Interacts with:** annotates every Planner output with a confidence estimate; consulted by the Critic to decide whether to accept or override an action.
- **Success measure:** calibration (expected calibration error, ECE) between stated confidence and actual success rate.
- **Replaceable by:** a small dedicated model trained on the agent's own trajectory history, rather than the base LLM self-reporting confidence (self-reported confidence from LLMs is a known-weak baseline — expect to replace this early).

### 2.7 Action / Tool-Use Layer
- **Why:** The only module allowed to touch the outside world. Centralizing this is a safety property as much as an architectural one — every action the system takes anywhere passes through one auditable, sandboxed chokepoint.
- **Interacts with:** receives candidate actions from the Planner, executes them via `interfaces/` (Section 3), returns results to Perception.
- **Success measure:** zero disallowed actions executed in adversarial testing (Section 8); action success rate for allowed actions.
- **Replaceable by:** richer tool schemas (function calling standards), or a learned action-verification model.

### 2.8 Critic / Reward Estimator
- **Why:** Assigns an internal success/failure signal after each episode — necessary for both memory consolidation and any future learning loop. Starts simple (rule-based task success where possible, LLM-judge where not) precisely because reward misspecification is a known failure mode and starting complex would hide bugs.
- **Interacts with:** consumes the outcome from the Action Layer + World Model's prediction; writes to LTM and updates the Self-Model's calibration record.
- **Success measure:** agreement rate between Critic judgments and the researcher's own manual review on a held-out sample (this is the module most worth periodically auditing by hand).
- **Replaceable by:** a learned reward model trained on accumulated human-labeled episodes.

### 2.9 Orchestrator / Executive Controller
- **Why:** The "self" that sequences the loop — Perceive → Retrieve → Plan → Act → Critique → Consolidate. This is intentionally the *thinnest* module in the system: it should contain almost no intelligence of its own, just control flow, so that all the interesting research questions live in the modules it coordinates, not in the glue code.
- **Interacts with:** touches every other module; the only piece of `core/` allowed to hold references to more than one module at a time.
- **Success measure:** the loop completes end-to-end on a toy environment with zero orchestrator-level errors — a boring but load-bearing success criterion (see Roadmap Phase 0).
- **Replaceable by:** a hierarchical controller (sub-orchestrators per sub-goal) once single-loop experiments are exhausted.

### 2.10 Learning / Adaptation Loop
- **Why:** The mechanism by which anything learned in a session persists past it — via memory consolidation now, and periodic LoRA fine-tuning on Colab later, since full retraining is out of reach.
- **Interacts with:** reads accumulated LTM + Critic-labeled trajectories; periodically (not every step, given compute limits) produces either updated memory or an updated LoRA adapter for the model backend.
- **Success measure:** capability on a fixed benchmark improves across successive consolidation cycles, holding the base model fixed (the core longitudinal experiment of the whole project).
- **Replaceable by:** more sophisticated continual-learning methods (rehearsal, elastic weight consolidation) if naive LoRA consolidation causes catastrophic forgetting, which is the expected first failure mode to watch for.

---

## 3. Interfaces

Two interface layers, both defined as versioned schemas (Python `dataclasses`/`Protocol`s, or `pydantic` models) so a breaking change is visible as a version bump, not a silent bug.

**Internal (module-to-module):** `Observation`, `MemoryQuery` / `MemoryRecord`, `PlanStep`, `Action`, `CriticSignal`, `ConfidenceEstimate`. Every module in Section 2 only ever consumes and produces these types — this is what makes independent unit testing and later replacement possible at all.

**External (system-to-world):**
- *Environment adapters*: a Gym-like `reset()/step()` contract so text environments (TextWorld, ALFWorld-style), tool-use benchmarks, and later anything else all look the same to the Orchestrator.
- *Tool interface*: a standard function-calling schema (name, JSON schema args, sandboxed executor) so tool use is swappable and auditable.
- *Human interface*: a minimal CLI for running experiments plus a lightweight local dashboard (a small Flask/FastAPI + static frontend, or a Streamlit app) for reading agent transcripts, watching a run live, and approving/vetoing actions during early, less-trusted experiments.

**Success measure for the interface layer as a whole:** a new environment or a new cognitive module can be added by one person in under a day without modifying any existing module — this is the actual test of whether the modularity is real or just aspirational.
**Replacement path:** interfaces are versioned explicitly (`ObservationV1`, `ObservationV2`); old experiment configs still resolve against the schema version they were run with, so historical runs remain reproducible even as the interfaces evolve.

---

## 4. Research Workflow

A disciplined, lightweight version of the scientific method, sized for one person:

1. **Literature scan** — cheap, do it first; check whether the question is already answered.
2. **Hypothesis** — written down, falsifiable, one sentence ("modular working memory improves multi-step task success over a raw context window at matched token budget").
3. **Preregistration** — a short markdown note in `docs/experiment-log/` committing to the metric and the comparison *before* running it, to prevent post-hoc metric shopping (a real risk when you're both the researcher and the only reviewer).
4. **Minimal experiment design** — smallest run that could falsify the hypothesis, sized for local hardware first.
5. **Implementation + run** — via the Experiment Workflow (Section 5).
6. **Analysis + writeup** — logged regardless of outcome (Section 9).
7. **Backlog triage** — Now / Next / Later / Parked kanban; most ideas get parked, and that's correct, not a failure.

**Why this exists:** without an explicit cadence, solo research drifts into endless implementation with no falsifiable claims produced. **Interacts with:** feeds directly into Experiment Workflow and Documentation. **Success measure:** a preregistered hypothesis is closed out (confirmed, rejected, or inconclusive-with-reason) at a steady weekly/biweekly cadence. **Replaceable by:** nothing structural — this loop *is* the research; only its cadence should flex around available time and compute.

---

## 5. Experiment Workflow

Every experiment follows the same pipeline, so results are always comparable:

```
config (Hydra yaml) → local dry-run (tiny scale) → promising? 
   → scale up on Colab → log to tracking/ → compare vs. baseline → archive + write up
```

- **Local dry-run first, always.** Modest hardware forces this discipline anyway, but it's good practice regardless — most bugs are caught at toy scale for free.
- **Colab is reserved for runs that already cleared a local sanity check.** Colab sessions are short and interruptible, so every Colab run must checkpoint frequently and resume from the `tracking/` manifest, never assume a single uninterrupted session.
- **Every run is diffed against its baseline config**, not just reported in isolation — an isolated number means nothing without the matched-compute comparison.

**Why:** prevents wasted Colab time on broken configs and keeps every result comparable to a stated baseline. **Interacts with:** consumes Software Architecture's config system; feeds Tracking and Evaluation directly. **Success measure:** the fraction of Colab sessions that produce a usable, comparable result (target: high — cheap local vetting should catch most failures before they cost GPU time). **Replaceable by:** if/when more compute becomes available, the same pipeline scales up unchanged — only the "local dry-run" step becomes optional rather than mandatory.

---

## 6. Benchmarking

"AGI benchmark" is a contested, gameable idea, so the suite is deliberately layered — public benchmarks for comparability, custom ones for actual novelty:

| Tier | Purpose | Examples | Why it exists |
|---|---|---|---|
| **0 — Sanity** | Fast regression check on every change | Instruction-following, arithmetic, basic tool calls | Catches capability regressions in seconds, cheap enough to run on every commit |
| **1 — Public agentic/reasoning** | Comparability with the field | A small curated subset of things like ARC-AGI-style puzzles, GSM8K-style reasoning, text-based agent/tool-use suites | Anchors results to something other researchers can interpret; deliberately kept small given compute limits |
| **2 — Custom generalization probes** | *This is the highest-leverage tier for a solo researcher.* | Hand-designed novel/compositional tasks the model has never seen, specifically targeting transfer rather than memorized patterns | Public benchmarks leak into training data; a solo researcher's real edge is designing a handful of genuinely novel, sharp tests rather than chasing a leaderboard |
| **3 — Longitudinal / self-improvement** | Tests the Learning Loop (2.10) specifically | Fixed task distribution, repeated exposure over days/weeks, measuring the *slope* of the improvement curve, not a single score | This is where "does the architecture actually learn over time" gets tested — arguably the most AGI-relevant measurement in the whole project |

**Success measure for the suite itself:** every benchmark's scoring code is version-controlled, documented, and produces the same score on the same transcripts twice (Section 10). **Replaceable by:** the suite is expected to grow and be pruned constantly — a benchmark that stops discriminating between architectures (everything scores 0% or 100%) is retired, and that's tracked explicitly in its own changelog.

---

## 7. Evaluation

Evaluation is treated as a first-class research object, not an afterthought:

- **Automatic metrics:** task success rate, sample efficiency (episodes/tokens to solve), calibration (ECE) of the Self-Model, and cost (tokens/compute per successful episode) — cost matters because "did it work" is meaningless without "at what price," especially under this project's hardware constraints.
- **LLM-as-judge**, used but distrusted by default: cross-checked against manual review on a random sample every few runs, since it is a noisy proxy and a solo researcher is the only available check on it.
- **Ablations are the primary scientific tool**, not an afterthought — because the project can rarely claim state-of-the-art, the actual contribution is usually "here is what happens when you remove/replace exactly one module, holding everything else fixed."
- **Statistical rigor at small N:** multiple seeds where feasible, bootstrap confidence intervals rather than single point estimates, and explicit acknowledgment when a result is underpowered rather than quietly overclaiming.

**Why:** distinguishes genuine architectural effects from noise, which is the whole point of the project given it can't win on scale. **Interacts with:** consumes Benchmarking's suite; every claim in Documentation traces back to an evaluation run in Tracking. **Success measure:** every published/logged claim states its confidence interval and sample size, not just a headline number. **Replaceable by:** as data accumulates, LLM-judge can be replaced by a small fine-tuned judge model trained on the researcher's own manual-review labels.

---

## 8. Testing Methodology

| Test type | What it catches | Cadence |
|---|---|---|
| Unit tests (pytest) | Module interface contracts — input/output schema, edge cases | Every commit (CI) |
| Integration tests | Orchestrator runs end-to-end on a toy environment without crashing | Every commit (CI) |
| Regression benchmark (Tier 0) | Capability regressions from refactors | Every commit (CI, fast subset only) |
| Full benchmark suite (Tiers 1–3) | Actual scientific results | Manually / nightly, compute-permitting |
| Fuzz/property tests on the Action Layer | The agent never executes a disallowed action, even under adversarial/contradictory input | Ongoing, especially before any experiment that grants tool access |
| Red-teaming | Deliberately breaking the Planner/Self-Model with distribution shift, contradictory instructions, or adversarial prompts | Each time a module is promoted from "toy" to "trusted" |

**Why:** a solo project has no second reviewer, so the test suite *is* the second reviewer — it needs to catch what a colleague normally would. **Interacts with:** runs against every layer in Software Architecture and Cognitive Architecture. **Success measure:** CI stays green, and every red-team finding is logged as a documented failure mode, not silently patched over. **Replaceable by:** as the Action Layer gains real-world tool access, sandboxing and fuzzing get progressively stricter — this is the one area that should only ever get more conservative, never simplified.

---

## 9. Documentation Strategy

- **README** — current architecture diagram, constraints, and one-paragraph project thesis; kept short enough to stay actually current.
- **Architecture Decision Records (ADRs)** — one per significant design choice: context, decision, consequences, alternatives considered. This is where "how could this be replaced by a better idea" lives permanently and searchably, not just in this document.
- **Experiment log** — append-only, one entry per experiment (hypothesis, setup, result, interpretation, next step), linked to its git commit and tracking run ID. This is the actual lab notebook and the single most valuable artifact of the whole project if it's ever handed off or published from.
- **Auto-built API docs** (mkdocs + mkdocstrings) off the module docstrings, so interface contracts are discoverable without reading source.
- **Periodic public writeups** (optional but recommended) — since a solo researcher has no lab meeting or reviewers, publishing summaries periodically is the cheapest way to get external critique, which is otherwise structurally missing from this setup.

**Why:** documentation is the project's memory across the months-long gaps a solo, part-time-on-hardware project will inevitably have. **Interacts with:** every other section writes into `docs/`. **Success measure:** a six-month-old decision can be understood in under five minutes by reading its ADR, with no need to re-read the code. **Replaceable by:** tooling can change (a different docs generator), but the ADR-plus-lab-notebook pattern shouldn't — it's the cheapest insurance against "why did I build it this way" amnesia.

---

## 10. Reproducibility

- **Run manifest, captured automatically for every run:** config hash, code commit hash, model checkpoint hash, dependency lockfile hash, hardware info, and all seeds — one artifact that fully specifies "what actually happened."
- **Environment pinning:** a lockfile (uv/poetry lock) plus a container image (Docker or Apptainer) for exact reproducibility across the local machine and Colab.
- **Data/model versioning:** content-addressed storage (hash-named files) for datasets, memory snapshots, and LoRA checkpoints, tracked with DVC or an equivalent lightweight tool, with a free-tier remote for backup.
- **Known irreducible non-determinism** (LLM sampling at temperature > 0) is not hidden — it's logged and reported as variance across seeds rather than pretending a single run is definitive.

**Why:** a result that can't be reproduced two months later, on Colab instead of locally, isn't a result — it's an anecdote. This matters more, not less, for a solo project with no second machine to cross-check against. **Interacts with:** every experiment run writes its manifest into Tracking; every ADR can cite a specific reproducible run. **Success measure:** a run from three months ago can be exactly reconstructed (same config, same code, same model weights, same data) and reproduces its reported metrics within the logged variance. **Replaceable by:** heavier tooling (full workflow orchestration like DVC pipelines or Snakemake) if the project ever grows past what manual discipline can sustain.

---

## 11. Versioning

Five **independent** axes, tracked together in every run manifest, because an experiment's result depends on all five and conflating them is a classic source of irreproducible research:

| Axis | What it tracks | Versioning scheme |
|---|---|---|
| Platform code | `core/`, `infra/`, `interfaces/` | Git commit + semver tag (`0.x` during the whole experimental phase) |
| Cognitive architecture config | which modules, which parameters | Config file hash |
| Model backend | which open-weight checkpoint | Model name + checkpoint hash |
| Benchmark suite | which tasks, which scorers | Its own changelog + version tag |
| Memory / dataset state | accumulated LTM, fine-tuning data | Content-addressed hash (Section 10) |

**Why:** without separating these, "why did the score change" becomes unanswerable — it could be any of five things. **Interacts with:** every run in Tracking references all five versions. **Success measure:** given two runs with different scores, the axis responsible for the difference can be identified without rerunning anything. **Replaceable by:** nothing — this is a structural invariant that should outlast any specific tool choice.

---

## 12. Experiment Tracking

Given the zero-budget, solo constraint, start with a free-tier hosted tool rather than building one — engineering effort should go into the cognitive architecture, not a dashboard:

- **Recommended default:** Weights & Biases free tier (or an equivalent free-for-individuals tracker) for run comparison, hyperparameter sweeps, and artifact storage — it removes a large amount of plumbing for a solo dev at no cost.
- **Abstracted behind a thin logging interface** in `tracking/`, so it can be swapped for a self-hosted option (MLflow, or even flat SQLite + a small local dashboard) later if the free tier's limits are hit or privacy needs change.
- **Logged per run:** full config, metrics at each eval point, artifact references (transcripts, checkpoints), and the full versioning tuple from Section 11.

**Why:** without structured tracking, a solo multi-year project cannot answer "have I already tried this" — the single most time-wasting failure mode in unstructured research. **Interacts with:** every experiment run (Section 5) writes here; every claim in Documentation and every ablation in Evaluation is traceable back to a specific tracked run. **Success measure:** any two runs can be compared side-by-side in under a minute, without touching the underlying files. **Replaceable by:** the logging interface is intentionally thin specifically so the backing tool is a one-line swap, not a rewrite.

---

## 13. Multi-Year Roadmap

Ordered by information gained per unit of compute spent — the actual scarce resource here — not by ambition.

### Phase 0 — Foundations (Months 0–3)
Repo scaffold, `ModelBackend` abstraction, Orchestrator skeleton wired to one toy text environment, Tracking + run-manifest system working end to end, first three ADRs written.
**Highest-impact deliverable:** the ability to run a trivial agent and reproduce that exact run byte-for-byte a week later. Everything downstream depends on this actually working, so it's worth getting boringly right before anything "interesting" is built.

### Phase 1 — Core Cognitive Loop (Months 3–9)
Implement Working Memory + Long-Term Memory (retrieval-augmented) + Planner (ReAct-style) on top of one fixed small open-weight model. Stand up Tier 0/1 benchmarks.
**Highest-impact experiment of the whole project:** the first ablation — memory on/off, planning on/off, all four combinations, matched compute — against a bare-LLM baseline. This single study either validates the entire modular premise of the project or redirects it, and it's cheap enough to run entirely on local hardware.

### Phase 2 — Self-Model, Critic, and Early Learning (Months 9–18)
Add calibration tracking and the Critic's internal reward signal; build the Tier 2 custom generalization probes (the project's most distinctive scientific contribution); begin periodic LoRA fine-tuning on Colab, distilling successful trajectories back into the model — the first real test of the Learning Loop.
**Highest-impact experiment:** does the Tier 3 longitudinal benchmark show a genuine improvement slope from memory + periodic consolidation, holding the base model fixed? This is the closest thing in the roadmap to directly testing "is the system getting more generally capable over time."

### Phase 3 — Grounded Action and World Modeling (Year 2)
Integrate real tool use (code execution, external APIs) behind the sandboxed Action Layer; run adversarial/red-team testing before trusting any tool grant; begin comparing explicit World Model predictions against pure LLM-simulated rollouts on planning benchmarks.
**Highest-impact experiment:** does an explicit, separately-trained world model beat "the LLM just imagines what happens next" on multi-step planning tasks — one of the more genuinely open questions in current agent research, and tractable at small scale.

### Phase 4 — Bounded Self-Improvement (Year 2–3)
Within a fixed, monitored action space, let the agent propose and test modifications to its own prompts/memory policies (never its own safety-relevant code or the Action Layer's permissions). Rigorous longitudinal evaluation of whether this compounds.
**Highest-impact experiment:** a carefully bounded, closely logged test of whether self-directed policy tuning produces compounding gains or plateaus/degrades — expect and document the latter as a real possibility; a clean negative result here is genuinely valuable to the field.

### Phase 5 — Publish and Hand Off (Year 3+)
Release the Tier 2 generalization benchmark suite as a standalone open artifact (plausibly the single highest external-impact output of the project, independent of how the architecture itself performs); publish the accumulated ADRs and experiment log as a research narrative; consider opening the platform to collaborators with more compute to extend the highest-signal threads identified in Phases 1–4.

**Underlying prioritization rule for all phases:** always prefer the experiment with the highest *information value per compute-dollar* over the one with the highest ambition. Ablations beat scaling. A documented negative result beats an unreported positive anecdote. This is the only strategy available to a solo developer that turns modest hardware into real scientific progress instead of a slower, smaller copy of what labs with more resources are already doing.
