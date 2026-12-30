<!-- AUTO-GENERATED FILE: Do not edit README.md directly. -->
<!-- Edit data/*.yaml and run `python3 scripts/render_readme.py`. -->

# Awesome Scaling Deep RL

[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/jason-wjs/Awesome-Scaling-Deep-RL/graphs/commit-activity)
[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![Papers](https://img.shields.io/badge/Papers-43-blue.svg)](#table-of-contents)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat)](https://github.com/jason-wjs/Awesome-Scaling-Deep-RL/pulls)

A curated, data-driven knowledge base on how deep reinforcement learning agents scale under RL objectives — covering scaling laws, massively parallel & on-policy scaling, network and critic capacity, data/replay/compute, scaling barriers & remedies, and transferable algorithmic insights from LLM-RL.

> **Maintenance model:** This repository is maintained as a structured knowledge base (`data/*.yaml` -> `README.md`) via biweekly agent-assisted discovery, metadata backfill, and human-reviewed Pull Requests. See [Curation Rubric](docs/curation-rubric.md) and [Maintenance SOP](docs/maintenance-sop.md).

## Core Questions

- Does deep RL exhibit predictable scaling laws similar to supervised learning, and along which axes?
- When do larger models, deeper networks, larger batches, higher UTD ratios, or massively parallel simulators improve RL performance—and when do they saturate or collapse?
- What RL-specific mechanisms (non-stationarity, bootstrapping, plasticity loss, churn, staleness, entropy collapse) break scaling?
- Which architectural, algorithmic, and systems remedies restore stable scaling in on-policy, off-policy, and offline RL?
- Which scaling laws and optimization discoveries from LLM-RL genuinely transfer back to general deep RL?

## Scope

### In Scope

- Online deep RL, on-policy policy-gradient RL, massively parallel GPU-simulation RL, value-based RL, actor-critic RL, offline RL with value/policy improvement, and self-play RL.
- Embodied or robotics RL when the paper explicitly analyzes scaling axes, throughput-stability tradeoffs, or RL-specific bottlenecks under an RL objective.
- Scaling of model size, depth, width, sparsity, MoE, representation capacity, actor/critic capacity, batch size, parallel environments, update-to-data (UTD) ratio, replay, data, asynchronous/distributed compute, and remedies for scaling failures.
- **Transferable Insights from LLM-RL (strictly gated isolated section):** LLM-RL / RLVR studies whose primary contribution is a generalizable RL compute scaling law, async staleness theory, or policy-gradient optimization mechanism (e.g., entropy dynamics, clipping, unbiased advantage estimation) that transfers beyond language-specific tricks.

### Out of Scope

- Pure LLM reasoning benchmark reports, prompt/data-curation recipes, SFT/distillation papers, or reward-hacking heuristics without generalizable RL scaling analysis.
- Pure imitation learning, behavior cloning scaling, VLA pretraining, and robot foundation model pretraining without RL-objective scaling evidence.
- Supervised trajectory-modeling papers (e.g., Decision Transformer, Trajectory Transformer, Gato).
- Pure world-model or model-based RL scaling (kept out of scope unless directly dissecting RL-objective scaling bottlenecks).
- Engineering reports that merely use "large-scale" as a descriptor without analyzing scaling behavior, failure mechanisms, or scaling tradeoffs.

## What's New

- **2026-12-30** — **v2.0 Knowledge Base Refactor:** Migrated to a data-driven YAML pipeline with automated validation and biweekly PR-based maintenance; backfilled conference venues and official code links; expanded On-Policy & Massively Parallel RL Scaling (1 → 8 papers); added Problem-Driven Reading Roadmap, Mechanism Matrix, Open-Source Baselines & Benchmarks, deep-dive topic guides, and a strictly gated *Transferable Insights from LLM-RL* section (43 verified papers total).
- **2026-06-29** — **v1.0 Initial Release:** Launched curated core list of 27 foundational papers on RL-objective scaling laws, network/critic capacity, data/replay/compute, and barriers/remedies.
- Full update history: [Changelog](docs/changelog.md)

## Table of Contents

- [Core Questions](#core-questions)
- [Scope](#scope)
- [What's New](#whats-new)
- [Problem-Driven Reading Roadmap](#problem-driven-reading-roadmap)
- [Why RL Scaling Is Hard (Mechanism Matrix)](#why-rl-scaling-is-hard-mechanism-matrix)
- [Deep-Dive Topic Guides](#deep-dive-topic-guides)
- [Scaling Laws & Predictability](#scaling-laws--predictability) (5)
- [On-Policy & Massively Parallel RL Scaling](#on-policy--massively-parallel-rl-scaling) (8)
- [Network, Architecture & Representation Capacity](#network-architecture--representation-capacity) (8)
- [Actor-Critic Capacity & Update Ratios (UTD)](#actor-critic-capacity--update-ratios-utd) (4)
- [Data, Replay & Distributed Compute](#data-replay--distributed-compute) (7)
- [Barriers & Remedies](#barriers--remedies) (6)
- [Transferable Insights from LLM-RL](#transferable-insights-from-llm-rl) (5)
- [Open-Source Baselines & Benchmarks](#open-source-baselines--benchmarks)
- [Tag Legend](#tag-legend)
- [Related Awesome Lists](#related-awesome-lists)
- [Contributing & Maintenance](#contributing--maintenance)

## Problem-Driven Reading Roadmap

Start from the research or engineering question you are facing:

| Question | Where to Start | Key Papers |
|:---------|:---------------|:-----------|
| **Do predictable scaling laws even exist in deep RL?** | Start with empirical compute- and data-optimal scaling studies across self-play, value-based off-policy RL, and large-scale LLM policy-gradient compute allocation. | [Value-Based RL Scales Predictably (2025)](https://arxiv.org/abs/2502.04327), [Compute-Optimal Value RL (2025)](https://arxiv.org/abs/2508.14881), [Single-Agent RL Scaling Laws (2023)](https://arxiv.org/abs/2301.13442), [ScaleRL (2025)](https://arxiv.org/abs/2510.13786) |
| **Why does making my RL network wider or deeper hurt performance—and how do I fix it?** | Look at architectural simplicity bias, hyperspherical normalization, static sparsity, MoE routing, categorical value losses, and depth scaling in goal-conditioned RL. | [SimBa (2025)](https://openreview.net/forum?id=jXLiDKsuDo), [SimBaV2 (2025)](https://arxiv.org/abs/2502.15280), [1000-Layer CRL (2025)](https://openreview.net/forum?id=s0JVsx3bx1), [MoE for Deep RL (2024)](https://arxiv.org/abs/2402.08609), [Network Sparsity for Scaling DRL (2025)](https://proceedings.mlr.press/v267/ma25l.html), [Stop Regressing (HL-Gauss) (2024)](https://arxiv.org/abs/2403.03950) |
| **How do I scale on-policy RL (PPO) across thousands to 1M parallel environments without plateauing?** | Combine foundational PPO ablations with modern GPU-parallel scaling fixes: staggered resets, environment splitting/aggregation, adaptive batch sizing, and 1M-env hyperparameter co-scaling. | [What Matters in On-Policy RL (2021)](https://arxiv.org/abs/2006.05990), [Walk in Minutes (RSL-RL) (2021)](https://arxiv.org/abs/2109.11978), [SAPG (2024)](https://arxiv.org/abs/2407.20230), [Staggered Environment Resets (2025)](https://arxiv.org/abs/2511.21011), [Scaling PPO to 1M Envs (2026)](https://arxiv.org/abs/2603.06009), [Adaptive Batch Scaling (ABS) (2026)](https://arxiv.org/abs/2605.21557) |
| **How do I scale off-policy / critic capacity and high UTD ratios without TD-overfitting?** | Pair critic ensembles or regularized wide critics with resets, categorical targets, and GPU-parallel off-policy collection to win on both sample and wall-clock efficiency. | [REDQ (2021)](https://arxiv.org/abs/2101.05982), [Breaking the Replay Ratio Barrier (2023)](https://openreview.net/forum?id=OpC-9aBBVJe), [BRO (2024)](https://arxiv.org/abs/2405.16158), [Parallel Q-Learning (PQL) (2023)](https://arxiv.org/abs/2307.12983), [FastTD3 (2025)](https://arxiv.org/abs/2505.22642) |
| **Why do RL agents stop learning over time (plasticity loss, churn, rank collapse)?** | Read the core diagnostic chain: implicit under-parameterization, primacy bias, dormant neurons, effective learning rate decay under normalization, and policy/value churn. | [Implicit Under-Parameterization (2021)](https://arxiv.org/abs/2010.14498), [Primacy Bias (2022)](https://arxiv.org/abs/2205.07802), [Dormant Neurons (ReDo) (2023)](https://arxiv.org/abs/2302.12902), [Normalization & Effective LR (2024)](https://arxiv.org/abs/2407.01800), [CHAIN (Value/Policy Churn) (2024)](https://openreview.net/forum?id=cQoAgPBARc), [Horizon Reduction (2025)](https://arxiv.org/abs/2506.04168) |
| **What optimization lessons from LLM-RL actually transfer to general deep RL?** | Focus on general mechanisms: predictable compute curves, async staleness control, entropy collapse laws, and unbiased/asymmetric policy-gradient clipping. | [ScaleRL (2025)](https://arxiv.org/abs/2510.13786), [AReaL (2025)](https://arxiv.org/abs/2505.24298), [Entropy Mechanism of RL (2025)](https://arxiv.org/abs/2505.22617), [Dr. GRPO (2025)](https://arxiv.org/abs/2503.20783), [DAPO (2025)](https://arxiv.org/abs/2503.14476) |

## Why RL Scaling Is Hard (Mechanism Matrix)

Scaling deep RL differs fundamentally from supervised scaling: agents collect their own non-stationary data, targets are bootstrapped, and value or exploration errors compound across updates.

| Scaling Bottleneck | Observable Symptom | Verified Remedies | Representative Papers |
|:-------------------|:-------------------|:------------------|:----------------------|
| **Non-stationary targets & TD-overfitting** | Larger critics or higher UTD ratios fit noisy early targets and collapse on new data. | Categorical cross-entropy value losses (HL-Gauss), strong regularization, critic ensembles, compute-optimal UTD/batch allocation. | [Stop Regressing (HL-Gauss) (2024)](https://arxiv.org/abs/2403.03950), [BRO (2024)](https://arxiv.org/abs/2405.16158), [Value-Based RL Scales Predictably (2025)](https://arxiv.org/abs/2502.04327), [Compute-Optimal Value RL (2025)](https://arxiv.org/abs/2508.14881) |
| **Plasticity loss, primacy bias & dormant neurons** | Agent stops adapting to later transitions; active feature rank and non-zero activations decay. | Periodic full/partial resets, dormant neuron recycling, Normalize-and-Project, hyperspherical normalization, static network sparsity. | [Primacy Bias (2022)](https://arxiv.org/abs/2205.07802), [Dormant Neurons (ReDo) (2023)](https://arxiv.org/abs/2302.12902), [Normalization & Effective LR (2024)](https://arxiv.org/abs/2407.01800), [SimBaV2 (2025)](https://arxiv.org/abs/2502.15280), [Network Sparsity for Scaling DRL (2025)](https://proceedings.mlr.press/v267/ma25l.html) |
| **Feature rank collapse & attention collapse** | Wide MLPs or Transformer critics collapse to low-rank representations or degenerate attention distributions. | Residual simplicity-bias blocks, Soft MoE routing, attention entropy control, self-supervised/contrastive depth scaling. | [Implicit Under-Parameterization (2021)](https://arxiv.org/abs/2010.14498), [SimBa (2025)](https://openreview.net/forum?id=jXLiDKsuDo), [MoE for Deep RL (2024)](https://arxiv.org/abs/2402.08609), [TQL (2026)](https://arxiv.org/abs/2602.01439), [1000-Layer CRL (2025)](https://openreview.net/forum?id=s0JVsx3bx1) |
| **Parallel rollout synchronization & PPO stagnation** | Scaling parallel envs or batch size saturates early or oscillates around suboptimal plateaus. | Staggered environment resets, Split-and-Aggregate policies, adaptive batch scaling, fixed-minibatch 1M-env co-scaling. | [Staggered Environment Resets (2025)](https://arxiv.org/abs/2511.21011), [SAPG (2024)](https://arxiv.org/abs/2407.20230), [Adaptive Batch Scaling (ABS) (2026)](https://arxiv.org/abs/2605.21557), [Scaling PPO to 1M Envs (2026)](https://arxiv.org/abs/2603.06009) |
| **Value/policy churn & async staleness** | Rapid distribution shift across updates or stale async trajectories destabilize policy improvement. | Churn regularization (CHAIN), V-trace / decoupled staleness-aware PPO objectives. | [CHAIN (Value/Policy Churn) (2024)](https://openreview.net/forum?id=cQoAgPBARc), [Sample Factory (2020)](https://arxiv.org/abs/2006.11751), [AReaL (2025)](https://arxiv.org/abs/2505.24298) |
| **Entropy collapse & long-horizon credit decay** | Exploration vanishes prematurely under scaled policy gradients, or value errors explode over long horizons. | Asymmetric clipping (Clip-Higher), covariance-controlled updates (Clip-Cov / KL-Cov), hierarchical value/policy horizon reduction. | [Entropy Mechanism of RL (2025)](https://arxiv.org/abs/2505.22617), [DAPO (2025)](https://arxiv.org/abs/2503.14476), [Horizon Reduction (2025)](https://arxiv.org/abs/2506.04168) |

## Deep-Dive Topic Guides

Cross-paper syntheses and practitioner playbooks live under [`docs/topics/`](docs/topics/):

- [**On-Policy vs. Off-Policy Scaling Under Parallel Simulation**](docs/topics/on-policy-vs-off-policy-scaling.md) — Compares wall-clock throughput, sample efficiency, reset/staleness bottlenecks, and batch-size dynamics between massively parallel PPO (RSL-RL, SAPG, Staggered Resets, 1M-env PPO) and parallel off-policy Q-learning (PQL, FastTD3, BRO, SimBaV2).
- [**RL Scaling Stability Playbook (Diagnosis & Remedies)**](docs/topics/scaling-stability-playbook.md) — A practitioner checklist mapping concrete scaling failure symptoms (early stagnation, high-UTD collapse, depth/width degradation, attention collapse) to verified architectural and algorithmic fixes.
- [**Transferable Scaling Principles from LLM-RL to General Deep RL**](docs/topics/transferable-llm-rl-insights.md) — Distills which findings from ScaleRL, AReaL, DAPO, Dr. GRPO, and Entropy Mechanism generalize to continuous-control and classic RL—and which remain language-specific.

## Scaling Laws & Predictability

Papers that directly test whether RL performance improves predictably with model size, data, replay, or compute, including empirical scaling curves, Pareto frontiers, and cross-scale extrapolation.

| Title | Venue | Year | Axis / Finding | Code | Project |
|:------|:-----:|:----:|:---------------|:----:|:-------:|
| ![Star](https://img.shields.io/github/stars/prestonfu/model_scaling.svg?style=social&label=Star) <br>[**Compute-Optimal Scaling for Value-Based Deep RL**](https://arxiv.org/abs/2508.14881) <br> | arXiv | 2025 | `[scaling-law]` `[compute]` `[model-size]` `[utd]` `[critic]` Studies compute-optimal allocation across model capacity, batch size, and update-to-data ratio for online value-based RL, identifying TD-overfitting regimes in smaller critics and predictable scaling trade-offs at larger scales. | [GitHub](https://github.com/prestonfu/model_scaling) | [Project](https://value-scaling.github.io/) |
| ![Star](https://img.shields.io/github/stars/prestonfu/qscaled.svg?style=social&label=Star) <br>[**Value-Based Deep RL Scales Predictably**](https://arxiv.org/abs/2502.04327) <br> | ICML | 2025 | `[scaling-law]` `[data]` `[compute]` `[utd]` `[off-policy]` Finds predictable data/compute Pareto frontiers for off-policy value-based RL when UTD ratios, batch size, and RL-specific overfitting effects are jointly controlled. | [GitHub](https://github.com/prestonfu/qscaled) | [Project](https://value-scaling.github.io/) |
| <br>[**Scaling laws for single-agent reinforcement learning**](https://arxiv.org/abs/2301.13442) <br> | arXiv | 2023 | `[scaling-law]` `[model-size]` `[data]` `[compute]` Defines intrinsic performance and reports power-law scaling with model parameter count and environment interactions across single-agent RL tasks. | - | - |
| <br>[**Scaling Laws for a Multi-Agent Reinforcement Learning Model**](https://arxiv.org/abs/2210.00849) <br> | arXiv | 2022 | `[scaling-law]` `[model-size]` `[compute]` `[self-play]` Finds AlphaZero playing strength scales as a power law with parameter count when not compute-bottlenecked, and with compute for optimally sized agents. | - | - |
| <br>[**Scaling Scaling Laws with Board Games**](https://arxiv.org/abs/2104.03113) <br> | arXiv | 2021 | `[scaling-law]` `[compute]` `[self-play]` Uses AlphaZero on Hex to show problem size and train/test-time compute trade-offs can be extrapolated reliably from smaller runs. | - | - |

## On-Policy & Massively Parallel RL Scaling

Studies on scaling on-policy policy gradients (especially PPO) across large batch sizes, thousands to millions of parallel simulated environments, asynchronous actor-learner pipelines, and critical implementation choices.

| Title | Venue | Year | Axis / Finding | Code | Project |
|:------|:-----:|:----:|:---------------|:----:|:-------:|
| ![Star](https://img.shields.io/github/stars/daisophila/ABS.svg?style=social&label=Star) <br>[**Scalable On-Policy Reinforcement Learning via Adaptive Batch Scaling**](https://arxiv.org/abs/2605.21557) <br> | ICML | 2026 | `[on-policy]` `[batch-size]` `[plasticity]` `[instability]` Challenges fixed batch sizes in on-policy RL by scaling batch size inversely to policy behavioral divergence, reconciling early plasticity with late-stage large-batch convergence. | [GitHub](https://github.com/daisophila/ABS) | - |
| <br>[**Preventing Learning Stagnation in PPO by Scaling to 1 Million Parallel Environments**](https://arxiv.org/abs/2603.06009) <br> | RLC | 2026 | `[on-policy]` `[policy-gradient]` `[parallelism]` `[batch-size]` `[instability]` Models PPO's outer rollout loop as stochastic optimization and shows scaling to 1M parallel environments with principled step-size/minibatch co-scaling removes plateaus up to 1T transitions. | - | - |
| ![Star](https://img.shields.io/github/stars/siddharthbharthulwar/staggered-resets.svg?style=social&label=Star) <br>[**Staggered Environment Resets Improve Massively Parallel On-Policy Reinforcement Learning**](https://arxiv.org/abs/2511.21011) <br> | NeurIPS | 2025 | `[on-policy]` `[parallelism]` `[batch-size]` `[robotics]` `[instability]` Shows synchronous environment resets induce severe artificial non-stationarity in massively parallel PPO, and staggering reset horizons restores uniform state visitation and scaling. | [GitHub](https://github.com/siddharthbharthulwar/staggered-resets) | - |
| ![Star](https://img.shields.io/github/stars/jayeshs999/sapg.svg?style=social&label=Star) <br>[**SAPG: Split and Aggregate Policy Gradients**](https://arxiv.org/abs/2407.20230) <br> | ICML | 2024 | `[on-policy]` `[policy-gradient]` `[parallelism]` `[robotics]` Mitigates PPO performance saturation across tens of thousands of GPU-parallel environments by splitting environments across diverse follower policies and aggregating data via importance sampling. | [GitHub](https://github.com/jayeshs999/sapg) | - |
| ![Star](https://img.shields.io/github/stars/PufferAI/PufferLib.svg?style=social&label=Star) <br>[**PufferLib: Making Reinforcement Learning Libraries and Environments Play Nice**](https://arxiv.org/abs/2406.12905) <br> | arXiv | 2024 | `[on-policy]` `[parallelism]` `[async]` `[compute]` `[implementation]` Analyzes environment-vectorization and emulation bottlenecks that cap RL throughput, enabling standard on-policy learners to scale to millions of steps per second across complex environments. | [GitHub](https://github.com/PufferAI/PufferLib) | - |
| ![Star](https://img.shields.io/github/stars/leggedrobotics/rsl_rl.svg?style=social&label=Star) <br>[**Learning to Walk in Minutes Using Massively Parallel Deep Reinforcement Learning**](https://arxiv.org/abs/2109.11978) <br> | CoRL | 2021 | `[on-policy]` `[parallelism]` `[batch-size]` `[robotics]` `[implementation]` Demonstrates that scaling GPU-parallel physics simulation to thousands of robots with adapted PPO rollout and hyperparameter choices compresses locomotion training to minutes while analyzing env-count trade-offs. | [GitHub](https://github.com/leggedrobotics/rsl_rl) | - |
| <br>[**What Matters In On-Policy Reinforcement Learning? A Large-Scale Empirical Study**](https://arxiv.org/abs/2006.05990) <br> | ICLR | 2021 | `[on-policy]` `[policy-gradient]` `[actor]` `[critic]` `[batch-size]` `[parallelism]` `[normalization]` `[implementation]` Large-scale ablation of PPO-style on-policy RL showing that policy initialization, actor/critic capacity choices, observation normalization, data reuse, batch size, and parallel environments strongly govern sample and wall-clock scaling. | - | - |
| ![Star](https://img.shields.io/github/stars/alex-petrenko/sample-factory.svg?style=social&label=Star) <br>[**Sample Factory: Egocentric 3D Control from Pixels at 100000 FPS with Asynchronous Reinforcement Learning**](https://arxiv.org/abs/2006.11751) <br> | ICML | 2020 | `[on-policy]` `[async]` `[parallelism]` `[compute]` `[distributed]` Decouples simulation, GPU inference, and learning with V-trace off-policy correction to reach >100K FPS on a single node, quantifying throughput versus policy-lag trade-offs. | [GitHub](https://github.com/alex-petrenko/sample-factory) | - |

## Network, Architecture & Representation Capacity

Papers investigating parameter count, depth, width, normalization-friendly backbones, Transformers, Mixture-of-Experts (MoE), and network sparsity under RL objectives.

| Title | Venue | Year | Axis / Finding | Code | Project |
|:------|:-----:|:----:|:---------------|:----:|:-------:|
| ![Star](https://img.shields.io/github/stars/pd-perry/TQL.svg?style=social&label=Star) <br>[**TQL: Scaling Q-Functions with Transformers by Preventing Attention Collapse**](https://arxiv.org/abs/2602.01439) <br> | arXiv | 2026 | `[transformer]` `[critic]` `[model-size]` `[instability]` `[entropy]` Identifies attention collapse as a primary failure mode when scaling Transformer value functions and stabilizes larger Q-functions by controlling attention entropy. | [GitHub](https://github.com/pd-perry/TQL) | - |
| ![Star](https://img.shields.io/github/stars/DAVIAN-Robotics/SimbaV2.svg?style=social&label=Star) <br>[**Hyperspherical Normalization for Scalable Deep Reinforcement Learning**](https://arxiv.org/abs/2502.15280) <br> | ICML | 2025 | `[model-size]` `[normalization]` `[representation]` `[utd]` `[critic]` Combines hyperspherical weight/feature normalization with distributional value estimation and reward scaling (SimBaV2) to maintain stable gradients while scaling parameters and UTD ratios. | [GitHub](https://github.com/DAVIAN-Robotics/SimbaV2) | - |
| ![Star](https://img.shields.io/github/stars/wang-kevin3290/scaling-crl.svg?style=social&label=Star) <br>[**1000 Layer Networks for Self-Supervised RL: Scaling Depth Can Enable New Goal-Reaching Capabilities**](https://openreview.net/forum?id=s0JVsx3bx1) <br> | NeurIPS | 2025 | `[depth]` `[representation]` `[robotics]` Shows contrastive goal-conditioned RL can scale up to 1024 layers, with network depth improving goal-reaching performance and enabling qualitatively new emergent behaviors. | [GitHub](https://github.com/wang-kevin3290/scaling-crl) | [Project](https://wang-kevin3290.github.io/scaling-crl/) |
| ![Star](https://img.shields.io/github/stars/lilucse/SparseNetwork4DRL.svg?style=social&label=Star) <br>[**Network Sparsity Unlocks the Scaling Potential of Deep Reinforcement Learning**](https://proceedings.mlr.press/v267/ma25l.html) <br> | ICML | 2025 | `[sparsity]` `[model-size]` `[plasticity]` `[representation]` Shows that static one-shot random network sparsity prior to training reduces plasticity loss and gradient interference, unlocking parameter scaling where naive dense networks degrade. | [GitHub](https://github.com/lilucse/SparseNetwork4DRL) | - |
| ![Star](https://img.shields.io/github/stars/SonyResearch/simba.svg?style=social&label=Star) <br>[**SimBa: Simplicity Bias for Scaling Up Parameters in Deep Reinforcement Learning**](https://openreview.net/forum?id=jXLiDKsuDo) <br> | ICLR | 2025 | `[model-size]` `[representation]` `[normalization]` Shows residual MLP blocks paired with observation and layer normalization allow larger RL networks to improve sample efficiency where plain MLP scaling degrades. | [GitHub](https://github.com/SonyResearch/simba) | [Project](https://sonyresearch.github.io/simba/) |
| <br>[**Mixtures of Experts Unlock Parameter Scaling for Deep RL**](https://arxiv.org/abs/2402.08609) <br> | ICML | 2024 | `[model-size]` `[moe]` `[representation]` Finds Soft MoE modules make value-based Atari agents consistently parameter-scalable, whereas naive dense widening often degrades performance. | [GitHub](https://github.com/google/dopamine/tree/master/dopamine/labs/moes) | - |
| <br>[**Offline Actor-Critic Reinforcement Learning Scales to Large Models**](https://arxiv.org/abs/2402.05546) <br> | ICML | 2024 | `[model-size]` `[transformer]` `[actor]` `[critic]` `[offline-rl]` `[robotics]` Shows offline actor-critic RL can scale to large Transformer models and outperform supervised policy-learning baselines on multi-task continuous-control datasets. | - | - |
| <br>[**Bigger, Better, Faster: Human-level Atari with human-level efficiency**](https://arxiv.org/abs/2305.19452) <br> | ICML | 2023 | `[width]` `[critic]` `[replay]` `[plasticity]` Shows wider value-estimation networks succeed in Atari 100K when paired with stabilizing choices including periodic resets, weight decay, and annealed discount/horizon schedules. | [GitHub](https://github.com/google-research/google-research/tree/master/bigger_better_faster) | - |

## Actor-Critic Capacity & Update Ratios (UTD)

Papers examining critic capacity, categorical/distributional value objectives, actor-vs-critic bottlenecks, high update-to-data (UTD) / replay ratios, and critic overfitting.

| Title | Venue | Year | Axis / Finding | Code | Project |
|:------|:-----:|:----:|:---------------|:----:|:-------:|
| ![Star](https://img.shields.io/github/stars/naumix/BiggerRegularizedOptimistic.svg?style=social&label=Star) <br>[**Bigger, Regularized, Optimistic: scaling for compute and sample-efficient continuous control**](https://arxiv.org/abs/2405.16158) <br> | NeurIPS | 2024 | `[critic]` `[model-size]` `[normalization]` `[utd]` `[robotics]` Finds strong critic regularization (LayerNorm, weight decay, resets) unlocks larger critic networks, while optimistic exploration converts extra capacity into continuous-control gains. | [GitHub](https://github.com/naumix/BiggerRegularizedOptimistic) | [Project](https://sites.google.com/view/bro-agent/) |
| <br>[**Stop Regressing: Training Value Functions via Classification for Scalable Deep RL**](https://arxiv.org/abs/2403.03950) <br> | ICML | 2024 | `[critic]` `[representation]` `[instability]` `[model-size]` Replacing MSE value regression with categorical cross-entropy (HL-Gauss) substantially improves scalability of large value networks under noisy, non-stationary targets. | - | - |
| <br>[**Sample-Efficient Reinforcement Learning by Breaking the Replay Ratio Barrier**](https://openreview.net/forum?id=OpC-9aBBVJe) <br> | ICLR | 2023 | `[utd]` `[replay]` `[plasticity]` Demonstrates that extreme replay / UTD ratios become productive rather than destructive when full or partial parameter resets counter high-update training pathologies. | - | - |
| ![Star](https://img.shields.io/github/stars/watchernyu/REDQ.svg?style=social&label=Star) <br>[**Randomized Ensembled Double Q-Learning: Learning Fast Without a Model**](https://arxiv.org/abs/2101.05982) <br> | ICLR | 2021 | `[critic]` `[utd]` `[replay]` `[off-policy]` Makes high UTD ratios feasible in model-free continuous control by combining Q-function ensembles with randomized in-target minimization to control overestimation bias. | [GitHub](https://github.com/watchernyu/REDQ) | - |

## Data, Replay & Distributed Compute

Studies on scaling offline RL datasets, replay buffer dynamics, massively parallel off-policy learners, and distributed accelerator throughput under RL objectives.

| Title | Venue | Year | Axis / Finding | Code | Project |
|:------|:-----:|:----:|:---------------|:----:|:-------:|
| ![Star](https://img.shields.io/github/stars/younggyoseo/FastTD3.svg?style=social&label=Star) <br>[**FastTD3: Simple, Fast, and Capable Reinforcement Learning for Humanoid Control**](https://arxiv.org/abs/2505.22642) <br> | arXiv | 2025 | `[off-policy]` `[parallelism]` `[batch-size]` `[critic]` `[robotics]` `[compute]` Combines GPU-parallel simulation, large-batch off-policy updates, distributional critics, and compiled execution to match or beat PPO wall-clock scaling on complex humanoid suites. | [GitHub](https://github.com/younggyoseo/FastTD3) | - |
| <br>[**Q-Transformer: Scalable Offline Reinforcement Learning via Autoregressive Q-Functions**](https://arxiv.org/abs/2309.10150) <br> | CoRL | 2023 | `[offline-rl]` `[transformer]` `[critic]` `[robotics]` `[data]` Uses per-dimension autoregressive Transformer Q-functions trained with offline TD backups to scale Q-learning over large real-world robotic manipulation datasets. | - | [Project](https://qtransformer.github.io/) |
| ![Star](https://img.shields.io/github/stars/Improbable-AI/pql.svg?style=social&label=Star) <br>[**Parallel Q-Learning: Scaling Off-policy Reinforcement Learning under Massively Parallel Simulation**](https://arxiv.org/abs/2307.12983) <br> | ICML | 2023 | `[off-policy]` `[parallelism]` `[replay]` `[compute]` `[robotics]` Scales off-policy Q-learning to tens of thousands of GPU-parallel environments by decoupling rollout collection, policy updates, and critic updates, outperforming PPO in wall-clock speed. | [GitHub](https://github.com/Improbable-AI/pql) | - |
| <br>[**Offline Q-Learning on Diverse Multi-Task Data Both Scales And Generalizes**](https://arxiv.org/abs/2211.15144) <br> | ICLR | 2023 | `[offline-rl]` `[data]` `[model-size]` `[critic]` Shows offline Q-learning with ResNets, distributional backups, and normalization scales to diverse multi-task Atari datasets and up to 80M-parameter networks. | - | [Project](https://sites.google.com/view/offline-rl-atari/) |
| <br>[**Revisiting Fundamentals of Experience Replay**](https://arxiv.org/abs/2007.06700) <br> | ICML | 2020 | `[replay]` `[utd]` `[data]` `[off-policy]` Systematically evaluates replay capacity and age-of-data vs. replay ratio, showing larger buffers help n-step Q-learning while optimal replay settings remain algorithm-dependent. | [GitHub](https://github.com/google-research/google-research/tree/master/experience_replay) | - |
| ![Star](https://img.shields.io/github/stars/google-research/seed_rl.svg?style=social&label=Star) <br>[**SEED RL: Scalable and Efficient Deep-RL with Accelerated Central Inference**](https://arxiv.org/abs/1910.06591) <br> | ICLR | 2020 | `[distributed]` `[compute]` `[data]` `[async]` Scales actor-learner throughput via centralized accelerator inference and gRPC streaming, substantially reducing experiment cost and latency at millions of frames per second. | [GitHub](https://github.com/google-research/seed_rl) | - |
| ![Star](https://img.shields.io/github/stars/google-research/batch_rl.svg?style=social&label=Star) <br>[**An Optimistic Perspective on Offline Reinforcement Learning**](https://arxiv.org/abs/1907.04543) <br> | ICML | 2020 | `[offline-rl]` `[data]` `[replay]` Shows robust distributional/ensemble Q-learning on large logged DQN replay datasets can outperform the logging agent, highlighting dataset scale and diversity effects. | [GitHub](https://github.com/google-research/batch_rl) | [Project](https://offline-rl.github.io/) |

## Barriers & Remedies

Diagnostic and mechanistic papers explaining why RL scaling fails—plasticity loss, primacy bias, dormant neurons, feature rank collapse, policy/value churn, effective learning rate decay, and long-horizon degradation—alongside targeted remedies.

| Title | Venue | Year | Axis / Finding | Code | Project |
|:------|:-----:|:----:|:---------------|:----:|:-------:|
| ![Star](https://img.shields.io/github/stars/seohongpark/horizon-reduction.svg?style=social&label=Star) <br>[**Horizon Reduction Makes RL Scalable**](https://arxiv.org/abs/2506.04168) <br> | NeurIPS | 2025 | `[offline-rl]` `[data]` `[horizon]` `[hierarchy]` Identifies long horizons as a core bottleneck for offline RL scaling on billion-transition goal-conditioned benchmarks, showing value and policy horizon reduction (SHARSA) restores scaling. | [GitHub](https://github.com/seohongpark/horizon-reduction) | - |
| <br>[**Normalization and effective learning rates in reinforcement learning**](https://arxiv.org/abs/2407.01800) <br> | NeurIPS | 2024 | `[normalization]` `[plasticity]` `[instability]` Shows normalization layers can implicitly decay effective learning rates via parameter-norm growth under non-stationary RL targets, proposing Normalize-and-Project to preserve plasticity. | - | - |
| ![Star](https://img.shields.io/github/stars/bluecontra/CHAIN.svg?style=social&label=Star) <br>[**Improving Deep Reinforcement Learning by Reducing the Chain Effect of Value and Policy Churn**](https://openreview.net/forum?id=cQoAgPBARc) <br> | NeurIPS | 2024 | `[instability]` `[critic]` `[actor]` Identifies compounding value and policy churn across mini-batch updates and reduces it with a lightweight regularizer across value-based, policy-gradient, and actor-critic agents. | [GitHub](https://github.com/bluecontra/CHAIN) | [Project](https://bluecontra.github.io/CHAIN/) |
| <br>[**The Dormant Neuron Phenomenon in Deep Reinforcement Learning**](https://arxiv.org/abs/2302.12902) <br> | ICML | 2023 | `[plasticity]` `[representation]` Finds inactive (dormant) neurons accumulate during RL training, shrinking effective network capacity, and proposes periodic dormant-neuron recycling (ReDo) to restore expressivity. | - | - |
| ![Star](https://img.shields.io/github/stars/evgenii-nikishin/rl_with_resets.svg?style=social&label=Star) <br>[**The Primacy Bias in Deep Reinforcement Learning**](https://arxiv.org/abs/2205.07802) <br> | ICML | 2022 | `[plasticity]` `[replay]` `[instability]` Shows early overfitting to initial replay transitions permanently impairs later learning, and periodic partial parameter resets improve both Atari 100K and continuous-control scaling. | [GitHub](https://github.com/evgenii-nikishin/rl_with_resets) | - |
| <br>[**Implicit Under-Parameterization Inhibits Data-Efficient Deep Reinforcement Learning**](https://arxiv.org/abs/2010.14498) <br> | ICLR | 2021 | `[representation]` `[critic]` `[instability]` Demonstrates that bootstrapped TD updates collapse learned feature rank, causing over-parameterized value networks to behave like low-capacity models. | - | [Project](https://agarwl.github.io/iup/) |

## Transferable Insights from LLM-RL

Strictly gated crossover papers from LLM-RL / RLVR that uncover generalizable RL compute scaling laws, asynchronous staleness mechanics, entropy collapse laws, or policy-gradient optimization principles relevant beyond language modeling.

| Title | Venue | Year | Axis / Finding | Code | Project |
|:------|:-----:|:----:|:---------------|:----:|:-------:|
| <br>[**The Art of Scaling Reinforcement Learning Compute for LLMs**](https://arxiv.org/abs/2510.13786) <br> | arXiv | 2025 | `[llm-rl-transfer]` `[scaling-law]` `[compute]` `[policy-gradient]` `[normalization]` Fits sigmoidal RL compute-performance curves across >400K GPU-hours, separating asymptotic ceiling from compute efficiency and isolating how loss aggregation, normalization, and clipping govern predictable RL compute scaling. | - | [Project](https://www.devvrit.com/scalerl_curve_fitting) |
| ![Star](https://img.shields.io/github/stars/inclusionAI/AReaL.svg?style=social&label=Star) <br>[**AReaL: A Large-Scale Asynchronous Reinforcement Learning System for Language Reasoning**](https://arxiv.org/abs/2505.24298) <br> | arXiv | 2025 | `[llm-rl-transfer]` `[async]` `[distributed]` `[policy-gradient]` `[compute]` Decouples rollout generation from training with bounded staleness and a decoupled PPO objective, providing transferable evidence on how staleness bounds control throughput-quality scaling in asynchronous policy-gradient systems. | [GitHub](https://github.com/inclusionAI/AReaL) | - |
| <br>[**The Entropy Mechanism of Reinforcement Learning for Reasoning Language Models**](https://arxiv.org/abs/2505.22617) <br> | arXiv | 2025 | `[llm-rl-transfer]` `[entropy]` `[policy-gradient]` `[instability]` Derives an empirical entropy-performance scaling law and shows policy entropy decay is driven by action-probability/logit-update covariance, proposing covariance-aware update control (Clip-Cov / KL-Cov) to prevent premature exploration collapse. | - | - |
| ![Star](https://img.shields.io/github/stars/sail-sg/understand-r1-zero.svg?style=social&label=Star) <br>[**Understanding R1-Zero-Like Training: A Critical Perspective**](https://arxiv.org/abs/2503.20783) <br> | arXiv | 2025 | `[llm-rl-transfer]` `[policy-gradient]` `[normalization]` `[implementation]` Identifies horizon-length and variance-normalization optimization biases in critic-free group-relative policy optimization (GRPO), proposing an unbiased estimator relevant to general critic-free policy-gradient scaling. | [GitHub](https://github.com/sail-sg/understand-r1-zero) | - |
| ![Star](https://img.shields.io/github/stars/BytedTsinghua-SIA/DAPO.svg?style=social&label=Star) <br>[**DAPO: An Open-Source LLM Reinforcement Learning System at Scale**](https://arxiv.org/abs/2503.14476) <br> | arXiv | 2025 | `[llm-rl-transfer]` `[policy-gradient]` `[entropy]` `[batch-size]` `[implementation]` Systematically ablates large-scale policy-gradient stability levers—asymmetric clipping (Clip-Higher) to avoid entropy collapse, dynamic filtering of zero-variance groups, and per-step loss aggregation—that transfer to scaled on-policy RL. | [GitHub](https://github.com/BytedTsinghua-SIA/DAPO) | [Project](https://dapo-sia.github.io/) |

## Open-Source Baselines & Benchmarks

Verified repositories useful for reproducing scaling laws, stress-testing network/UTD scaling, or running massively parallel RL experiments:

| Library / Suite | Focus / Paradigm | Description |
|:----------------|:-----------------|:------------|
| ![Star](https://img.shields.io/github/stars/prestonfu/qscaled.svg?style=social&label=Star) <br>[**qscaled & model_scaling**](https://github.com/prestonfu/qscaled) | Value-Based / Scaling Laws | Official scaling-law evaluation library and compute-optimal experiment suite accompanying *Value-Based Deep RL Scales Predictably* and *Compute-Optimal Scaling for Value-Based Deep RL*. |
| ![Star](https://img.shields.io/github/stars/DAVIAN-Robotics/SimbaV2.svg?style=social&label=Star) <br>[**SimBa / SimBaV2**](https://github.com/DAVIAN-Robotics/SimbaV2) | Off-Policy & On-Policy Backbones | Official JAX/PyTorch implementations of residual simplicity-bias and hyperspherically normalized architectures for scaling parameter count and UTD ratios in deep RL. |
| ![Star](https://img.shields.io/github/stars/naumix/BiggerRegularizedOptimistic.svg?style=social&label=Star) <br>[**BRO (Bigger, Regularized, Optimistic)**](https://github.com/naumix/BiggerRegularizedOptimistic) | High-UTD Off-Policy Continuous Control | Reference implementation for scaling regularized large critics with optimistic exploration across DMControl, Meta-World, and MyoSuite. |
| ![Star](https://img.shields.io/github/stars/younggyoseo/FastTD3.svg?style=social&label=Star) <br>[**FastTD3**](https://github.com/younggyoseo/FastTD3) | Massively Parallel Off-Policy | Lightweight, `torch.compile`-accelerated large-batch distributional TD3 baseline for GPU-parallel humanoid and locomotion control (IsaacLab, MuJoCo Playground, HumanoidBench). |
| ![Star](https://img.shields.io/github/stars/leggedrobotics/rsl_rl.svg?style=social&label=Star) <br>[**RSL-RL**](https://github.com/leggedrobotics/rsl_rl) | Massively Parallel On-Policy (PPO) | Fast GPU-native on-policy RL library widely used as the standard PPO baseline for massively parallel legged locomotion and humanoid simulation. |
| ![Star](https://img.shields.io/github/stars/PufferAI/PufferLib.svg?style=social&label=Star) <br>[**PufferLib**](https://github.com/PufferAI/PufferLib) | High-Throughput Vectorized RL | High-throughput environment vectorization, emulation, and million-FPS on-policy training suite spanning Atari, NetHack, Neural MMO, and custom C/GPU environments. |
| ![Star](https://img.shields.io/github/stars/alex-petrenko/sample-factory.svg?style=social&label=Star) <br>[**Sample Factory**](https://github.com/alex-petrenko/sample-factory) | Asynchronous On-Policy RL | Single-machine high-throughput asynchronous PPO/APPO framework achieving >100K FPS on 3D visual control with V-trace off-policy correction. |
| ![Star](https://img.shields.io/github/stars/vwxyzjn/cleanrl.svg?style=social&label=Star) <br>[**CleanRL**](https://github.com/vwxyzjn/cleanrl) | Single-File Reference Baselines | Self-contained, single-file implementations of PPO, DQN, SAC, TD3, and EnvPool/Isaac variants—ideal for controlled implementation-detail and scaling ablations. |
| ![Star](https://img.shields.io/github/stars/isaac-sim/IsaacLab.svg?style=social&label=Star) <br>[**Isaac Lab**](https://github.com/isaac-sim/IsaacLab) | GPU-Parallel Benchmark Suite | Modular NVIDIA GPU-accelerated robotics simulation framework for studying massively parallel locomotion, manipulation, and multi-task embodied RL scaling. |
| ![Star](https://img.shields.io/github/stars/google-deepmind/mujoco_playground.svg?style=social&label=Star) <br>[**MuJoCo Playground**](https://github.com/google-deepmind/mujoco_playground) | GPU-Parallel Benchmark Suite (JAX/MJX) | Open-source GPU-accelerated MuJoCo/MJX robotics and control benchmark suite supporting fast parallel PPO and off-policy scaling experiments. |
| ![Star](https://img.shields.io/github/stars/inclusionAI/AReaL.svg?style=social&label=Star) <br>[**AReaL**](https://github.com/inclusionAI/AReaL) | Async Distributed RL (LLM-RL Transfer) | Large-scale asynchronous rollout-learner RL system with staleness-aware decoupled PPO, serving as a systems reference for async policy-gradient scaling. |
| ![Star](https://img.shields.io/github/stars/volcengine/verl.svg?style=social&label=Star) <br>[**verl**](https://github.com/volcengine/verl) | Distributed Policy-Gradient Engine (LLM-RL) | Production distributed RL engine (HybridFlow) powering DAPO and large-scale policy-gradient experiments; useful reference for distributed actor-critic/critic-free orchestration. |

## Tag Legend

<details>
<summary>Click to expand tag taxonomy used in <code>Axis / Finding</code></summary>

| Tag | Meaning |
|:----|:--------|
| `[scaling-law]` | Empirical power laws, sigmoidal compute curves, or cross-scale predictability. |
| `[model-size]` | Parameter count scaling across backbone, actor, or critic networks. |
| `[depth]` | Scaling network depth (up to hundreds or 1000+ layers). |
| `[width]` | Scaling hidden layer width and dense capacity. |
| `[sparsity]` | Static or dynamic parameter sparsity for parameter efficiency and plasticity. |
| `[representation]` | Feature rank, representation collapse, or representation-focused scaling. |
| `[transformer]` | Transformer architectures trained under RL objectives. |
| `[moe]` | Mixture-of-Experts routing for parameter-scalable RL. |
| `[actor]` | Policy network capacity, optimization, or policy-gradient behavior. |
| `[critic]` | Value/Q-function capacity, loss formulation, ensembles, or critic overfitting. |
| `[on-policy]` | On-policy RL (PPO, TRPO, policy-gradient) scaling dynamics. |
| `[policy-gradient]` | Policy-gradient estimators, clipping, advantage normalization, or entropy dynamics. |
| `[off-policy]` | Off-policy value-based or actor-critic RL scaling. |
| `[offline-rl]` | Scaling RL objectives on static multi-task or large replay datasets. |
| `[self-play]` | Self-play compute and parameter scaling (e.g., AlphaZero-style agents). |
| `[batch-size]` | Rollout or SGD batch size scaling and adaptive batching. |
| `[parallelism]` | Massively parallel environment simulation (thousands to 1M+ envs). |
| `[async]` | Asynchronous rollout-learner decoupling and policy staleness control. |
| `[utd]` | Update-to-data ratio / replay ratio scaling. |
| `[replay]` | Experience replay buffer capacity, sampling, and primacy effects. |
| `[data]` | Environment interaction budget or dataset scale and diversity. |
| `[compute]` | Compute-optimal resource allocation across model, data, and updates. |
| `[distributed]` | Multi-actor, centralized-inference, or cluster-scale RL systems. |
| `[robotics]` | Continuous control, locomotion, manipulation, or embodied RL benchmarks. |
| `[plasticity]` | Plasticity loss, primacy bias, dormant neurons, and resets. |
| `[normalization]` | LayerNorm, hyperspherical normalization, and effective learning rate dynamics. |
| `[instability]` | Bootstrapping amplification, value/policy churn, attention collapse, or divergence. |
| `[entropy]` | Policy entropy decay, entropy collapse, and exploration preservation. |
| `[horizon]` | Long-horizon credit assignment and horizon-reduction scaling bottlenecks. |
| `[hierarchy]` | Hierarchical or multi-step abstractions aiding scaling. |
| `[implementation]` | Critical algorithmic and low-level implementation ablations affecting scale. |
| `[llm-rl-transfer]` | Generalizable RL scaling or optimization findings originating from LLM-RL. |

</details>

## Related Awesome Lists

Looking for adjacent topics intentionally kept out of scope here?

- [**Awesome-Distributed-RL**](https://github.com/NoakLiu/Awesome-Distributed-RL) — Distributed RL systems, frameworks, and actor-learner infrastructure.
- [**Awesome-RL-for-LRMs**](https://github.com/TsinghuaC3I/Awesome-RL-for-LRMs) — Reinforcement learning specifically for Large Reasoning Models (LLMs/RLVR).
- [**awesome-rl (Benchflow)**](https://github.com/benchflow-ai/awesome-rl) — RL for LLM agents, environments, and verifiable rewards.
- [**Awesome-ScalingLaws**](https://github.com/RZFan525/Awesome-ScalingLaws) — General neural scaling laws (predominantly supervised pretraining and LLMs).
- [**awesome-deep-rl**](https://github.com/kengz/awesome-deep-rl) — Broad foundational catalog of deep reinforcement learning resources.

## Contributing & Maintenance

We prioritize **signal-to-noise ratio over raw volume**. Before opening a Pull Request:

1. Review the inclusion boundary and 5-point rubric in [docs/curation-rubric.md](docs/curation-rubric.md).
2. Edit the canonical YAML files under `data/` (`data/papers.yaml`, `data/codebases.yaml`, `data/roadmap.yaml`) rather than editing `README.md` directly.
3. Regenerate `README.md` and validate locally:

```bash
python3 scripts/render_readme.py
python3 scripts/validate.py
```

For details on the biweekly scheduled maintenance workflow, see [docs/maintenance-sop.md](docs/maintenance-sop.md).
