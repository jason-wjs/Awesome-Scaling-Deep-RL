# Changelog

## v3.2 — 2027-01-02

- Organized the reading list into eight chapters, from the case for scaling RL
  to measured outcomes in games, robotics and language agents.
- Added opening perspectives by Alex Irpan, Shunyu Yao and Jason Wei. Kept
  these arguments separate from the 65 sources and their 70 findings.
- Placed six guides alongside their topics and ten reusable systems in chapter 6.
  The [diagnostics](diagnostics.md) page retains the symptom checks and both reading routes.
- Switched to editorial order within each group. The renderer and validation checks
  cover both generated pages.

## v3.1 — 2027-01-02

- Restored the opening question and moved measurement guidance to the two reading
  routes. The Sources badge shows the catalog total.
- Expanded eligible source types (`kinds`) in [config.yaml](../data/config.yaml) and
  [validate.py](../scripts/validate.py) to include vetted `essay` (practitioner essays
  and long-form engineering articles) and `talk` (technical talks), alongside `paper`,
  `report`, and `blog` (`Engineering / research blog`).
- Added the `practice` evidence label to distinguish transferable first-hand engineering
  experience and diagnostic workflows from controlled benchmark tables.
- Codified section maintenance priorities (active strengthening of task/environment
  generation and reward/verifier reliability; selective bar on pure network/parameter
  scaling), soft catalog size budgets (`80–120` sources, `15–25` infrastructure projects,
  `8–12` reading guides) with ceiling warnings in `validate.py`, replacement/pruning rules,
  and mandatory **Why include this work?** justifications in [maintenance-sop.md](maintenance-sop.md).
- Added `incremental-or-redundant` and `promotional-only` rejection reason codes and
  expanded offline unit tests in [test_catalog.py](../tests/test_catalog.py).

## v3.0 — 2027-01-01

- Renamed the existing repository from `Awesome-Scaling-Deep-RL` to `Awesome-Scaling-RL`.
- Organized the collection around policy performance and capability acquisition. The
  seven topics include infrastructure, environment generation, feedback, post-training
  and case studies. Language RL now appears alongside other domains by research question.
- Migrated the 43 existing IDs to [sources.yaml](../data/sources.yaml). Added 22 sources
  for a total of 65 sources and 70 findings, with evidence labels and locators.
- Added Rocket, Tinker KL0, OpenAI Five, SAO, Score Centering,
  INTELLECT-4, MaxRL, GDPO and MiMo-V2.6 to the catalog.
- Added FUSE, RECAP, AutoMate, AlphaNIST, XLand, Success Guided Sampling, Eureka
  and DrEureka to document adaptation, reward design and deployment costs.
- Added HIL-SERL, RoboFuME and AutoEnvScaling with separate measures of human
  intervention, robot interaction time and cost per valid training environment.
- Revisited two prior exclusions. DreamerV3 Fig. 6 measures model and replay scaling
  against RL performance. R1-Zero Fig. 1 in the revised report shows a change in rollout
  budget during training. Both entries describe the specific evidence under review.
- Backfilled formal venues for Multi-Agent Scaling Laws, Compute-Optimal Value RL,
  TQL, ScaleRL, DAPO and AReaL. Added direct publication links alongside preprints.
- Corrected Adaptive Batch Scaling to the published title and the PQN setting on Atari.
  Revised the PPO guide to distinguish rollout batches from optimizer minibatches.
- Replaced the mixed codebase list with [RL Infrastructure](../README.md#frameworks--infrastructure).
  Four projects cover environments and feedback. Six cover rollouts and training.
  Added mjlab, Verifiers and PRIME-RL. Kept implementation links alongside the research.
- Added three guides. Expanded offline checks and biweekly review to cover technical
  reports, engineering posts and infrastructure examples.

## v2.0 — 2026-12-30

### Architecture & Governance
- Migrated from hand-edited Markdown to a data-driven YAML architecture (`data/config.yaml`, `data/papers.yaml`, `data/roadmap.yaml`, `data/codebases.yaml`, `data/rejected.yaml`).
- Added deterministic renderer (`scripts/render_readme.py`) and schema/cross-reference/link validator (`scripts/validate.py`) plus GitHub Actions CI (`.github/workflows/validate.yml`).
- Added `docs/curation-rubric.md` (strict inclusion charter + LLM-RL transfer gate + 5-point rubric) and `docs/maintenance-sop.md` (biweekly PR-based maintenance workflow).
- Fixed broken v1 Maintenance badge URL and removed misleading monorepo star counts.

### Knowledge Base Expansion
- Added **Problem-Driven Reading Roadmap** and **Why RL Scaling Is Hard (Mechanism Matrix)** directly in `README.md`.
- Added **Open-Source Baselines & Benchmarks** (`12` verified repositories).
- Added 3 deep-dive topic guides under `docs/topics/`:
  - `on-policy-vs-off-policy-scaling.md`
  - `scaling-stability-playbook.md`
  - `transferable-llm-rl-insights.md`

### Paper Additions (+16 Verified Papers → 43 Total)
- **On-Policy & Massively Parallel RL Scaling (+7):**
  - *Scalable On-Policy Reinforcement Learning via Adaptive Batch Scaling* (ICML 2026)
  - *Preventing Learning Stagnation in PPO by Scaling to 1 Million Parallel Environments* (RLC 2026)
  - *Staggered Environment Resets Improve Massively Parallel On-Policy Reinforcement Learning* (NeurIPS 2025)
  - *SAPG: Split and Aggregate Policy Gradients* (ICML 2024)
  - *PufferLib: Making Reinforcement Learning Libraries and Environments Play Nice* (arXiv 2024)
  - *Learning to Walk in Minutes Using Massively Parallel Deep Reinforcement Learning* (CoRL 2021)
  - *Sample Factory: Egocentric 3D Control from Pixels at 100000 FPS with Asynchronous Reinforcement Learning* (ICML 2020)
- **Network, Architecture & Representation Capacity (+2):**
  - *Hyperspherical Normalization for Scalable Deep Reinforcement Learning (SimBaV2)* (ICML 2025)
  - *Network Sparsity Unlocks the Scaling Potential of Deep Reinforcement Learning* (ICML 2025)
- **Data, Replay & Distributed Compute (+2):**
  - *FastTD3: Simple, Fast, and Capable Reinforcement Learning for Humanoid Control* (arXiv 2025)
  - *Parallel Q-Learning: Scaling Off-policy Reinforcement Learning under Massively Parallel Simulation* (ICML 2023)
- **Transferable Insights from LLM-RL (+5, new strictly gated section):**
  - *The Art of Scaling Reinforcement Learning Compute for LLMs (ScaleRL)* (arXiv 2025)
  - *AReaL: A Large-Scale Asynchronous Reinforcement Learning System for Language Reasoning* (arXiv 2025)
  - *The Entropy Mechanism of Reinforcement Learning for Reasoning Language Models* (arXiv 2025)
  - *Understanding R1-Zero-Like Training: A Critical Perspective (Dr. GRPO)* (arXiv 2025)
  - *DAPO: An Open-Source LLM Reinforcement Learning System at Scale* (arXiv 2025)

### Metadata Backfills (Existing v1 Papers)
- *Value-Based Deep RL Scales Predictably*: `arXiv` → `ICML 2025`; added `prestonfu/qscaled` and project page.
- *Compute-Optimal Scaling for Value-Based Deep RL*: added `prestonfu/model_scaling` and project page.
- *TQL*: added official repo `pd-perry/TQL`.
- *Mixtures of Experts Unlock Parameter Scaling for Deep RL*: added official Dopamine code path.
- *Offline Actor-Critic Reinforcement Learning Scales to Large Models*: `arXiv` → `ICML 2024`.
- *Stop Regressing*: `arXiv` → `ICML 2024`.
- *Normalization and effective learning rates in reinforcement learning*: `arXiv` → `NeurIPS 2024`.
- *What Matters In On-Policy Reinforcement Learning?*: `arXiv 2020` → `ICLR 2021`.

## v1.0 — 2026-06-18 to 2026-06-29
- Initial curated release with 27 foundational papers across 6 sections.
