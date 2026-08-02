# Open Scientific Questions

These are the most critical unresolved scientific questions standing between current AI and AGI. They are ranked by importance, serving as the ultimate targets for the JAGI platform.

## 1. The Continuous-Discrete Routing Problem (Symbol Grounding)
* **Question:** How do we convert the high-dimensional, continuous output of a perception network (System 1) into discrete, causal, and logical symbols (System 2) without losing the gradient information required for end-to-end learning?
* **Why it matters:** If we can't solve this, we cannot combine the robustness of Deep Learning with the exactness of Symbolic Logic.
* **Priority:** Critical

## 2. The Catastrophic Forgetting Mechanism
* **Question:** What is the precise mathematical mechanism that allows a neural network to update its weights with new information without overwriting previously learned causal representations?
* **Why it matters:** Without it, lifelong learning is impossible. Agents will continually wipe their own knowledge.
* **Priority:** Critical

## 3. World Model Latent Collapse
* **Question:** How can an agent simulate actions hundreds of steps into the future within its internal World Model without the latent space collapsing into noise or hallucinating physically impossible states?
* **Why it matters:** Long-horizon planning requires deep counterfactual simulation. If the simulation degrades, the plan fails.
* **Priority:** High

## 4. Amortizing Active Inference
* **Question:** Can we approximate the minimization of Expected Free Energy (Active Inference) using deep neural networks in continuous spaces without suffering from computational intractability?
* **Why it matters:** Active Inference is the most theoretically sound objective for general intelligence, but it is currently too mathematically complex to scale to large environments.
* **Priority:** High

## 5. Salience and Working Memory Bounding
* **Question:** In an environment generating megabytes of sensory data per second, what is the optimal unsupervised heuristic for deciding which tiny fraction of that data enters the bounded Working Memory?
* **Why it matters:** Context windows cannot scale infinitely due to compute constraints. The agent must learn what to ignore.
* **Priority:** Medium
