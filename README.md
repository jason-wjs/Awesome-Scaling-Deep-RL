<!-- Generated from data/*.yaml by scripts/render_readme.py. -->

# Awesome Scaling RL

**How do we turn more compute, experience, and feedback into more capable agents?**

Papers, technical reports, engineering blogs and tools for scaling reinforcement learning across games, control, robotics and language agents.

## Contents

- [1. Why Scale RL?](#1-why-scale-rl)
- [2. Scaling Laws & Compute Allocation](#2-scaling-laws--compute-allocation)
- [3. Scaling the Learner](#3-scaling-the-learner)
- [4. Scaling Experience](#4-scaling-experience)
- [5. Scaling Feedback](#5-scaling-feedback)
- [6. Scaling RL Infrastructure](#6-scaling-rl-infrastructure)
- [7. Scaling Capabilities](#7-scaling-capabilities)
- [8. RL at Scale in Practice](#8-rl-at-scale-in-practice)
- [Related Lists](#related-lists)
- [Contributing](#contributing)

## 1. Why Scale RL?

When does more practice make an agent better? These essays examine three constraints on learning from experience.

### Perspectives

- **[Deep Reinforcement Learning Doesn't Work Yet](https://www.alexirpan.com/2018/02/14/rl-hard.html)** · Alex Irpan, 2018 — When can cheap simulation make up for poor sample efficiency? Irpan contrasts games with tasks that require costly real interactions.
- **[The Second Half](https://ysymyth.github.io/The-Second-Half/)** · Shunyu Yao, 2025 — Yao argues that a pretrained language model can start exploring with useful skills. He asks why that advantage fades in unfamiliar environments.
- **[Asymmetry of verification and verifier’s rule](https://www.jasonwei.net/blog/asymmetry-of-verification-and-verifiers-law)** · Jason Wei, 2025 — Wei proposes that tasks become easier to train with RL when we can check solutions cheaply and reliably.

### Open questions

- Does pretraining save compute overall? [XLand](#source-xland) compares adaptation budgets that exclude the initial training run.
- What if a cheap check rewards the wrong behavior? Compare [Eureka](#source-eureka) in simulation with the hardware tests in [DrEureka](#source-dr-eureka).

## 2. Scaling Laws & Compute Allocation

A bigger budget can buy a larger model, more interactions or more updates per interaction. Which trade-offs can a small run predict?

### Empirical scaling laws

- <a id="source-jones-2021-board-games-scaling"></a>**[Scaling Laws with Board Games](https://arxiv.org/abs/2104.03113 "Scaling Scaling Laws with Board Games")** · arXiv 2021 — On Hex, larger boards shifted the compute required for a given playing strength. Test-time search could offset some training compute. *(Figs. 6–9)*
- <a id="source-neumann-2022-multi-agent-scaling-laws"></a>**[Multi-Agent RL Scaling Laws](https://arxiv.org/abs/2210.00849 "Scaling Laws for a Multi-Agent Reinforcement Learning Model")** · [ICLR 2023](https://iclr.cc/virtual/2023/poster/11489) — The compute-optimal AlphaZero network size followed a power law in training compute on the board games studied. *(Fig. 1 and Table 1)*
- <a id="source-hilton-2023-single-agent-scaling-laws"></a>**[Single-Agent RL Scaling Laws](https://arxiv.org/abs/2301.13442 "Scaling laws for single-agent reinforcement learning")** · arXiv 2023 — On the tested single-agent environments, the compute-optimal parameter count followed a power law in training compute. The fitted relationship varied by environment. *(Figs. 2–4)*
- <a id="source-khatri-2025-scalerl"></a>**[ScaleRL](https://arxiv.org/abs/2510.13786 "The Art of Scaling Reinforcement Learning Compute for LLMs")** · [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/75ea88aca02640cca54c1231db8cacdd-Abstract-Conference.html) · [Project](https://www.devvrit.com/scalerl_curve_fitting) — Sigmoid fits separated shifts in the estimated performance ceiling from changes in compute efficiency. The authors tested extrapolation on a 100,000 GPU-hour run. *(Figs. 1–3, 7)*

### Spending a fixed compute budget

A run can reach the same score sooner or reach a higher score eventually. [ScaleRL](#source-khatri-2025-scalerl) separates those effects.

- <a id="source-dreamerv3"></a>**[DreamerV3](https://arxiv.org/abs/2301.04104v2 "Mastering Diverse Domains through World Models")** · arXiv 2023 · [Code](https://github.com/danijar/dreamerv3) — Across six DreamerV3 sizes (12M–400M parameters) on Crafter and a DMLab task, larger agents needed fewer interactions. Increasing replay also improved data efficiency at the cost of more updates. *(arXiv v2, Fig. 6)*
- <a id="source-rybkin-2025-value-scales-predictably"></a>**[Value-Based RL Scales Predictably](https://arxiv.org/abs/2502.04327 "Value-Based Deep RL Scales Predictably")** · ICML 2025 · [Code](https://github.com/prestonfu/qscaled) · [Project](https://value-scaling.github.io/) — Fitting batch size and learning rate as functions of the update-to-data ratio allowed extrapolation of data and compute trade-offs on control tasks. *(Figs. 2, 5–6)*
- <a id="source-fu-2025-compute-optimal-value-rl"></a>**[Compute-Optimal Value RL](https://arxiv.org/abs/2508.14881 "Compute-Optimal Scaling for Value-Based Deep RL")** · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/eaf550b6c727bc065244513f2260a30e-Abstract-Conference.html) · [Code](https://github.com/prestonfu/model_scaling) · [Project](https://value-scaling.github.io/) — Larger batches increased TD error in small value networks. Larger critics tolerated batches that hurt smaller models, changing how to spend a fixed update budget. *(Figs. 3–4)*

## 3. Scaling the Learner

When a larger network stops helping, check what the critic learns, how often it trains on the same data and whether it can still adapt.

### Model capacity and architecture

- <a id="source-andrychowicz-2020-what-matters-on-policy"></a>**[What Matters in On-Policy RL](https://arxiv.org/abs/2006.05990 "What Matters In On-Policy Reinforcement Learning? A Large-Scale Empirical Study")** · ICLR 2021 — Sweeps over five continuous-control tasks found that network sharing, width and other implementation choices affected on-policy learning. Treat the implementation as a comparison variable. *(Implementation sweeps, Figs. 15–21)*
- <a id="source-lee-2025-simba"></a>**[SimBa](https://arxiv.org/abs/2410.09754 "SimBa: Simplicity Bias for Scaling Up Parameters in Deep Reinforcement Learning")** · ICLR 2025 · [Code](https://github.com/SonyResearch/simba) · [Project](https://sonyresearch.github.io/simba/) — As SAC networks grew wider, residual blocks with normalization improved sample efficiency in settings where a plain MLP degraded. *(Figs. 2, 4)*
- <a id="source-lee-2025-simbav2"></a>**[SimBaV2](https://arxiv.org/abs/2502.15280 "Hyperspherical Normalization for Scalable Deep Reinforcement Learning")** · ICML 2025 · [Code](https://github.com/DAVIAN-Robotics/SimbaV2) — In continuous control, SimBaV2 combines hyperspherical normalization and distributional targets with reward scaling. Its critic scaled more reliably with width and depth than the baselines tested. *(Figs. 5–6)*
- <a id="source-wang-2025-1000-layer-crl"></a>**[1000-Layer CRL](https://arxiv.org/abs/2503.14858 "1000 Layer Networks for Self-Supervised RL: Scaling Depth Can Enable New Goal-Reaching Capabilities")** · NeurIPS 2025 · [Code](https://github.com/wang-kevin3290/scaling-crl) · [Project](https://wang-kevin3290.github.io/scaling-crl/) — In contrastive goal-conditioned RL, increasing depth up to 1,024 layers improved goal reaching on several tasks and enabled new behaviors in simulated humanoids. *(Figs. 1, 3–4)*
- <a id="source-dong-2026-tql"></a>**[TQL](https://arxiv.org/abs/2602.01439 "TQL: Scaling Q-Functions with Transformers by Preventing Attention Collapse")** · [ICML 2026](https://proceedings.mlr.press/v306/dong26d.html) · [Code](https://github.com/pd-perry/TQL) — In offline RL, larger Transformer critics lost attention entropy. Controlling it improved performance as critic size grew on OGBench. *(Figs. 3–6)*
- <a id="source-ma-2025-network-sparsity-drl"></a>**[Network Sparsity for Scaling DRL](https://proceedings.mlr.press/v267/ma25l.html "Network Sparsity Unlocks the Scaling Potential of Deep Reinforcement Learning")** · ICML 2025 · [Code](https://github.com/lilucse/SparseNetwork4DRL) — Random pruning before training improved the scaling of several large control networks. The authors also measured feature rank and interference between gradients. *(Figs. 4–5, 9)*
- <a id="source-obando-ceron-2024-moe-rl"></a>**[MoE for Deep RL](https://arxiv.org/abs/2402.08609 "Mixtures of Experts Unlock Parameter Scaling for Deep RL")** · ICML 2024 · [Code](https://github.com/google/dopamine/tree/master/dopamine/labs/moes) — Soft mixture-of-experts layers improved value-network scaling in Atari experiments across model sizes and replay ratios. *(Figs. 1, 4, 8)*

### Critics and data reuse

- <a id="source-farebrother-2024-stop-regressing"></a>**[Stop Regressing (HL-Gauss)](https://arxiv.org/abs/2403.03950 "Stop Regressing: Training Value Functions via Classification for Scalable Deep RL")** · ICML 2024 — On the tested online and offline tasks, training value functions with categorical cross-entropy improved scaling with network capacity relative to squared error. *(Figs. 4–7)*
- <a id="source-chen-2021-redq"></a>**[REDQ](https://arxiv.org/abs/2101.05982 "Randomized Ensembled Double Q-Learning: Learning Fast Without a Model")** · ICLR 2021 · [Code](https://github.com/watchernyu/REDQ) — With frequent updates per interaction, taking the target minimum over random subsets of an ensemble helped control Q-value bias in continuous control. *(Figs. 1–3)*
- <a id="source-nauman-2024-bro"></a>**[BRO](https://arxiv.org/abs/2405.16158 "Bigger, Regularized, Optimistic: scaling for compute and sample-efficient continuous control")** · NeurIPS 2024 · [Code](https://github.com/naumix/BiggerRegularizedOptimistic) · [Project](https://sites.google.com/view/bro-agent/) — BRO combines larger regularized critics with optimistic exploration. Component ablations show that critic regularization matters for the gains in continuous control. *(Figs. 6–8)*
- <a id="source-schwarzer-2023-bbf"></a>**[BBF](https://arxiv.org/abs/2305.19452 "Bigger, Better, Faster: Human-level Atari with human-level efficiency")** · ICML 2023 · [Code](https://github.com/google-research/google-research/tree/master/bigger_better_faster) — On Atari 100K, larger value networks benefited from a combination of architectural and training changes. The ablations include replay ratio and parameter resets. *(Figs. 6–8)*
- <a id="source-doro-2023-replay-ratio-barrier"></a>**[Breaking the Replay Ratio Barrier](https://openreview.net/forum?id=OpC-9aBBVJe "Sample-Efficient Reinforcement Learning by Breaking the Replay Ratio Barrier")** · ICLR 2023 — Partial or full parameter resets let agents benefit from more gradient updates per interaction on Atari 100K and DeepMind Control. *(Atari 100K and DeepMind Control replay sweeps)*

### Batch size and policy updates

- <a id="source-park-2026-adaptive-batch-scaling"></a>**[Adaptive Batch Scaling (ABS)](https://arxiv.org/abs/2605.21557 "Scalable Reinforcement Learning via Adaptive Batch Scaling")** · [ICML 2026](https://proceedings.mlr.press/v306/park26w.html) · [Code](https://github.com/daisophila/ABS) — Adapting rollout length improved scores over default PQN on most Atari-10 games. Fixed batches still scored higher on some tasks, including large batches on Bowling and small batches on Frostbite. *(Figs. 2–3 and Table 1)*
- <a id="source-liu-2025-dr-grpo"></a>**[Dr. GRPO](https://arxiv.org/abs/2503.20783 "Understanding R1-Zero-Like Training: A Critical Perspective")** · arXiv 2025 · [Code](https://github.com/sail-sg/understand-r1-zero) — In group-relative reasoning experiments, response-length normalization favored longer incorrect answers. Removing it improved token efficiency in the reported setup. *(Fig. 5)*
- <a id="source-maxrl"></a>**[MaxRL](https://arxiv.org/abs/2602.02710 "Maximum Likelihood Reinforcement Learning")** · [ICML 2026](https://proceedings.mlr.press/v306/tajwar26a.html) · [Code](https://github.com/tajwarfahim/maxrl) · [Project](https://zanette-labs.github.io/MaxRL/) — For binary outcomes, MaxRL defines a different objective for each rollout count. Its objectives approach log success probability as sampling increases. Other estimators need not share this property. *(Theorem 2 and Appendix C)*
- <a id="source-cui-2025-entropy-mechanism"></a>**[Entropy Mechanism of RL](https://arxiv.org/abs/2505.22617 "The Entropy Mechanism of Reinforcement Learning for Reasoning Language Models")** · arXiv 2025 — Policy entropy tracked validation performance on math and code tasks. Limiting updates on high-covariance tokens reduced early entropy collapse in these runs. *(Figs. 3–6 and covariance ablations)*

### Stability over long runs

After increasing updates per interaction, check for features that disappear and units that stop responding.

- <a id="source-kumar-2021-implicit-under-param"></a>**[Implicit Under-Parameterization](https://arxiv.org/abs/2010.14498 "Implicit Under-Parameterization Inhibits Data-Efficient Deep Reinforcement Learning")** · ICLR 2021 · [Project](https://agarwl.github.io/iup/) — Repeated bootstrapped value updates reduced the effective rank of learned features in several experiments, even in networks with many parameters. *(Figs. 3–4)*
- <a id="source-nikishin-2022-primacy-bias"></a>**[Primacy Bias](https://arxiv.org/abs/2205.07802 "The Primacy Bias in Deep Reinforcement Learning")** · ICML 2022 · [Code](https://github.com/evgenii-nikishin/rl_with_resets) — Early experience could impair learning on later replay data. Periodically resetting part of the network improved results at high replay ratios on some tasks. *(Figs. 2, 5–7)*
- <a id="source-sokar-2023-dormant-neuron"></a>**[Dormant Neurons (ReDo)](https://arxiv.org/abs/2302.12902 "The Dormant Neuron Phenomenon in Deep Reinforcement Learning")** · ICML 2023 — Inactive units accumulated with training and higher replay ratios. Recycling dormant units helped maintain capacity and improved performance in the tested settings. *(Figs. 4–7 and ReDo experiments)*
- <a id="source-lyle-2024-normalization-elr"></a>**[Normalization & Effective LR](https://arxiv.org/abs/2407.01800 "Normalization and effective learning rates in reinforcement learning")** · NeurIPS 2024 — Growing weight norms reduced effective learning rates in normalized networks. Normalize-and-Project made learning-rate schedules easier to control under distribution shifts. *(Figs. 3–4, 6)*
- <a id="source-tang-2024-chain-churn"></a>**[CHAIN (Value/Policy Churn)](https://arxiv.org/abs/2409.04792 "Improving Deep Reinforcement Learning by Reducing the Chain Effect of Value and Policy Churn")** · NeurIPS 2024 · [Code](https://github.com/bluecontra/CHAIN) · [Project](https://bluecontra.github.io/CHAIN/) — Regularizing prediction changes outside the current batch reduced value and policy churn and improved the performance of wider PPO networks on several control tasks. *(Figs. 3–5, 7)*

*Further reading · [Diagnosing stalled training](docs/topics/scaling-stability-playbook.md)*

[Find a training bottleneck by symptom](docs/diagnostics.md)

## 4. Scaling Experience

A million simulators can all start in the same state. Which changes give the learner more useful situations to practice?

### Parallel simulation

- <a id="source-rudin-2021-walk-in-minutes"></a>**[Walk in Minutes (RSL-RL)](https://arxiv.org/abs/2109.11978 "Learning to Walk in Minutes Using Massively Parallel Deep Reinforcement Learning")** · CoRL 2021 · [Code](https://github.com/leggedrobotics/rsl_rl) — With thousands of simulated robots on one GPU, PPO learned flat-ground locomotion in under four minutes. The authors also evaluated a policy on a physical ANYmal. *(Figs. 4, 7–8)*
- <a id="source-beukman-2026-ppo-1m-envs"></a>**[Scaling PPO to 1M Envs](https://arxiv.org/abs/2603.06009 "Preventing Learning Stagnation in PPO by Scaling to 1 Million Parallel Environments")** · [RLC 2026](https://rlj.org/papers/beukman2026preventing) — Keeping the minibatch size and learning rate fixed as rollout batches grew worked well in the sweep. On Kinetix, PPO with over a million parallel environments improved through a trillion transitions. *(Figs. 9–11)*
- <a id="source-bharthulwar-2025-staggered-resets"></a>**[Staggered Environment Resets](https://arxiv.org/abs/2511.21011 "Staggered Environment Resets Improve Massively Parallel On-Policy Reinforcement Learning")** · NeurIPS 2025 · [Code](https://github.com/siddharthbharthulwar/staggered-resets) — Staggering episode resets reduced oscillations in the states seen by successive PPO updates and improved sample efficiency on the tested robotics tasks. *(Figs. 3–5)*

### Exploration and curriculum

If parallel workers visit similar states, try varying the policies or the starting conditions.

- <a id="source-singla-2024-sapg"></a>**[SAPG](https://arxiv.org/abs/2407.20230 "SAPG: Split and Aggregate Policy Gradients")** · ICML 2024 · [Code](https://github.com/jayeshs999/sapg) · [Project](https://sapg-rl.github.io/) — When PPO gains saturated with more environments, training multiple follower policies and combining their samples with importance weights improved several simulated control tasks. *(Figs. 2–3 and experiments)*
- <a id="source-success-guided-sampling"></a>**[Success Guided Sampling](https://arxiv.org/abs/2610.12465 "A Balanced Data Diet: Addressing the Exploration Bottleneck in Mega-Scale RL for Robot Control")** · arXiv 2026 — Across locomotion and assembly experiments with up to about a million environments, prioritizing starting conditions of intermediate difficulty improved success relative to uniform sampling on difficult tasks. *(Fig. 5)*

### Task generation

- <a id="source-xland"></a>**[XLand](https://arxiv.org/abs/2107.12808 "Open-Ended Learning Leads to Generally Capable Agents")** · DeepMind 2021 · [Project](https://deepmind.google/blog/generally-capable-agents-emerge-from-open-ended-play/) — After open-ended training, a further 100M steps improved reward on hand-authored levels. Most scratch runs earned no reward in those same 100M steps. The adaptation budget excludes pretraining. *(§6.5, Fig. 27)*
- <a id="source-autoenvscaling"></a>**[AutoEnvScaling](https://arxiv.org/abs/2610.14163 "AutoEnvScaling: Automating the Data Flywheel with Terminal Agents")** · arXiv 2026 · [Code](https://github.com/MSR-Orchard/AutoEnvScaling) · [Project](https://auto-env-scaling.github.io/) — Letting agents build and test RL environments reduced the cost per valid environment relative to prompt-only generation for six of eight proposer models. The two remaining models produced more valid environments at higher unit cost. *(Tables 2–3)*

### Learning from stored experience

- <a id="source-fedus-2020-revisiting-replay"></a>**[Revisiting Experience Replay](https://arxiv.org/abs/2007.06700 "Revisiting Fundamentals of Experience Replay")** · ICML 2020 · [Code](https://github.com/google-research/google-research/tree/master/experience_replay) — Larger replay buffers helped some Atari agents more than others. The benefit depended on the learning algorithm and the use of multi-step returns. *(Figs. 1–4 and replay-ratio experiments)*
- <a id="source-agarwal-2020-optimistic-offline-rl"></a>**[Optimistic Offline RL](https://arxiv.org/abs/1907.04543 "An Optimistic Perspective on Offline Reinforcement Learning")** · ICML 2020 · [Code](https://github.com/google-research/batch_rl) · [Project](https://offline-rl.github.io/) — With sufficiently diverse logged Atari experience, offline Q-learning with random ensemble mixtures outperformed the policy that generated the data. *(DQN Replay dataset ablations)*

*Further reading · [On-policy and off-policy scaling in parallel simulation](docs/topics/on-policy-vs-off-policy-scaling.md)*

## 5. Scaling Feedback

Can the learner tell which action helped? Check what the reward measures, how scores are combined and how long it takes for feedback to arrive.

### Designing rewards for new tasks

- <a id="source-eureka"></a>**[Eureka](https://arxiv.org/abs/2310.12931 "Eureka: Human-Level Reward Design via Coding Large Language Models")** · ICLR 2024 · [Code](https://github.com/eureka-research/Eureka) — Searching over executable rewards beat expert rewards on 83% of 29 simulated tasks. Removing feedback from earlier training runs hurt reward search. The comparison measures task performance, leaving engineer time open. *(Main benchmark and Fig. 14)*
- <a id="source-dr-eureka"></a>**[DrEureka](https://arxiv.org/abs/2406.01967 "DrEureka: Language Model Guided Sim-To-Real Transfer")** · RSS 2024 · [Code](https://github.com/eureka-research/DrEureka) · [Project](https://eureka-research.github.io/dr-eureka/) — Searching over simulation randomization and rewards produced competitive hardware policies for walking and cube rotation. On the walking setup, a policy using the simulation-only reward search failed on hardware. *(Tables I–II and Fig. 5)*

### When more samples get the same score

Compare two causes of a tie. Every response may earn the same reward, or aggregation may erase differences between responses. For the compute cost of richer grading, see [MiMo](#source-mimo-v26).

- <a id="source-yu-2025-dapo"></a>**[DAPO](https://arxiv.org/abs/2503.14476 "DAPO: An Open-Source LLM Reinforcement Learning System at Scale")** · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/a4277440d50f1f15d2cb4c14f7e0c0d2-Abstract-Conference.html) · [Code](https://github.com/BytedTsinghua-SIA/DAPO) · [Project](https://dapo-sia.github.io/) — DAPO resampled prompts when all responses received the same outcome. The authors separately studied asymmetric clipping and token-level loss aggregation. *(Figs. 5–6 and Table 1)*
- <a id="source-gdpo"></a>**[GDPO](https://arxiv.org/abs/2601.05242 "GDPO: Group reward-Decoupled Normalization Policy Optimization for Multi-reward RL Optimization")** · [ICML 2026](https://proceedings.mlr.press/v306/liu26aa.html) · [Code](https://github.com/NVlabs/GDPO) — Normalizing each reward before aggregation distinguished outcomes that a normalized total merged. The authors measured gains over GRPO on tool calling and reasoning tasks. *(Fig. 4 and Tables 1–3)*

### Credit over long horizons

- <a id="source-park-2025-horizon-reduction"></a>**[Horizon Reduction](https://arxiv.org/abs/2506.04168 "Horizon Reduction Makes RL Scalable")** · NeurIPS 2025 · [Code](https://github.com/seohongpark/horizon-reduction) — On long-horizon offline goal-reaching tasks, larger networks alone did not solve the hardest problems. Shortening the value and policy horizons improved scaling with data. *(Figs. 3–5 and horizon ablations)*

*Further reading · [When does better feedback beat more rollouts?](docs/topics/feedback-and-evaluation.md)*

## 6. Scaling RL Infrastructure

Follow a sample from the environment to the learner. Measure how fast it arrives, how old it is and whether both systems agree on its probability.

### Distributed sampling and training

- <a id="source-suarez-2024-pufferlib"></a>**[PufferLib](https://arxiv.org/abs/2406.12905 "PufferLib: Making Reinforcement Learning Libraries and Environments Play Nice")** · arXiv 2024 · [Code](https://github.com/PufferAI/PufferLib) — PufferLib measures emulation overhead and vectorized steps per second separately. The relative cost of wrapping an environment depends on how fast its own step function runs. *(Tables 1–2)*
- <a id="source-petrenko-2020-sample-factory"></a>**[Sample Factory](https://arxiv.org/abs/2006.11751 "Sample Factory: Egocentric 3D Control from Pixels at 100000 FPS with Asynchronous Reinforcement Learning")** · ICML 2020 · [Code](https://github.com/alex-petrenko/sample-factory) — Asynchronous sampling, batched GPU inference and off-policy correction sustained over 100,000 frames per second on a single machine in the reported 3D environments. *(Figs. 1–4)*
- <a id="source-espeholt-2020-seed-rl"></a>**[SEED RL](https://arxiv.org/abs/1910.06591 "SEED RL: Scalable and Efficient Deep-RL with Accelerated Central Inference")** · ICLR 2020 · [Code](https://github.com/google-research/seed_rl) — Centralized accelerator inference reduced the reported cost per billion frames on DeepMind Lab and Google Research Football compared with the distributed inference baseline. *(Fig. 4 and Tables 4–5)*
- <a id="source-li-2023-parallel-q-learning"></a>**[Parallel Q-Learning (PQL)](https://arxiv.org/abs/2307.12983 "Parallel Q-Learning: Scaling Off-policy Reinforcement Learning under Massively Parallel Simulation")** · ICML 2023 · [Code](https://github.com/Improbable-AI/pql) — Separating collection, actor updates and critic updates enabled Q-learning with tens of thousands of GPU environments. The best update balance depended on parallelism. *(Figs. 5–8)*
- <a id="source-seo-2025-fasttd3"></a>**[FastTD3](https://arxiv.org/abs/2505.22642 "FastTD3: Simple, Fast, and Capable Reinforcement Learning for Humanoid Control")** · arXiv 2025 · [Code](https://github.com/younggyoseo/FastTD3) — Combining GPU simulation, large batches and a distributional critic let FastTD3 solve several HumanoidBench tasks in under three hours on one A100. *(Figs. 3, 5–6)*

### When rollouts go stale

Start with the artificial delay experiment in [OpenAI Five](#source-openai-five). Where does that delay arise in a running system?

- <a id="source-rocket"></a>**[Rocket](https://microsoft.ai/pdf/RL-Infrastructure-at-Microsoft-AI.pdf "RL infrastructure at Microsoft AI")** · Microsoft AI 2026 — Rocket allocates spare learner capacity to shorten queues. One illustrated group waited 12 seconds after completion. Tokens also aged during generation and while waiting for other responses. *(Fig. 4 and pp. 6–7)*
- <a id="source-sao"></a>**[SAO](https://arxiv.org/abs/2607.07508 "Single-Rollout Asynchronous Optimization for Agentic Reinforcement Learning")** · arXiv 2026 — Single-rollout training removes the wait for other completions of the same prompt. In the SAO ablations, updating the critic more often improved its value estimates compared with equal update frequency. *(Tables 3–4 and Fig. 4)*
- <a id="source-fu-2025-areal"></a>**[AReaL](https://arxiv.org/abs/2505.24298 "AReaL: A Large-Scale Asynchronous Reinforcement Learning System for Language Reasoning")** · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/33c00862bfa29ac72ecf630a41e19352-Abstract-Conference.html) · [Code](https://github.com/areal-project/AReaL) — Balancing rollout and learner workloads to bound sample age, together with a modified PPO objective, gave up to 2.77× speedup over synchronous baselines at equal GPU count on math and code tasks. *(Figs. 4–5)*

### Training and inference consistency

If a fixed checkpoint still gives different action probabilities, test the two engines on identical inputs. [INTELLECT-4](#source-intellect-4) reports what happened over a long run.

- <a id="source-tinker-kl0"></a>**[Tinker KL0](https://thinkingmachines.ai/news/zero-train-inference-mismatch/ "Zero Train-Inference Mismatch on Tinker")** · Thinking Machines Lab 2026 — On supported models, matching inputs and weights yielded bitwise-identical token log probabilities. This check caught checkpoint precision errors. Asynchronous weight lag can still produce nonzero KL. *(Catching bugs with KL0 and Non-zero KL cases)*
- <a id="source-score-centering"></a>**[Score Centering](https://arxiv.org/abs/2609.20807 "Score Centering Stabilizes Off-policy Reinforcement Learning")** · arXiv 2026 · [Code](https://github.com/martin-marek/score-centering) — Under heavy sampler quantization, centering the policy score reduced drift. Combining centering with importance sampling also improved stability with delayed sampler updates. *(Figs. 1, 3–4)*

### Frameworks & Infrastructure

#### Environment & Feedback Infrastructure

- **[Isaac Lab](https://github.com/isaac-sim/IsaacLab)** — Run many robot environments on a GPU and reuse task configurations across trainers. [Task configurations](https://isaac-sim.github.io/IsaacLab/main/source/isaaclab/environments.html)
- **[MuJoCo Playground](https://github.com/google-deepmind/mujoco_playground)** — Train policies in parallel simulation and test them on physical robots. [SO-101 cube pickup](https://github.com/google-deepmind/mujoco_playground#train-visualize-and-deploy-an-rl-policy)
- **[mjlab](https://github.com/mujocolab/mjlab)** — Compose observations, rewards and resets for parallel tasks in MuJoCo Warp. [G1 velocity tracking](https://github.com/mujocolab/mjlab#training-examples)
- **[Verifiers](https://github.com/PrimeIntellect-ai/verifiers)** — Reuse task definitions, tools and scoring rules across agent training and evaluation. [Tasksets and traces](https://docs.primeintellect.ai/verifiers/overview)

#### Rollout & Training Infrastructure

- **[verl](https://github.com/verl-project/verl)** — Place rollout and training workers on shared or separate GPUs. [HybridFlow](https://arxiv.org/abs/2409.19256v2)
- **[AReaL](https://github.com/areal-project/AReaL)** — Overlap generation and learning while limiting how stale rollouts become. [Math and code runs](#source-fu-2025-areal)
- **[PRIME-RL](https://github.com/PrimeIntellect-ai/prime-rl)** — Scale inference, rollout orchestration and training across nodes. [Multi-node deployment](https://github.com/PrimeIntellect-ai/prime-rl/blob/main/docs/scaling.md)
- **[Sample Factory](https://github.com/alex-petrenko/sample-factory)** — Switch between synchronous and asynchronous sampling to study policy lag. [Training modes](https://www.samplefactory.dev/07-advanced-topics/sync-async/)
- **[PufferLib](https://github.com/PufferAI/PufferLib)** — Batch environment steps and measure how much time wrappers add to sampling. [Vectorization tests](#source-suarez-2024-pufferlib)
- **[RSL-RL](https://github.com/leggedrobotics/rsl_rl)** — Reuse GPU training loops across Isaac Lab, mjlab and MuJoCo Playground. [Simulator integrations](https://github.com/leggedrobotics/rsl_rl#learning-environments)

*Further reading · [Where do asynchronous rollouts go stale?](docs/topics/async-infrastructure.md)*

## 7. Scaling Capabilities

What does the next reliable skill cost? Separate the work of adapting a policy from building a task, testing it and moving it to another robot.

### Adapting a pretrained policy

- <a id="source-kumar-2023-offline-q-scales"></a>**[Multi-Task Offline Q Scales](https://arxiv.org/abs/2211.15144 "Offline Q-Learning on Diverse Multi-Task Data Both Scales And Generalizes")** · ICLR 2023 · [Project](https://sites.google.com/view/offline-rl-atari/) — Pretraining offline Q-functions across Atari games improved adaptation to unseen games with limited data and to new variants of training games. *(Figs. 6–8)*
- <a id="source-chebotar-2023-q-transformer"></a>**[Q-Transformer](https://arxiv.org/abs/2309.10150 "Q-Transformer: Scalable Offline Reinforcement Learning via Autoregressive Q-Functions")** · CoRL 2023 · [Project](https://qtransformer.github.io/) — An autoregressive Q-function learned from logged robot trajectories outperformed the evaluated imitation and offline RL baselines on a suite of real manipulation tasks. *(Figs. 4, 6)*
- <a id="source-robofume"></a>**[RoboFuME](https://arxiv.org/abs/2310.15145 "Robot Fine-Tuning Made Easy: Pre-Training Rewards and Policies for Autonomous Real-World Reinforcement Learning")** · ICRA 2024 · [Project](https://robofume.github.io/) — Across five manipulation tasks, 30,000 online steps per task (2–4 hours) improved the offline policy. Pot-lid success rose from 40% to 95%, while pot pick-and-place rose from 35% to 55% at the same step budget. *(Table I)*

### Sharing experience across tasks

Training tasks together and combining specialists answer different questions. Check how many runs the comparison required.

- <a id="source-springenberg-2024-offline-ac-scales"></a>**[Offline Actor-Critic Scales](https://arxiv.org/abs/2402.05546 "Offline Actor-Critic Reinforcement Learning Scales to Large Models")** · ICML 2024 — Offline actor-critic training with attention scaled to large policies trained jointly across control tasks, including tasks with suboptimal demonstrations. *(Fig. 3 and multi-task evaluation)*
- <a id="source-alpha-nist"></a>**[AlphaNIST](https://arxiv.org/abs/2610.13354 "AlphaNIST: Emergent Assembly Skills from Binary Task Rewards")** · arXiv 2026 · [Project](https://alpha-nist.github.io/) — One policy trained jointly on 20 simulated assemblies learned difficult pairs that separate policies rarely solved. The experiment matched interactions per run. Training the specialists required 20 separate runs. *(§V-A, Fig. 5)*
- <a id="source-automate"></a>**[AutoMate](https://arxiv.org/abs/2407.08028 "AutoMate: Specialist and Generalist Assembly Policies over Diverse Geometries")** · RSS 2024 · [Code](https://github.com/isaac-sim/IsaacGymEnvs/blob/automate/docs/automate.md) · [Project](https://bingjietang718.github.io/automate/) — Simulation success averaged about 80% when combining 10 or 20 specialists, then about 30% with 40. Each generalist was evaluated on its own assembly set, so task composition also changed. *(Supplement M, Fig. S22)*

### Training time and human effort

Compare human interventions during training with the time to port an existing skill in [FUSE](#source-flexion-fuse).

- <a id="source-hil-serl"></a>**[HIL-SERL](https://arxiv.org/abs/2410.21845v3 "Precise and Dexterous Robotic Manipulation via Human-in-the-Loop Reinforcement Learning")** · Science Robotics 2025 · [Code](https://github.com/rail-berkeley/hil-serl) · [Project](https://hil-serl.github.io/) — During 1–2.5 hours of real-robot training, human intervention rates fell toward zero on the illustrated manipulation tasks. Training time includes scripted motions and stops but does not measure total engineer-hours. *(arXiv v3, Table 1 and Fig. 5)*

*Further reading · [What does the next reliable skill cost?](docs/topics/capability-acquisition.md)*

## 8. RL at Scale in Practice

Look for the budget each team actually measured. A training step can hide extra tokens, and a new deployment can reuse most of an earlier build.

### Games

- <a id="source-openai-five"></a>**[OpenAI Five](https://arxiv.org/abs/1912.06680 "Dota 2 with Large Scale Deep Reinforcement Learning")** · OpenAI 2019 — Artificially delaying Dota 2 rollouts by about eight parameter versions slowed early training in a smaller run. The measured sensitivity depends on how much the policy changes per version. *(Fig. 5b and Appendix M.2)*

### Robotics

- <a id="source-recap"></a>**[RECAP](https://arxiv.org/abs/2511.14759 "π*0.6: a VLA That Learns From Experience")** · Physical Intelligence 2025 — Adding on-robot experience to the offline RL and supervised fine-tuning baseline more than doubled successful completions per hour for diverse laundry folding and espresso preparation. This measures execution throughput. *(Figs. 7–8)*
- <a id="source-flexion-fuse"></a>**[Flexion FUSE](https://flexion.ai/news/fuse-a-new-post-training-paradigm-for-robot-learning "FUSE: A New Post-Training Paradigm for Robot Learning")** · Flexion 2026
  - Flexion reports average training success around 26%, 72% and over 95% after 1, 10 and 50 GPU-hours across selected skills. The report evaluates hardware separately. *(Fig. 3)*
  - After one simulation calibration cycle, hardware tube insertion improved from 85% to 96%. The broader hardware test covered eight selected skills with 100 trials each. *(Figs. 4–5)*
  - Of 91 reported unlocks, 51 were new skills and 40 were ports. The share meeting the target within three engineering interventions rose from 6% to 38% across Q1 and Q4 starts. Task mix may differ. *(Figs. 6–7)*
  - The median completed port to another robot took under 10% of the original development time. This compares elapsed time among completed ports and leaves total cost per attempted skill open. *(Fig. 8)*

### Language models and agents

- <a id="source-deepseek-r1-zero"></a>**[R1-Zero](https://arxiv.org/abs/2501.12948v2 "DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning")** · DeepSeek 2025 · [Project](https://github.com/deepseek-ai/DeepSeek-R1) — At step 8,200, the R1-Zero rollout limit doubled from 32,768 to 65,536 tokens. Response length and accuracy jumped together. Training steps alone therefore obscure a change in the sampling budget. *(arXiv v2, pp. 3–4, Fig. 1)*
- <a id="source-mimo-v26"></a>**[MiMo-V2.6](https://arxiv.org/abs/2610.11959 "MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement")** · Xiaomi 2026
  - Grading accounted for 12.7% of MiMo-V2.6-Pro RL compute. Rollouts and training accounted for 43.8% and 43.5%. This is one allocation, with no claim of optimality. *(Fig. 3 and §4.1)*
  - For selected coding tasks with high pass rates, the team built rubrics from offline attempts and reused them to score each new solution and its development process. The report leaves the cost of building each rubric open. *(§4.3.1, Fig. 7 and Eq. 2)*
  - In a separate code-only Flash experiment, online grading of mixed-outcome groups sustained pass-rate gains through step 52. Without it, trajectories grew longer and hit the token limit more often. *(§4.3.2 and Fig. 8)*
- <a id="source-intellect-4"></a>**[INTELLECT-4](https://www.primeintellect.ai/papers/intellect-4.pdf "INTELLECT-4")** · Prime Intellect 2026 · [Code](https://github.com/PrimeIntellect-ai/prime-rl) — The team reports that trainer–sampler KL diverged over long runs with IcePop alone. Exact score centering with sampling-support replay prevented that divergence in their setup. *(§3.4.1 and Appendix M)*

*Further reading · [Which LLM training results might transfer to control?](docs/topics/transferable-llm-rl-insights.md)*

## Related Lists

- [Awesome-Distributed-RL](https://github.com/NoakLiu/Awesome-Distributed-RL) — Distributed RL systems, frameworks, and actor-learner infrastructure.
- [Awesome-RL-for-LRMs](https://github.com/TsinghuaC3I/Awesome-RL-for-LRMs) — Reinforcement learning specifically for Large Reasoning Models (LLMs/RLVR).
- [awesome-rl (BenchFlow)](https://github.com/benchflow-ai/awesome-rl) — RL for LLM agents, environments, and verifiable rewards.
- [Awesome-ScalingLaws](https://github.com/RZFan525/Awesome-ScalingLaws) — General neural scaling laws (predominantly supervised pretraining and LLMs).
- [awesome-deep-rl](https://github.com/kengz/awesome-deep-rl) — Broad foundational catalog of deep reinforcement learning resources.

## Contributing

To suggest a resource, follow the [selection criteria](docs/curation-rubric.md) and explain what it adds to its chapter. See the [maintenance guide](docs/maintenance-sop.md) for editing and validation.
