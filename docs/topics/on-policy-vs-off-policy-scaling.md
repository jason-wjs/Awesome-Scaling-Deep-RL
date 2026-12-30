# On-Policy vs. Off-Policy Scaling Under Parallel Simulation

GPU-accelerated physics engines (Isaac Gym / Isaac Lab, MuJoCo MJX / MuJoCo Playground, Brax)
and ultra-fast C/GPU vectorizers (PufferLib, Sample Factory) fundamentally changed the scaling
trade-off between on-policy and off-policy deep RL.

---

## 1. Side-by-Side Scaling Comparison

| Dimension | Massively Parallel On-Policy (PPO Family) | Massively Parallel Off-Policy (Q / Actor-Critic Family) |
|:----------|:------------------------------------------|:------------------------------------------------------|
| **Primary Scaling Lever** | Parallel environment count ($10^3 \rightarrow 10^6$), rollout batch size, wall-clock throughput | Replay buffer diversity, large batch + distributional critic, UTD ratio, decoupled learner updates |
| **Canonical Works** | [Walk in Minutes](https://arxiv.org/abs/2109.11978), [SAPG](https://arxiv.org/abs/2407.20230), [Staggered Resets](https://arxiv.org/abs/2511.21011), [1M-Env PPO](https://arxiv.org/abs/2603.06009), [ABS](https://arxiv.org/abs/2605.21557) | [PQL](https://arxiv.org/abs/2307.12983), [FastTD3](https://arxiv.org/abs/2505.22642), [BRO](https://arxiv.org/abs/2405.16158), [SimBaV2](https://arxiv.org/abs/2502.15280), [Value RL Scales Predictably](https://arxiv.org/abs/2502.04327) |
| **Sample Efficiency** | Low-to-moderate; discards data after a few epochs | High; reuses transitions via replay buffer |
| **Wall-Clock Speed** | Historically dominant when simulation is cheap (>100K–1M FPS) | Increasingly competitive or faster on complex continuous control once batched & compiled (PQL, FastTD3) |
| **Dominant Scaling Failure** | Synchronous reset non-stationarity, early plateauing/thrashing from step-size vs. gradient noise, redundant exploration across envs | TD-overfitting, critic overestimation, plasticity loss / primacy bias, rank collapse |
| **Key Scaling Remedies** | Staggered resets, Split-and-Aggregate (SAPG), fixed-minibatch co-scaling, adaptive batch scaling (ABS) | Categorical/distributional critics (HL-Gauss / C51), LayerNorm / hyperspherical norm, resets, decoupled actor/critic updates |

---

## 2. Why Naive Massively Parallel PPO Saturates—and How Modern Fixes Work

1. **Synchronous Reset Non-Stationarity** ([Staggered Environment Resets, NeurIPS 2025](https://arxiv.org/abs/2511.21011)):
   When thousands of environments reset simultaneously on fixed horizons, successive PPO updates
   alternate between early-episode and late-episode state distributions. Staggering initial episode
   progress/resets restores stationary visitation across batches.
2. **Redundant Rollout Diversity** ([SAPG, ICML 2024](https://arxiv.org/abs/2407.20230)):
   Beyond ~10K environments, sampling from a single stochastic policy yields diminishing marginal
   exploration. Splitting environments across diverse follower policies and aggregating updates
   into a leader via importance sampling breaks the plateau.
3. **Outer-Loop Noise vs. Step-Size Thrashing** ([Scaling PPO to 1M Envs, RLC 2026](https://arxiv.org/abs/2603.06009)):
   Treating PPO's rollout-and-update cycle as stochastic optimization reveals that plateaus arise
   when effective step size exceeds gradient signal-to-noise. Scaling parallel environments up to
   1M while keeping minibatch size and learning rate properly co-scaled removes stagnation up to
   1 trillion transitions.
4. **Static Batch Size Mismatch Across Training** ([Adaptive Batch Scaling, ICML 2026](https://arxiv.org/abs/2605.21557)):
   Early training is highly non-stationary and benefits from smaller, frequent updates (plasticity),
   whereas late training is quasi-stationary and benefits from large batches (variance reduction).

---

## 3. Why Parallel Off-Policy Is Catching Up in Wall-Clock Time

Classic off-policy RL (SAC, TD3, DQN) was bottlenecked by tiny batch sizes, Python overhead, and
fragile high-UTD critics. Two parallel shifts reversed that bottleneck:

- **Decoupled & Batched Throughput:** [Parallel Q-Learning (ICML 2023)](https://arxiv.org/abs/2307.12983)
  and [FastTD3 (2025)](https://arxiv.org/abs/2505.22642) pair thousands of GPU-simulated
  environments with large-batch, `torch.compile`-accelerated distributional critic updates—matching
  or beating PPO wall-clock times on humanoid benchmarks while using orders of magnitude fewer samples.
- **Compute-Optimal Scaling Laws:** [Value-Based Deep RL Scales Predictably (ICML 2025)](https://arxiv.org/abs/2502.04327)
  and [Compute-Optimal Scaling for Value-Based Deep RL (2025)](https://arxiv.org/abs/2508.14881)
  show that once TD-overfitting is controlled (via adequate critic capacity, batch size, and UTD
  allocation), off-policy value learning follows predictable data-compute Pareto frontiers.

---

## 4. Practical Selection Heuristic

- **Ultra-cheap simulation (≥ 100K FPS) + simple reward shaping + rapid iteration:** Start with
  GPU-parallel PPO (`RSL-RL` / `PufferLib`), apply **staggered resets**, and watch for plateauing
  beyond 4K–16K environments (consider `SAPG` or `ABS`).
- **Expensive simulation, sparse/hard exploration, or strict sample budget:** Start with parallel
  distributional off-policy (`FastTD3`, `SimBaV2`, or `BRO`) with LayerNorm/hyperspherical
  normalization and categorical value targets.
- **Asynchronous multi-node / heterogeneous latency environments:** Use decoupled actor-learner
  pipelines with explicit staleness bounds (`Sample Factory` V-trace or `AReaL`-style decoupled PPO).
