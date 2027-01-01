<!-- Generated from data/*.yaml by scripts/render_readme.py. -->

# Awesome Scaling RL

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![Validate](https://github.com/jason-wjs/Awesome-Scaling-RL/actions/workflows/validate.yml/badge.svg)](https://github.com/jason-wjs/Awesome-Scaling-RL/actions/workflows/validate.yml)
[![Sources](https://img.shields.io/badge/Sources-65-blue.svg)](#browse-by-topic)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](https://github.com/jason-wjs/Awesome-Scaling-RL/pulls)

**How do we turn more compute, experience, and feedback into more capable agents?**

Explore 56 papers, 7 technical reports and 2 engineering posts on reinforcement learning across games, control, robotics and language agents.

We look for a measured trade-off, a scaling law or a failure mode in the RL loop. A higher benchmark score or a faster system alone cannot tell us which resource helped.

| Start here | What to measure |
|:---|:---|
| [**Policy performance**](#policy-performance)<br>How much better can one policy get with a larger budget? | Hold the task and evaluation fixed. Compare return at a fixed budget or time and GPU-hours to a target score. |
| [**Capability acquisition**](#capability-acquisition)<br>What does it cost to add the next reliable skill? | Fix a reliability threshold. Count distinct tasks, new robot ports, failed attempts, engineering time and compute separately. |

[Reading guides](#reading-guides) · [Diagnostics](#diagnostics) · [17 codebases](#codebases-and-benchmarks) · [Curation](docs/curation-rubric.md) · [Contribute](#contributing)

## Browse by topic

| Topic | Question | Sources |
|:---|:---|---:|
| [Scaling Laws and Resource Allocation](#scaling-laws-and-resource-allocation) | Given a budget, how should it be split across model size, interactions and updates? | 7 |
| [Algorithms and Optimization](#algorithms-and-optimization) | Which changes let a larger model, batch or update budget improve the policy? | 25 |
| [RL Infrastructure and Systems](#rl-infrastructure-and-systems) | Which bottleneck limits learning per hour? Measure sample age and numerical agreement alongside throughput. | 9 |
| [Environments and Experience Generation](#environments-and-experience-generation) | When do more simulators, new tasks or larger datasets provide useful experience? | 8 |
| [Rewards, Feedback and Credit Assignment](#rewards-feedback-and-credit-assignment) | Can the agent still distinguish better actions as tasks get longer or success becomes common? | 4 |
| [RL Post-Training and Generalization](#rl-post-training-and-generalization) | What transfers from an existing policy, dataset or training process to another task or robot? | 8 |
| [Large-Scale RL Case Studies](#large-scale-rl-case-studies) | What did teams measure across a full training or deployment cycle? Read each result within its stated setting. | 4 |

### What's new

- **2027-01-01** — **Two ways to read [Flexion FUSE](#source-flexion-fuse).** Figure 3 asks how much training improves success on a skill. Figures 7–8 ask how much work the next skill or robot takes. [See how to measure both](docs/topics/capability-acquisition.md).

[Full changelog](docs/changelog.md)

## Reading guides

- [**Where do asynchronous rollouts go stale?**](docs/topics/async-infrastructure.md) — Trace delays from OpenAI Five to Rocket, then isolate numerical drift with Tinker.
- [**What does the next reliable skill cost?**](docs/topics/capability-acquisition.md) — Compare shared policies, reusable training setups and cross-robot ports.
- [**When does better feedback beat more rollouts?**](docs/topics/feedback-and-evaluation.md) — Diagnose saturated rewards, grader cost and disagreement between simulation and hardware.
- [**On-policy and off-policy scaling in parallel simulation**](docs/topics/on-policy-vs-off-policy-scaling.md) — Choose an experiment for PPO, PQL or FastTD3 under a time or interaction budget.
- [**Diagnosing stalled training**](docs/topics/scaling-stability-playbook.md) — Investigate plasticity loss, critic overfitting and synchronized resets.
- [**Which LLM training results might transfer to control?**](docs/topics/transferable-llm-rl-insights.md) — Separate measured effects from hypotheses about a different action space.

### Policy performance

| Question | First check | Read the evidence |
|:---|:---|:---|
| **Where should the next GPU-hour go?** | Compare model size, batch size and updates per interaction at fixed return. Record the evaluation budget too. | [Compute-Optimal Value RL](#source-fu-2025-compute-optimal-value-rl) · [DreamerV3](#source-dreamerv3) · [ScaleRL](#source-khatri-2025-scalerl) · [R1-Zero](#source-deepseek-r1-zero) |
| **Why did a wider or deeper network hurt?** | Check the backbone, normalization and value target before scaling again. | [SimBa](#source-lee-2025-simba) · [1000-Layer CRL](#source-wang-2025-1000-layer-crl) · [TQL](#source-dong-2026-tql) · [Stop Regressing (HL-Gauss)](#source-farebrother-2024-stop-regressing) |
| **Can PPO use a million environments?** | Vary rollout count separately from minibatch size, reset timing and the difficulty of initial states. | [Scaling PPO to 1M Envs](#source-beukman-2026-ppo-1m-envs) · [Staggered Environment Resets](#source-bharthulwar-2025-staggered-resets) · [Success Guided Sampling](#source-success-guided-sampling) |
| **How many updates can a replay buffer support?** | Compare critic capacity and replay age at the same interaction budget. | [Revisiting Experience Replay](#source-fedus-2020-revisiting-replay) · [REDQ](#source-chen-2021-redq) · [Breaking the Replay Ratio Barrier](#source-doro-2023-replay-ratio-barrier) · [BRO](#source-nauman-2024-bro) |
| **Why did more workers slow down learning?** | Measure policy lag separately from numerical drift and time spent waiting for a group. | [OpenAI Five](#source-openai-five) · [Rocket](#source-rocket) · [Tinker KL0](#source-tinker-kl0) · [SAO](#source-sao) |
| **When is another rollout worth paying for?** | Inspect the objective, variation within a group and grading cost. | [MaxRL](#source-maxrl) · [DAPO](#source-yu-2025-dapo) · [GDPO](#source-gdpo) · [MiMo-V2.6](#source-mimo-v26) |

### Capability acquisition

| Question | First check | Read the evidence |
|:---|:---|:---|
| **Is it cheaper to adapt an existing policy?** | Compare fine-tuning and scratch runs with the same downstream budget. Account for initial training separately. | [XLand](#source-xland) · [Multi-Task Offline Q Scales](#source-kumar-2023-offline-q-scales) · [RoboFuME](#source-robofume) |
| **When does one policy cover more skills?** | Compare joint training with combining specialists. Match the task mix and report aggregate compute across specialists. | [AlphaNIST](#source-alpha-nist) · [AutoMate](#source-automate) · [Offline Actor-Critic Scales](#source-springenberg-2024-offline-ac-scales) |
| **Can we reuse reward and evaluation work?** | Track search trials, validation cost and engineering interventions when moving to another task. | [Eureka](#source-eureka) · [DrEureka](#source-dr-eureka) · [AutoEnvScaling](#source-autoenvscaling) · [MiMo-V2.6](#source-mimo-v26) |
| **How much effort does a new robot or skill take?** | Separate ports from first builds. Count failed attempts and check the hardware reliability threshold. | [Flexion FUSE](#source-flexion-fuse) · [HIL-SERL](#source-hil-serl) · [RoboFuME](#source-robofume) |

## Diagnostics

<details>
<summary>Find a bottleneck by symptom</summary>

| Bottleneck | Symptom | Experiment to try | Sources |
|:---|:---|:---|:---|
| TD overfitting | Bigger batches increase value error in a small critic. | Sweep critic size and update ratio jointly. Compare categorical targets with regression. | [Compute-Optimal Value RL](#source-fu-2025-compute-optimal-value-rl) · [Stop Regressing (HL-Gauss)](#source-farebrother-2024-stop-regressing) |
| Plasticity loss | The policy stops adapting while weight norms or dormant unit counts rise. | Compare parameter resets, norm control and dormant unit recycling separately. | [Primacy Bias](#source-nikishin-2022-primacy-bias) · [Normalization & Effective LR](#source-lyle-2024-normalization-elr) · [Dormant Neurons (ReDo)](#source-sokar-2023-dormant-neuron) |
| Representation collapse | Effective feature rank or attention entropy falls as capacity grows. | Inspect features and attention maps before testing sparsity or entropy control. | [Implicit Under-Parameterization](#source-kumar-2021-implicit-under-param) · [Network Sparsity for Scaling DRL](#source-ma-2025-network-sparsity-drl) · [TQL](#source-dong-2026-tql) |
| Parallel rollout correlation | More environments yield similar trajectories and synchronized resets. | Stagger resets or vary behavior across workers while keeping the total batch fixed. | [Staggered Environment Resets](#source-bharthulwar-2025-staggered-resets) · [SAPG](#source-singla-2024-sapg) |
| Policy lag | Throughput rises while trajectories span more learner versions. | Log generation and queue delays separately. Compare a bounded queue with a synchronous run. | [OpenAI Five](#source-openai-five) · [Rocket](#source-rocket) · [AReaL](#source-fu-2025-areal) |
| Numerical mismatch | Trainer and sampler disagree even at identical weights. | Replay the same inputs in both engines before changing the optimizer. | [Tinker KL0](#source-tinker-kl0) · [Score Centering](#source-score-centering) · [INTELLECT-4](#source-intellect-4) |
| Exploration or credit assignment | Entropy shrinks early or progress stalls on longer tasks. | Check action diversity and the effective horizon separately. | [Entropy Mechanism of RL](#source-cui-2025-entropy-mechanism) · [Horizon Reduction](#source-park-2025-horizon-reduction) |
| Feedback saturation | Most rollout groups contain only passes or only failures. | Measure the fraction of usable groups and compare resampling with richer grading at equal cost. | [DAPO](#source-yu-2025-dapo) · [MiMo-V2.6](#source-mimo-v26) |
| Negative transfer | Average success drops as a shared policy takes on more tasks. | Re-evaluate the original tasks separately and compare against a specialist at matched total cost. | [AutoMate](#source-automate) · [AlphaNIST](#source-alpha-nist) |
| Simulation mismatch | Simulated success rises while hardware failures persist. | Match starting poses across simulation and hardware, then test the revised setup on held-out cases. | [DrEureka](#source-dr-eureka) · [Flexion FUSE](#source-flexion-fuse) |

</details>

## How to read the evidence

Each finding names its setting and points to a passage, table or figure in the linked source. A single report can support several kinds of evidence.

- **Controlled** — A sweep, ablation or comparison with a stated baseline.
- **Analysis** — A derivation or model under explicit assumptions.
- **Systems** — A measured property of a particular training stack.
- **Field** — A result reported from an operating pipeline or deployment. Attribution can remain open.

Open questions and proposed experiments appear in the guides. [See the inclusion rules](docs/curation-rubric.md).

## Scaling Laws and Resource Allocation

| Source and setting | Finding and evidence |
|:---|:---|
| <a id="source-khatri-2025-scalerl"></a>[**The Art of Scaling Reinforcement Learning Compute for LLMs**](https://arxiv.org/abs/2510.13786)<br>Paper · [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/75ea88aca02640cca54c1231db8cacdd-Abstract-Conference.html) · [Project](https://www.devvrit.com/scalerl_curve_fitting)<br>Language<br>`scaling-law` `compute` `policy-gradient` `normalization` | **Policy performance** · Controlled · Figs. 1–3, 7<br>Sigmoid fits separated shifts in the estimated performance ceiling from changes in compute efficiency. The authors tested extrapolation on a 100,000 GPU-hour run. |
| <a id="source-fu-2025-compute-optimal-value-rl"></a>[**Compute-Optimal Scaling for Value-Based Deep RL**](https://arxiv.org/abs/2508.14881)<br>Paper · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/eaf550b6c727bc065244513f2260a30e-Abstract-Conference.html) · [Code](https://github.com/prestonfu/model_scaling) · [Project](https://value-scaling.github.io/)<br>Control<br>`scaling-law` `compute` `model-size` `utd` `critic` | **Policy performance** · Controlled · Figs. 3–4<br>Larger batches increased TD error in small value networks. Larger critics tolerated batches that hurt smaller models, changing how to spend a fixed update budget. |
| <a id="source-rybkin-2025-value-scales-predictably"></a>[**Value-Based Deep RL Scales Predictably**](https://arxiv.org/abs/2502.04327)<br>Paper · ICML 2025 · [Code](https://github.com/prestonfu/qscaled) · [Project](https://value-scaling.github.io/)<br>Control, Robotics<br>`scaling-law` `data` `compute` `utd` `off-policy` | **Policy performance** · Controlled · Figs. 2, 5–6<br>Fitting batch size and learning rate as functions of the update-to-data ratio allowed extrapolation of data and compute trade-offs on control tasks. |
| <a id="source-dreamerv3"></a>[**Mastering Diverse Domains through World Models**](https://arxiv.org/abs/2301.04104v2)<br>Paper · arXiv 2023 · [Code](https://github.com/danijar/dreamerv3)<br>Games<br>`model-based` `replay` `model-size` `compute` | **Policy performance** · Controlled · arXiv v2, Fig. 6<br>Across six DreamerV3 sizes (12M–400M parameters) on Crafter and a DMLab task, larger agents needed fewer interactions. Increasing replay also improved data efficiency at the cost of more updates. |
| <a id="source-neumann-2022-multi-agent-scaling-laws"></a>[**Scaling Laws for a Multi-Agent Reinforcement Learning Model**](https://arxiv.org/abs/2210.00849)<br>Paper · [ICLR 2023](https://iclr.cc/virtual/2023/poster/11489)<br>Games<br>`scaling-law` `model-size` `compute` `self-play` | **Policy performance** · Controlled · Fig. 1 and Table 1<br>The compute-optimal AlphaZero network size followed a power law in training compute on the board games studied. |
| <a id="source-hilton-2023-single-agent-scaling-laws"></a>[**Scaling laws for single-agent reinforcement learning**](https://arxiv.org/abs/2301.13442)<br>Paper · arXiv 2023<br>Games<br>`scaling-law` `model-size` `data` `compute` | **Policy performance** · Controlled · Figs. 2–4<br>On the tested single-agent environments, the compute-optimal parameter count followed a power law in training compute. The fitted relationship varied by environment. |
| <a id="source-jones-2021-board-games-scaling"></a>[**Scaling Scaling Laws with Board Games**](https://arxiv.org/abs/2104.03113)<br>Paper · arXiv 2021<br>Games<br>`scaling-law` `compute` `self-play` | **Policy performance** · Controlled · Figs. 6–9<br>On Hex, larger boards shifted the compute required for a given playing strength. Test-time search could offset some training compute. |

[Back to topics](#browse-by-topic)

## Algorithms and Optimization

[Model capacity and representation](#model-capacity-and-representation) · [Critics, replay and update ratios](#critics-replay-and-update-ratios) · [Policy gradients and batch size](#policy-gradients-and-batch-size) · [Stability over long runs](#stability-over-long-runs)

### Model capacity and representation

| Source and setting | Finding and evidence |
|:---|:---|
| <a id="source-dong-2026-tql"></a>[**TQL: Scaling Q-Functions with Transformers by Preventing Attention Collapse**](https://arxiv.org/abs/2602.01439)<br>Paper · [ICML 2026](https://proceedings.mlr.press/v306/dong26d.html) · [Code](https://github.com/pd-perry/TQL)<br>Control, Robotics<br>`transformer` `critic` `model-size` `instability` `entropy` | **Policy performance** · Controlled · Figs. 3–6<br>In offline RL, larger Transformer critics lost attention entropy. Controlling it improved performance as critic size grew on OGBench. |
| <a id="source-wang-2025-1000-layer-crl"></a>[**1000 Layer Networks for Self-Supervised RL: Scaling Depth Can Enable New Goal-Reaching Capabilities**](https://arxiv.org/abs/2503.14858)<br>Paper · NeurIPS 2025 · [Code](https://github.com/wang-kevin3290/scaling-crl) · [Project](https://wang-kevin3290.github.io/scaling-crl/)<br>Robotics, Control<br>`depth` `representation` `robotics` | **Policy performance** · Controlled · Figs. 1, 3–4<br>In contrastive goal-conditioned RL, increasing depth up to 1,024 layers improved goal reaching on several tasks and enabled new behaviors in simulated humanoids. |
| <a id="source-lee-2025-simbav2"></a>[**Hyperspherical Normalization for Scalable Deep Reinforcement Learning**](https://arxiv.org/abs/2502.15280)<br>Paper · ICML 2025 · [Code](https://github.com/DAVIAN-Robotics/SimbaV2)<br>Control, Robotics<br>`model-size` `normalization` `representation` `utd` `critic` | **Policy performance** · Controlled · Figs. 5–6<br>In continuous control, SimBaV2 combines hyperspherical normalization and distributional targets with reward scaling. Its critic scaled more reliably with width and depth than the baselines tested. |
| <a id="source-ma-2025-network-sparsity-drl"></a>[**Network Sparsity Unlocks the Scaling Potential of Deep Reinforcement Learning**](https://proceedings.mlr.press/v267/ma25l.html)<br>Paper · ICML 2025 · [Code](https://github.com/lilucse/SparseNetwork4DRL)<br>Control<br>`sparsity` `model-size` `plasticity` `representation` | **Policy performance** · Controlled · Figs. 4–5, 9<br>Random pruning before training improved the scaling of several large control networks. The authors also measured feature rank and interference between gradients. |
| <a id="source-lee-2025-simba"></a>[**SimBa: Simplicity Bias for Scaling Up Parameters in Deep Reinforcement Learning**](https://arxiv.org/abs/2410.09754)<br>Paper · ICLR 2025 · [Code](https://github.com/SonyResearch/simba) · [Project](https://sonyresearch.github.io/simba/)<br>Control<br>`model-size` `representation` `normalization` | **Policy performance** · Controlled · Figs. 2, 4<br>As SAC networks grew wider, residual blocks with normalization improved sample efficiency in settings where a plain MLP degraded. |
| <a id="source-obando-ceron-2024-moe-rl"></a>[**Mixtures of Experts Unlock Parameter Scaling for Deep RL**](https://arxiv.org/abs/2402.08609)<br>Paper · ICML 2024 · [Code](https://github.com/google/dopamine/tree/master/dopamine/labs/moes)<br>Games<br>`model-size` `moe` `representation` | **Policy performance** · Controlled · Figs. 1, 4, 8<br>Soft mixture-of-experts layers improved value-network scaling in Atari experiments across model sizes and replay ratios. |
| <a id="source-schwarzer-2023-bbf"></a>[**Bigger, Better, Faster: Human-level Atari with human-level efficiency**](https://arxiv.org/abs/2305.19452)<br>Paper · ICML 2023 · [Code](https://github.com/google-research/google-research/tree/master/bigger_better_faster)<br>Games<br>`width` `critic` `replay` `plasticity` | **Policy performance** · Controlled · Figs. 6–8<br>On Atari 100K, larger value networks benefited from a combination of architectural and training changes. The ablations include replay ratio and parameter resets. |

### Critics, replay and update ratios

| Source and setting | Finding and evidence |
|:---|:---|
| <a id="source-sao"></a>[**Single-Rollout Asynchronous Optimization for Agentic Reinforcement Learning**](https://arxiv.org/abs/2607.07508)<br>Paper · arXiv 2026<br>Tool-using agents, Language<br>`critic` `async` `policy-gradient` `post-training` | **Policy performance** · Controlled · Tables 3–4 and Fig. 4<br>Single-rollout training removes the wait for other completions of the same prompt. In the SAO ablations, updating the critic more often improved its value estimates compared with equal update frequency. |
| <a id="source-nauman-2024-bro"></a>[**Bigger, Regularized, Optimistic: scaling for compute and sample-efficient continuous control**](https://arxiv.org/abs/2405.16158)<br>Paper · NeurIPS 2024 · [Code](https://github.com/naumix/BiggerRegularizedOptimistic) · [Project](https://sites.google.com/view/bro-agent/)<br>Control, Robotics<br>`critic` `model-size` `normalization` `utd` `robotics` | **Policy performance** · Controlled · Figs. 6–8<br>BRO combines larger regularized critics with optimistic exploration. Component ablations show that critic regularization matters for the gains in continuous control. |
| <a id="source-farebrother-2024-stop-regressing"></a>[**Stop Regressing: Training Value Functions via Classification for Scalable Deep RL**](https://arxiv.org/abs/2403.03950)<br>Paper · ICML 2024<br>Games, Control<br>`critic` `representation` `instability` `model-size` | **Policy performance** · Controlled · Figs. 4–7<br>On the tested online and offline tasks, training value functions with categorical cross-entropy improved scaling with network capacity relative to squared error. |
| <a id="source-doro-2023-replay-ratio-barrier"></a>[**Sample-Efficient Reinforcement Learning by Breaking the Replay Ratio Barrier**](https://openreview.net/forum?id=OpC-9aBBVJe)<br>Paper · ICLR 2023<br>Games, Control<br>`utd` `replay` `plasticity` | **Policy performance** · Controlled · Atari 100K and DeepMind Control replay sweeps<br>Partial or full parameter resets let agents benefit from more gradient updates per interaction on Atari 100K and DeepMind Control. |
| <a id="source-chen-2021-redq"></a>[**Randomized Ensembled Double Q-Learning: Learning Fast Without a Model**](https://arxiv.org/abs/2101.05982)<br>Paper · ICLR 2021 · [Code](https://github.com/watchernyu/REDQ)<br>Control<br>`critic` `utd` `replay` `off-policy` | **Policy performance** · Controlled · Figs. 1–3<br>With frequent updates per interaction, taking the target minimum over random subsets of an ensemble helped control Q-value bias in continuous control. |

### Policy gradients and batch size

| Source and setting | Finding and evidence |
|:---|:---|
| <a id="source-maxrl"></a>[**Maximum Likelihood Reinforcement Learning**](https://arxiv.org/abs/2602.02710)<br>Paper · [ICML 2026](https://proceedings.mlr.press/v306/tajwar26a.html) · [Code](https://github.com/tajwarfahim/maxrl) · [Project](https://zanette-labs.github.io/MaxRL/)<br>Language<br>`policy-gradient` `reward` `compute` `batch-size` | **Policy performance** · Analysis · Theorem 2 and Appendix C<br>For binary outcomes, MaxRL defines a different objective for each rollout count. Its objectives approach log success probability as sampling increases. Other estimators need not share this property. |
| <a id="source-beukman-2026-ppo-1m-envs"></a>[**Preventing Learning Stagnation in PPO by Scaling to 1 Million Parallel Environments**](https://arxiv.org/abs/2603.06009)<br>Paper · [RLC 2026](https://rlj.org/papers/beukman2026preventing)<br>Games<br>`on-policy` `policy-gradient` `parallelism` `batch-size` `instability` | **Policy performance** · Controlled · Figs. 9–11<br>Keeping the minibatch size and learning rate fixed as rollout batches grew worked well in the sweep. On Kinetix, PPO with over a million parallel environments improved through a trillion transitions. |
| <a id="source-park-2026-adaptive-batch-scaling"></a>[**Scalable Reinforcement Learning via Adaptive Batch Scaling**](https://arxiv.org/abs/2605.21557)<br>Paper · [ICML 2026](https://proceedings.mlr.press/v306/park26w.html) · [Code](https://github.com/daisophila/ABS)<br>Games<br>`batch-size` `plasticity` `instability` | **Policy performance** · Controlled · Figs. 2–3 and Table 1<br>Adapting rollout length improved scores over default PQN on most Atari-10 games. Fixed batches still scored higher on some tasks, including large batches on Bowling and small batches on Frostbite. |
| <a id="source-liu-2025-dr-grpo"></a>[**Understanding R1-Zero-Like Training: A Critical Perspective**](https://arxiv.org/abs/2503.20783)<br>Paper · arXiv 2025 · [Code](https://github.com/sail-sg/understand-r1-zero)<br>Language<br>`policy-gradient` `normalization` `implementation` | **Policy performance** · Controlled · Fig. 5<br>In group-relative reasoning experiments, response-length normalization favored longer incorrect answers. Removing it improved token efficiency in the reported setup. |
| <a id="source-singla-2024-sapg"></a>[**SAPG: Split and Aggregate Policy Gradients**](https://arxiv.org/abs/2407.20230)<br>Paper · ICML 2024 · [Code](https://github.com/jayeshs999/sapg) · [Project](https://sapg-rl.github.io/)<br>Robotics<br>`on-policy` `policy-gradient` `parallelism` `robotics` | **Policy performance** · Controlled · Figs. 2–3 and experiments<br>When PPO gains saturated with more environments, training multiple follower policies and combining their samples with importance weights improved several simulated control tasks. |
| <a id="source-andrychowicz-2020-what-matters-on-policy"></a>[**What Matters In On-Policy Reinforcement Learning? A Large-Scale Empirical Study**](https://arxiv.org/abs/2006.05990)<br>Paper · ICLR 2021<br>Control<br>`on-policy` `batch-size` `normalization` `actor` `critic` `implementation` | **Policy performance** · Controlled · Implementation sweeps, Figs. 15–21<br>Sweeps over five continuous-control tasks found that network sharing, width and other implementation choices affected on-policy learning. Treat the implementation as a comparison variable. |

### Stability over long runs

| Source and setting | Finding and evidence |
|:---|:---|
| <a id="source-score-centering"></a>[**Score Centering Stabilizes Off-policy Reinforcement Learning**](https://arxiv.org/abs/2609.20807)<br>Paper · arXiv 2026 · [Code](https://github.com/martin-marek/score-centering)<br>Language<br>`policy-gradient` `off-policy` `numerics` `instability` | **Policy performance** · Controlled · Figs. 1, 3–4<br>Under heavy sampler quantization, centering the policy score reduced drift. Combining centering with importance sampling also improved stability with delayed sampler updates. |
| <a id="source-cui-2025-entropy-mechanism"></a>[**The Entropy Mechanism of Reinforcement Learning for Reasoning Language Models**](https://arxiv.org/abs/2505.22617)<br>Paper · arXiv 2025<br>Language<br>`entropy` `policy-gradient` `instability` | **Policy performance** · Controlled · Figs. 3–6 and covariance ablations<br>Policy entropy tracked validation performance on math and code tasks. Limiting updates on high-covariance tokens reduced early entropy collapse in these runs. |
| <a id="source-tang-2024-chain-churn"></a>[**Improving Deep Reinforcement Learning by Reducing the Chain Effect of Value and Policy Churn**](https://arxiv.org/abs/2409.04792)<br>Paper · NeurIPS 2024 · [Code](https://github.com/bluecontra/CHAIN) · [Project](https://bluecontra.github.io/CHAIN/)<br>Games, Control<br>`instability` `critic` `actor` | **Policy performance** · Controlled · Figs. 3–5, 7<br>Regularizing prediction changes outside the current batch reduced value and policy churn and improved the performance of wider PPO networks on several control tasks. |
| <a id="source-lyle-2024-normalization-elr"></a>[**Normalization and effective learning rates in reinforcement learning**](https://arxiv.org/abs/2407.01800)<br>Paper · NeurIPS 2024<br>Games<br>`normalization` `plasticity` `instability` | **Policy performance** · Controlled · Figs. 3–4, 6<br>Growing weight norms reduced effective learning rates in normalized networks. Normalize-and-Project made learning-rate schedules easier to control under distribution shifts. |
| <a id="source-sokar-2023-dormant-neuron"></a>[**The Dormant Neuron Phenomenon in Deep Reinforcement Learning**](https://arxiv.org/abs/2302.12902)<br>Paper · ICML 2023<br>Games<br>`plasticity` `representation` | **Policy performance** · Controlled · Figs. 4–7 and ReDo experiments<br>Inactive units accumulated with training and higher replay ratios. Recycling dormant units helped maintain capacity and improved performance in the tested settings. |
| <a id="source-nikishin-2022-primacy-bias"></a>[**The Primacy Bias in Deep Reinforcement Learning**](https://arxiv.org/abs/2205.07802)<br>Paper · ICML 2022 · [Code](https://github.com/evgenii-nikishin/rl_with_resets)<br>Control, Games<br>`plasticity` `replay` `instability` | **Policy performance** · Controlled · Figs. 2, 5–7<br>Early experience could impair learning on later replay data. Periodically resetting part of the network improved results at high replay ratios on some tasks. |
| <a id="source-kumar-2021-implicit-under-param"></a>[**Implicit Under-Parameterization Inhibits Data-Efficient Deep Reinforcement Learning**](https://arxiv.org/abs/2010.14498)<br>Paper · ICLR 2021 · [Project](https://agarwl.github.io/iup/)<br>Games, Control<br>`representation` `critic` `instability` | **Policy performance** · Controlled · Figs. 3–4<br>Repeated bootstrapped value updates reduced the effective rank of learned features in several experiments, even in networks with many parameters. |

[Back to topics](#browse-by-topic)

## RL Infrastructure and Systems

| Source and setting | Finding and evidence |
|:---|:---|
| <a id="source-rocket"></a>[**RL infrastructure at Microsoft AI**](https://microsoft.ai/pdf/RL-Infrastructure-at-Microsoft-AI.pdf)<br>Technical report · Microsoft AI 2026<br>Tool-using agents, Language<br>`async` `distributed` `compute` `horizon` | **Policy performance** · Systems · Fig. 4 and pp. 6–7<br>Rocket allocates spare learner capacity to shorten queues. One illustrated group waited 12 seconds after completion. Tokens also aged during generation and while waiting for other responses. |
| <a id="source-tinker-kl0"></a>[**Zero Train-Inference Mismatch on Tinker**](https://thinkingmachines.ai/news/zero-train-inference-mismatch/)<br>Engineering blog · Thinking Machines Lab 2026<br>Language<br>`numerics` `async` `implementation` | **Policy performance** · Systems · Catching bugs with KL0 and Non-zero KL cases<br>On supported models, matching inputs and weights yielded bitwise-identical token log probabilities. This check caught checkpoint precision errors. Asynchronous weight lag can still produce nonzero KL. |
| <a id="source-fu-2025-areal"></a>[**AReaL: A Large-Scale Asynchronous Reinforcement Learning System for Language Reasoning**](https://arxiv.org/abs/2505.24298)<br>Paper · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/33c00862bfa29ac72ecf630a41e19352-Abstract-Conference.html) · [Code](https://github.com/inclusionAI/AReaL)<br>Language<br>`async` `distributed` `policy-gradient` `compute` | **Policy performance** · Systems · Figs. 4–5<br>Balancing rollout and learner workloads to bound sample age, together with a modified PPO objective, gave up to 2.77× speedup over synchronous baselines at equal GPU count on math and code tasks. |
| <a id="source-seo-2025-fasttd3"></a>[**FastTD3: Simple, Fast, and Capable Reinforcement Learning for Humanoid Control**](https://arxiv.org/abs/2505.22642)<br>Paper · arXiv 2025 · [Code](https://github.com/younggyoseo/FastTD3)<br>Robotics<br>`off-policy` `parallelism` `batch-size` `critic` `robotics` `compute` | **Policy performance** · Systems · Figs. 3, 5–6<br>Combining GPU simulation, large batches and a distributional critic let FastTD3 solve several HumanoidBench tasks in under three hours on one A100. |
| <a id="source-suarez-2024-pufferlib"></a>[**PufferLib: Making Reinforcement Learning Libraries and Environments Play Nice**](https://arxiv.org/abs/2406.12905)<br>Paper · arXiv 2024 · [Code](https://github.com/PufferAI/PufferLib)<br>Games<br>`on-policy` `parallelism` `async` `compute` `implementation` | **Policy performance** · Systems · Tables 1–2<br>PufferLib measures emulation overhead and vectorized steps per second separately. The relative cost of wrapping an environment depends on how fast its own step function runs. |
| <a id="source-li-2023-parallel-q-learning"></a>[**Parallel Q-Learning: Scaling Off-policy Reinforcement Learning under Massively Parallel Simulation**](https://arxiv.org/abs/2307.12983)<br>Paper · ICML 2023 · [Code](https://github.com/Improbable-AI/pql)<br>Robotics<br>`off-policy` `parallelism` `replay` `compute` `robotics` | **Policy performance** · Systems · Figs. 5–8<br>Separating collection, actor updates and critic updates enabled Q-learning with tens of thousands of GPU environments. The best update balance depended on parallelism. |
| <a id="source-petrenko-2020-sample-factory"></a>[**Sample Factory: Egocentric 3D Control from Pixels at 100000 FPS with Asynchronous Reinforcement Learning**](https://arxiv.org/abs/2006.11751)<br>Paper · ICML 2020 · [Code](https://github.com/alex-petrenko/sample-factory)<br>Games<br>`async` `parallelism` `compute` `distributed` | **Policy performance** · Systems · Figs. 1–4<br>Asynchronous sampling, batched GPU inference and off-policy correction sustained over 100,000 frames per second on a single machine in the reported 3D environments. |
| <a id="source-espeholt-2020-seed-rl"></a>[**SEED RL: Scalable and Efficient Deep-RL with Accelerated Central Inference**](https://arxiv.org/abs/1910.06591)<br>Paper · ICLR 2020 · [Code](https://github.com/google-research/seed_rl)<br>Games<br>`distributed` `compute` `data` `async` | **Policy performance** · Systems · Fig. 4 and Tables 4–5<br>Centralized accelerator inference reduced the reported cost per billion frames on DeepMind Lab and Google Research Football compared with the distributed inference baseline. |
| <a id="source-openai-five"></a>[**Dota 2 with Large Scale Deep Reinforcement Learning**](https://arxiv.org/abs/1912.06680)<br>Technical report · OpenAI 2019<br>Games<br>`async` `self-play` `distributed` `on-policy` | **Policy performance** · Controlled · Fig. 5b and Appendix M.2<br>Artificially delaying Dota 2 rollouts by about eight parameter versions slowed early training in a smaller run. The measured sensitivity depends on how much the policy changes per version. |

[Back to topics](#browse-by-topic)

## Environments and Experience Generation

| Source and setting | Finding and evidence |
|:---|:---|
| <a id="source-success-guided-sampling"></a>[**A Balanced Data Diet: Addressing the Exploration Bottleneck in Mega-Scale RL for Robot Control**](https://arxiv.org/abs/2610.12465)<br>Paper · arXiv 2026<br>Robotics<br>`parallelism` `curriculum` `robotics` | **Policy performance** · Controlled · Fig. 5<br>Across locomotion and assembly experiments with up to about a million environments, prioritizing starting conditions of intermediate difficulty improved success relative to uniform sampling on difficult tasks. |
| <a id="source-alpha-nist"></a>[**AlphaNIST: Emergent Assembly Skills from Binary Task Rewards**](https://arxiv.org/abs/2610.13354)<br>Paper · arXiv 2026 · [Project](https://alpha-nist.github.io/)<br>Robotics<br>`multi-task` `curriculum` `parallelism` `robotics` `reward` | **Capability acquisition** · Controlled · §V-A, Fig. 5<br>One policy trained jointly on 20 simulated assemblies learned difficult pairs that separate policies rarely solved. The experiment matched interactions per run. Training the specialists required 20 separate runs. |
| <a id="source-autoenvscaling"></a>[**AutoEnvScaling: Automating the Data Flywheel with Terminal Agents**](https://arxiv.org/abs/2610.14163)<br>Paper · arXiv 2026 · [Code](https://github.com/MSR-Orchard/AutoEnvScaling) · [Project](https://auto-env-scaling.github.io/)<br>Tool-using agents, Language<br>`data` `grading` `curriculum` `compute` | **Capability acquisition** · Controlled · Tables 2–3<br>Letting agents build and test RL environments reduced the cost per valid environment relative to prompt-only generation for six of eight proposer models. The two remaining models produced more valid environments at higher unit cost. |
| <a id="source-bharthulwar-2025-staggered-resets"></a>[**Staggered Environment Resets Improve Massively Parallel On-Policy Reinforcement Learning**](https://arxiv.org/abs/2511.21011)<br>Paper · NeurIPS 2025 · [Code](https://github.com/siddharthbharthulwar/staggered-resets)<br>Robotics<br>`on-policy` `parallelism` `batch-size` `robotics` `instability` | **Policy performance** · Controlled · Figs. 3–5<br>Staggering episode resets reduced oscillations in the states seen by successive PPO updates and improved sample efficiency on the tested robotics tasks. |
| <a id="source-rudin-2021-walk-in-minutes"></a>[**Learning to Walk in Minutes Using Massively Parallel Deep Reinforcement Learning**](https://arxiv.org/abs/2109.11978)<br>Paper · CoRL 2021 · [Code](https://github.com/leggedrobotics/rsl_rl)<br>Robotics<br>`on-policy` `parallelism` `batch-size` `robotics` `implementation` | **Policy performance** · Controlled · Figs. 4, 7–8<br>With thousands of simulated robots on one GPU, PPO learned flat-ground locomotion in under four minutes. The authors also evaluated a policy on a physical ANYmal. |
| <a id="source-xland"></a>[**Open-Ended Learning Leads to Generally Capable Agents**](https://arxiv.org/abs/2107.12808)<br>Technical report · DeepMind 2021 · [Project](https://deepmind.google/blog/generally-capable-agents-emerge-from-open-ended-play/)<br>Games<br>`curriculum` `transfer` `multi-task` `post-training` | **Capability acquisition** · Controlled · §6.5, Fig. 27<br>After open-ended training, a further 100M steps improved reward on hand-authored levels. Most scratch runs earned no reward in those same 100M steps. The adaptation budget excludes pretraining. |
| <a id="source-agarwal-2020-optimistic-offline-rl"></a>[**An Optimistic Perspective on Offline Reinforcement Learning**](https://arxiv.org/abs/1907.04543)<br>Paper · ICML 2020 · [Code](https://github.com/google-research/batch_rl) · [Project](https://offline-rl.github.io/)<br>Games<br>`offline-rl` `data` `replay` | **Policy performance** · Controlled · DQN Replay dataset ablations<br>With sufficiently diverse logged Atari experience, offline Q-learning with random ensemble mixtures outperformed the policy that generated the data. |
| <a id="source-fedus-2020-revisiting-replay"></a>[**Revisiting Fundamentals of Experience Replay**](https://arxiv.org/abs/2007.06700)<br>Paper · ICML 2020 · [Code](https://github.com/google-research/google-research/tree/master/experience_replay)<br>Games<br>`replay` `utd` `data` `off-policy` | **Policy performance** · Controlled · Figs. 1–4 and replay-ratio experiments<br>Larger replay buffers helped some Atari agents more than others. The benefit depended on the learning algorithm and the use of multi-step returns. |

[Back to topics](#browse-by-topic)

## Rewards, Feedback and Credit Assignment

| Source and setting | Finding and evidence |
|:---|:---|
| <a id="source-gdpo"></a>[**GDPO: Group reward-Decoupled Normalization Policy Optimization for Multi-reward RL Optimization**](https://arxiv.org/abs/2601.05242)<br>Paper · [ICML 2026](https://proceedings.mlr.press/v306/liu26aa.html) · [Code](https://github.com/NVlabs/GDPO)<br>Tool-using agents, Language<br>`reward` `normalization` `policy-gradient` | **Policy performance** · Controlled · Fig. 4 and Tables 1–3<br>Normalizing each reward before aggregation distinguished outcomes that a normalized total merged. The authors measured gains over GRPO on tool calling and reasoning tasks. |
| <a id="source-yu-2025-dapo"></a>[**DAPO: An Open-Source LLM Reinforcement Learning System at Scale**](https://arxiv.org/abs/2503.14476)<br>Paper · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/a4277440d50f1f15d2cb4c14f7e0c0d2-Abstract-Conference.html) · [Code](https://github.com/BytedTsinghua-SIA/DAPO) · [Project](https://dapo-sia.github.io/)<br>Language<br>`policy-gradient` `entropy` `batch-size` `implementation` | **Policy performance** · Controlled · Figs. 5–6 and Table 1<br>DAPO resampled prompts when all responses received the same outcome. The authors separately studied asymmetric clipping and token-level loss aggregation. |
| <a id="source-park-2025-horizon-reduction"></a>[**Horizon Reduction Makes RL Scalable**](https://arxiv.org/abs/2506.04168)<br>Paper · NeurIPS 2025 · [Code](https://github.com/seohongpark/horizon-reduction)<br>Control, Robotics<br>`offline-rl` `data` `horizon` `hierarchy` | **Policy performance** · Controlled · Figs. 3–5 and horizon ablations<br>On long-horizon offline goal-reaching tasks, larger networks alone did not solve the hardest problems. Shortening the value and policy horizons improved scaling with data. |
| <a id="source-eureka"></a>[**Eureka: Human-Level Reward Design via Coding Large Language Models**](https://arxiv.org/abs/2310.12931)<br>Paper · ICLR 2024 · [Code](https://github.com/eureka-research/Eureka)<br>Robotics, Control<br>`reward` `multi-task` `robotics` | **Capability acquisition** · Controlled · Main benchmark and Fig. 14<br>Searching over executable rewards beat expert rewards on 83% of 29 simulated tasks. Removing feedback from earlier training runs hurt reward search. The comparison measures task performance, leaving engineer time open. |

[Back to topics](#browse-by-topic)

## RL Post-Training and Generalization

| Source and setting | Finding and evidence |
|:---|:---|
| <a id="source-hil-serl"></a>[**Precise and Dexterous Robotic Manipulation via Human-in-the-Loop Reinforcement Learning**](https://arxiv.org/abs/2410.21845v3)<br>Paper · Science Robotics 2025 · [Code](https://github.com/rail-berkeley/hil-serl) · [Project](https://hil-serl.github.io/)<br>Robotics<br>`robotics` `skill-cost` `off-policy` | **Capability acquisition** · Controlled · arXiv v3, Table 1 and Fig. 5<br>During 1–2.5 hours of real-robot training, human intervention rates fell toward zero on the illustrated manipulation tasks. Training time includes scripted motions and stops but does not measure total engineer-hours. |
| <a id="source-recap"></a>[**π*0.6: a VLA That Learns From Experience**](https://arxiv.org/abs/2511.14759)<br>Technical report · Physical Intelligence 2025<br>Robotics<br>`post-training` `offline-rl` `multi-task` `robotics` | **Policy performance** · Controlled · Figs. 7–8<br>Adding on-robot experience to the offline RL and supervised fine-tuning baseline more than doubled successful completions per hour for diverse laundry folding and espresso preparation. This measures execution throughput. |
| <a id="source-automate"></a>[**AutoMate: Specialist and Generalist Assembly Policies over Diverse Geometries**](https://arxiv.org/abs/2407.08028)<br>Paper · RSS 2024 · [Code](https://github.com/isaac-sim/IsaacGymEnvs/blob/automate/docs/automate.md) · [Project](https://bingjietang718.github.io/automate/)<br>Robotics<br>`multi-task` `post-training` `transfer` `robotics` | **Capability acquisition** · Controlled · Supplement M, Fig. S22<br>Simulation success averaged about 80% when combining 10 or 20 specialists, then about 30% with 40. Each generalist was evaluated on its own assembly set, so task composition also changed. |
| <a id="source-dr-eureka"></a>[**DrEureka: Language Model Guided Sim-To-Real Transfer**](https://arxiv.org/abs/2406.01967)<br>Paper · RSS 2024 · [Code](https://github.com/eureka-research/DrEureka) · [Project](https://eureka-research.github.io/dr-eureka/)<br>Robotics<br>`sim-to-real` `transfer` `reward` `robotics` | **Capability acquisition** · Controlled · Tables I–II and Fig. 5<br>Searching over simulation randomization and rewards produced competitive hardware policies for walking and cube rotation. On the walking setup, a policy using the simulation-only reward search failed on hardware. |
| <a id="source-springenberg-2024-offline-ac-scales"></a>[**Offline Actor-Critic Reinforcement Learning Scales to Large Models**](https://arxiv.org/abs/2402.05546)<br>Paper · ICML 2024<br>Control, Robotics<br>`model-size` `transformer` `actor` `critic` `offline-rl` `robotics` | **Capability acquisition** · Controlled · Fig. 3 and multi-task evaluation<br>Offline actor-critic training with attention scaled to large policies trained jointly across control tasks, including tasks with suboptimal demonstrations. |
| <a id="source-robofume"></a>[**Robot Fine-Tuning Made Easy: Pre-Training Rewards and Policies for Autonomous Real-World Reinforcement Learning**](https://arxiv.org/abs/2310.15145)<br>Paper · ICRA 2024 · [Project](https://robofume.github.io/)<br>Robotics<br>`post-training` `transfer` `offline-rl` `reward` | **Capability acquisition** · Controlled · Table I<br>Across five manipulation tasks, 30,000 online steps per task (2–4 hours) improved the offline policy. Pot-lid success rose from 40% to 95%, while pot pick-and-place rose from 35% to 55% at the same step budget. |
| <a id="source-kumar-2023-offline-q-scales"></a>[**Offline Q-Learning on Diverse Multi-Task Data Both Scales And Generalizes**](https://arxiv.org/abs/2211.15144)<br>Paper · ICLR 2023 · [Project](https://sites.google.com/view/offline-rl-atari/)<br>Games<br>`offline-rl` `data` `model-size` `critic` `multi-task` | **Capability acquisition** · Controlled · Figs. 6–8<br>Pretraining offline Q-functions across Atari games improved adaptation to unseen games with limited data and to new variants of training games. |
| <a id="source-chebotar-2023-q-transformer"></a>[**Q-Transformer: Scalable Offline Reinforcement Learning via Autoregressive Q-Functions**](https://arxiv.org/abs/2309.10150)<br>Paper · CoRL 2023 · [Project](https://qtransformer.github.io/)<br>Robotics<br>`offline-rl` `transformer` `critic` `robotics` `data` `multi-task` | **Capability acquisition** · Controlled · Figs. 4, 6<br>An autoregressive Q-function learned from logged robot trajectories outperformed the evaluated imitation and offline RL baselines on a suite of real manipulation tasks. |

[Back to topics](#browse-by-topic)

## Large-Scale RL Case Studies

| Source and setting | Finding and evidence |
|:---|:---|
| <a id="source-flexion-fuse"></a>[**FUSE: A New Post-Training Paradigm for Robot Learning**](https://flexion.ai/news/fuse-a-new-post-training-paradigm-for-robot-learning)<br>Engineering blog · Flexion 2026<br>Robotics<br>`post-training` `skill-cost` `sim-to-real` `transfer` `parallelism` `robotics` | **Policy performance** · Field · Fig. 3<br>Flexion reports average training success around 26%, 72% and over 95% after 1, 10 and 50 GPU-hours across selected skills. The report evaluates hardware separately.<br><br>**Policy performance** · Field · Figs. 4–5<br>After one simulation calibration cycle, hardware tube insertion improved from 85% to 96%. The broader hardware test covered eight selected skills with 100 trials each.<br><br>**Capability acquisition** · Field · Figs. 6–7<br>Of 91 reported unlocks, 51 were new skills and 40 were ports. The share meeting the target within three engineering interventions rose from 6% to 38% across Q1 and Q4 starts. Task mix may differ.<br><br>**Capability acquisition** · Field · Fig. 8<br>The median completed port to another robot took under 10% of the original development time. This compares elapsed time among completed ports and leaves total cost per attempted skill open. |
| <a id="source-intellect-4"></a>[**INTELLECT-4**](https://www.primeintellect.ai/papers/intellect-4.pdf)<br>Technical report · Prime Intellect 2026 · [Code](https://github.com/PrimeIntellect-ai/prime-rl)<br>Tool-using agents, Language<br>`numerics` `async` `policy-gradient` `instability` | **Policy performance** · Systems · §3.4.1 and Appendix M<br>The team reports that trainer–sampler KL diverged over long runs with IcePop alone. Exact score centering with sampling-support replay prevented that divergence in their setup. |
| <a id="source-mimo-v26"></a>[**MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement**](https://arxiv.org/abs/2610.11959)<br>Technical report · Xiaomi 2026<br>Tool-using agents, Language<br>`grading` `reward` `compute` `post-training` | **Policy performance** · Systems · Fig. 3 and §4.1<br>Grading accounted for 12.7% of MiMo-V2.6-Pro RL compute. Rollouts and training accounted for 43.8% and 43.5%. This is one allocation, with no claim of optimality.<br><br>**Capability acquisition** · Field · §4.3.1, Fig. 7 and Eq. 2<br>For selected coding tasks with high pass rates, the team built rubrics from offline attempts and reused them to score each new solution and its development process. The report leaves the cost of building each rubric open.<br><br>**Policy performance** · Controlled · §4.3.2 and Fig. 8<br>In a separate code-only Flash experiment, online grading of mixed-outcome groups sustained pass-rate gains through step 52. Without it, trajectories grew longer and hit the token limit more often. |
| <a id="source-deepseek-r1-zero"></a>[**DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning**](https://arxiv.org/abs/2501.12948v2)<br>Technical report · DeepSeek 2025 · [Project](https://github.com/deepseek-ai/DeepSeek-R1)<br>Language<br>`post-training` `compute` `horizon` | **Policy performance** · Field · arXiv v2, pp. 3–4, Fig. 1<br>At step 8,200, the R1-Zero rollout limit doubled from 32,768 to 65,536 tokens. Response length and accuracy jumped together. Training steps alone therefore obscure a change in the sampling budget. |

[Back to topics](#browse-by-topic)

## Codebases and benchmarks

| Project | Focus | Use it for |
|:---|:---|:---|
| [**qscaled & model_scaling**](https://github.com/prestonfu/qscaled)<br>![GitHub stars](https://img.shields.io/github/stars/prestonfu/qscaled.svg?style=social) | Value-Based / Scaling Laws | Official scaling-law evaluation library and compute-optimal experiment suite accompanying *Value-Based Deep RL Scales Predictably* and *Compute-Optimal Scaling for Value-Based Deep RL*. |
| [**SimBa / SimBaV2**](https://github.com/DAVIAN-Robotics/SimbaV2)<br>![GitHub stars](https://img.shields.io/github/stars/DAVIAN-Robotics/SimbaV2.svg?style=social) | Off-Policy & On-Policy Backbones | Official JAX/PyTorch implementations of residual simplicity-bias and hyperspherically normalized architectures for scaling parameter count and UTD ratios in deep RL. |
| [**BRO (Bigger, Regularized, Optimistic)**](https://github.com/naumix/BiggerRegularizedOptimistic)<br>![GitHub stars](https://img.shields.io/github/stars/naumix/BiggerRegularizedOptimistic.svg?style=social) | High-UTD Off-Policy Continuous Control | Reference implementation for scaling regularized large critics with optimistic exploration across DMControl, Meta-World, and MyoSuite. |
| [**FastTD3**](https://github.com/younggyoseo/FastTD3)<br>![GitHub stars](https://img.shields.io/github/stars/younggyoseo/FastTD3.svg?style=social) | Massively Parallel Off-Policy | Lightweight, `torch.compile`-accelerated large-batch distributional TD3 baseline for GPU-parallel humanoid and locomotion control (IsaacLab, MuJoCo Playground, HumanoidBench). |
| [**RSL-RL**](https://github.com/leggedrobotics/rsl_rl)<br>![GitHub stars](https://img.shields.io/github/stars/leggedrobotics/rsl_rl.svg?style=social) | Massively Parallel On-Policy (PPO) | Fast GPU-native on-policy RL library widely used as the standard PPO baseline for massively parallel legged locomotion and humanoid simulation. |
| [**PufferLib**](https://github.com/PufferAI/PufferLib)<br>![GitHub stars](https://img.shields.io/github/stars/PufferAI/PufferLib.svg?style=social) | High-Throughput Vectorized RL | High-throughput environment vectorization, emulation, and million-FPS on-policy training suite spanning Atari, NetHack, Neural MMO, and custom C/GPU environments. |
| [**Sample Factory**](https://github.com/alex-petrenko/sample-factory)<br>![GitHub stars](https://img.shields.io/github/stars/alex-petrenko/sample-factory.svg?style=social) | Asynchronous Sampling and Learning | Single-machine high-throughput asynchronous PPO/APPO framework achieving >100K FPS on 3D visual control with V-trace off-policy correction. |
| [**CleanRL**](https://github.com/vwxyzjn/cleanrl)<br>![GitHub stars](https://img.shields.io/github/stars/vwxyzjn/cleanrl.svg?style=social) | Single-File Reference Baselines | Self-contained, single-file implementations of PPO, DQN, SAC, TD3, and EnvPool/Isaac variants—ideal for controlled implementation-detail and scaling ablations. |
| [**Isaac Lab**](https://github.com/isaac-sim/IsaacLab)<br>![GitHub stars](https://img.shields.io/github/stars/isaac-sim/IsaacLab.svg?style=social) | GPU-Parallel Benchmark Suite | Modular NVIDIA GPU-accelerated robotics simulation framework for studying massively parallel locomotion, manipulation, and multi-task embodied RL scaling. |
| [**MuJoCo Playground**](https://github.com/google-deepmind/mujoco_playground)<br>![GitHub stars](https://img.shields.io/github/stars/google-deepmind/mujoco_playground.svg?style=social) | GPU-Parallel Benchmark Suite (JAX/MJX) | Open-source GPU-accelerated MuJoCo/MJX robotics and control benchmark suite supporting fast parallel PPO and off-policy scaling experiments. |
| [**AReaL**](https://github.com/inclusionAI/AReaL)<br>![GitHub stars](https://img.shields.io/github/stars/inclusionAI/AReaL.svg?style=social) | Asynchronous RL for Language Models | Large-scale asynchronous rollout-learner RL system with staleness-aware decoupled PPO, serving as a systems reference for async policy-gradient scaling. |
| [**verl**](https://github.com/volcengine/verl)<br>![GitHub stars](https://img.shields.io/github/stars/volcengine/verl.svg?style=social) | Distributed Policy-Gradient Engine (LLM-RL) | Production distributed RL engine (HybridFlow) powering DAPO and large-scale policy-gradient experiments; useful reference for distributed actor-critic/critic-free orchestration. |
| [**PRIME-RL**](https://github.com/PrimeIntellect-ai/prime-rl)<br>![GitHub stars](https://img.shields.io/github/stars/PrimeIntellect-ai/prime-rl.svg?style=social) | Asynchronous RL | Separate rollout orchestration, inference and training when studying multi-turn agents. |
| [**Verifiers**](https://github.com/PrimeIntellect-ai/verifiers)<br>![GitHub stars](https://img.shields.io/github/stars/PrimeIntellect-ai/verifiers.svg?style=social) | Environments and Evaluation | Define tasks, tools and rubrics for training and evaluating language agents. |
| [**Eureka**](https://github.com/eureka-research/Eureka)<br>![GitHub stars](https://img.shields.io/github/stars/eureka-research/Eureka.svg?style=social) | Automated Reward Design | Search over executable reward functions using feedback from simulated policy training. |
| [**DrEureka**](https://github.com/eureka-research/DrEureka)<br>![GitHub stars](https://img.shields.io/github/stars/eureka-research/DrEureka.svg?style=social) | Sim-to-Real Transfer | Study the cost of selecting domain randomization settings alongside reward design. |
| [**DreamerV3**](https://github.com/danijar/dreamerv3)<br>![GitHub stars](https://img.shields.io/github/stars/danijar/dreamerv3.svg?style=social) | Model-Based RL | Vary agent capacity and replay ratio while measuring environment interactions to a target return. |

<details>
<summary>Tag glossary</summary>

| Tag | Meaning |
|:---|:---|
| `scaling-law` | Empirical power laws, sigmoidal compute curves, or cross-scale predictability. |
| `model-size` | Parameter count scaling across backbone, actor, or critic networks. |
| `depth` | Scaling network depth (up to hundreds or 1000+ layers). |
| `width` | Scaling hidden layer width and dense capacity. |
| `sparsity` | Static or dynamic parameter sparsity for parameter efficiency and plasticity. |
| `representation` | Feature rank, representation collapse, or representation-focused scaling. |
| `transformer` | Transformer architectures trained under RL objectives. |
| `moe` | Mixture-of-Experts routing for parameter-scalable RL. |
| `actor` | Policy network capacity, optimization, or policy-gradient behavior. |
| `critic` | Value/Q-function capacity, loss formulation, ensembles, or critic overfitting. |
| `on-policy` | On-policy RL (PPO, TRPO, policy-gradient) scaling dynamics. |
| `policy-gradient` | Policy-gradient estimators, clipping, advantage normalization, or entropy dynamics. |
| `off-policy` | Off-policy value-based or actor-critic RL scaling. |
| `offline-rl` | Scaling RL objectives on static multi-task or large replay datasets. |
| `self-play` | Self-play compute and parameter scaling (e.g., AlphaZero-style agents). |
| `batch-size` | Rollout or SGD batch size scaling and adaptive batching. |
| `parallelism` | Massively parallel environment simulation (including GPU simulation). |
| `async` | Asynchronous rollout-learner decoupling and policy staleness control. |
| `utd` | Update-to-data ratio / replay ratio scaling. |
| `replay` | Experience replay buffer capacity, sampling, and primacy effects. |
| `data` | Environment interaction budget or dataset scale and diversity. |
| `compute` | Compute-optimal resource allocation across model, data, and updates. |
| `distributed` | Multi-actor, centralized-inference, or cluster-scale RL systems. |
| `robotics` | Continuous control, locomotion, manipulation, or embodied RL benchmarks. |
| `plasticity` | Plasticity loss, primacy bias, dormant neurons, and resets. |
| `normalization` | LayerNorm, hyperspherical normalization, and effective learning rate dynamics. |
| `instability` | Bootstrapping amplification, value/policy churn, attention collapse, or divergence. |
| `entropy` | Policy entropy decay, entropy collapse, and exploration preservation. |
| `horizon` | Long-horizon credit assignment and horizon-reduction scaling bottlenecks. |
| `hierarchy` | Hierarchical or multi-step abstractions aiding scaling. |
| `implementation` | Critical algorithmic and low-level implementation ablations affecting scale. |
| `reward` | Reward design, normalization and learning signal quality. |
| `grading` | Verification and evaluation cost or fidelity. |
| `transfer` | Reuse across tasks, domains or robot bodies. |
| `curriculum` | Adaptive selection of tasks and starting states. |
| `skill-cost` | Human effort, training budgets and reuse across skills. |
| `sim-to-real` | Calibration and evaluation on physical robots. |
| `numerics` | Numerical differences between training and sampling. |
| `post-training` | RL applied to an existing policy or pretrained model. |
| `multi-task` | Joint learning or evaluation across multiple tasks. |
| `model-based` | RL with a learned model of the environment. |

</details>

## Related lists

- [Awesome-Distributed-RL](https://github.com/NoakLiu/Awesome-Distributed-RL) — Distributed RL systems, frameworks, and actor-learner infrastructure.
- [Awesome-RL-for-LRMs](https://github.com/TsinghuaC3I/Awesome-RL-for-LRMs) — Reinforcement learning specifically for Large Reasoning Models (LLMs/RLVR).
- [awesome-rl (Benchflow)](https://github.com/benchflow-ai/awesome-rl) — RL for LLM agents, environments, and verifiable rewards.
- [Awesome-ScalingLaws](https://github.com/RZFan525/Awesome-ScalingLaws) — General neural scaling laws (predominantly supervised pretraining and LLMs).
- [awesome-deep-rl](https://github.com/kengz/awesome-deep-rl) — Broad foundational catalog of deep reinforcement learning resources.

## Contributing

Start with a [specific finding and a primary source](docs/curation-rubric.md). Edit [the source registry](data/sources.yaml), [reading routes](data/roadmap.yaml) or [codebases](data/codebases.yaml). The [configuration](data/config.yaml) defines sections and tags.

From the repository root, use Python 3.11+ and PyYAML.

```bash
python3 -m pip install pyyaml
python3 scripts/render_readme.py
python3 scripts/validate.py
python3 -m unittest discover -s tests
```

A [biweekly review](docs/maintenance-sop.md) proposes updates through a single pull request. A human reviews every merge.
