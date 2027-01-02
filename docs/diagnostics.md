<!-- Generated from data/*.yaml by scripts/render_readme.py. -->

# RL scaling diagnostics

Start with a symptom, then choose a comparison below. Each source links back to the [reading list](../README.md#contents).

| Bottleneck | Symptom | Experiment to try | Sources |
|:---|:---|:---|:---|
| TD overfitting | Bigger batches increase value error in a small critic. | Sweep critic size and update ratio jointly. Compare categorical targets with regression. | [Compute-Optimal Value RL](../README.md#source-fu-2025-compute-optimal-value-rl) · [Stop Regressing (HL-Gauss)](../README.md#source-farebrother-2024-stop-regressing) |
| Plasticity loss | The policy stops adapting while weight norms or dormant unit counts rise. | Compare parameter resets, norm control and dormant unit recycling separately. | [Primacy Bias](../README.md#source-nikishin-2022-primacy-bias) · [Normalization & Effective LR](../README.md#source-lyle-2024-normalization-elr) · [Dormant Neurons (ReDo)](../README.md#source-sokar-2023-dormant-neuron) |
| Representation collapse | Effective feature rank or attention entropy falls as capacity grows. | Inspect features and attention maps before testing sparsity or entropy control. | [Implicit Under-Parameterization](../README.md#source-kumar-2021-implicit-under-param) · [Network Sparsity for Scaling DRL](../README.md#source-ma-2025-network-sparsity-drl) · [TQL](../README.md#source-dong-2026-tql) |
| Parallel rollout correlation | More environments yield similar trajectories and synchronized resets. | Stagger resets or vary behavior across workers while keeping the total batch fixed. | [Staggered Environment Resets](../README.md#source-bharthulwar-2025-staggered-resets) · [SAPG](../README.md#source-singla-2024-sapg) |
| Policy lag | Throughput rises while trajectories span more learner versions. | Log generation and queue delays separately. Compare a bounded queue with a synchronous run. | [OpenAI Five](../README.md#source-openai-five) · [Rocket](../README.md#source-rocket) · [AReaL](../README.md#source-fu-2025-areal) |
| Numerical mismatch | Trainer and sampler disagree even at identical weights. | Replay the same inputs in both engines before changing the optimizer. | [Tinker KL0](../README.md#source-tinker-kl0) · [Score Centering](../README.md#source-score-centering) · [INTELLECT-4](../README.md#source-intellect-4) |
| Exploration or credit assignment | Entropy shrinks early or progress stalls on longer tasks. | Check action diversity and the effective horizon separately. | [Entropy Mechanism of RL](../README.md#source-cui-2025-entropy-mechanism) · [Horizon Reduction](../README.md#source-park-2025-horizon-reduction) |
| Feedback saturation | Most rollout groups contain only passes or only failures. | Measure the fraction of usable groups and compare resampling with richer grading at equal cost. | [DAPO](../README.md#source-yu-2025-dapo) · [MiMo-V2.6](../README.md#source-mimo-v26) |
| Negative transfer | Average success drops as a shared policy takes on more tasks. | Re-evaluate the original tasks separately and compare against a specialist at matched total cost. | [AutoMate](../README.md#source-automate) · [AlphaNIST](../README.md#source-alpha-nist) |
| Simulation mismatch | Simulated success rises while hardware failures persist. | Match starting poses across simulation and hardware, then test the revised setup on held-out cases. | [DrEureka](../README.md#source-dr-eureka) · [Flexion FUSE](../README.md#source-flexion-fuse) |

## Policy performance

How much better can one policy get with a larger budget?

Hold the task and evaluation fixed. Compare return at a fixed budget or time and GPU-hours to a target score.

| Question | First check | Read the evidence |
|:---|:---|:---|
| **Where should the next GPU-hour go?** | Compare model size, batch size and updates per interaction at fixed return. Record the evaluation budget too. | [Compute-Optimal Value RL](../README.md#source-fu-2025-compute-optimal-value-rl) · [DreamerV3](../README.md#source-dreamerv3) · [ScaleRL](../README.md#source-khatri-2025-scalerl) · [R1-Zero](../README.md#source-deepseek-r1-zero) |
| **Why did a wider or deeper network hurt?** | Check the backbone, normalization and value target before scaling again. | [SimBa](../README.md#source-lee-2025-simba) · [1000-Layer CRL](../README.md#source-wang-2025-1000-layer-crl) · [TQL](../README.md#source-dong-2026-tql) · [Stop Regressing (HL-Gauss)](../README.md#source-farebrother-2024-stop-regressing) |
| **Can PPO use a million environments?** | Vary rollout count separately from minibatch size, reset timing and the difficulty of initial states. | [Scaling PPO to 1M Envs](../README.md#source-beukman-2026-ppo-1m-envs) · [Staggered Environment Resets](../README.md#source-bharthulwar-2025-staggered-resets) · [Success Guided Sampling](../README.md#source-success-guided-sampling) |
| **How many updates can a replay buffer support?** | Compare critic capacity and replay age at the same interaction budget. | [Revisiting Experience Replay](../README.md#source-fedus-2020-revisiting-replay) · [REDQ](../README.md#source-chen-2021-redq) · [Breaking the Replay Ratio Barrier](../README.md#source-doro-2023-replay-ratio-barrier) · [BRO](../README.md#source-nauman-2024-bro) |
| **Why did more workers slow down learning?** | Measure policy lag separately from numerical drift and time spent waiting for a group. | [OpenAI Five](../README.md#source-openai-five) · [Rocket](../README.md#source-rocket) · [Tinker KL0](../README.md#source-tinker-kl0) · [SAO](../README.md#source-sao) |
| **When is another rollout worth paying for?** | Inspect the objective, variation within a group and grading cost. | [MaxRL](../README.md#source-maxrl) · [DAPO](../README.md#source-yu-2025-dapo) · [GDPO](../README.md#source-gdpo) · [MiMo-V2.6](../README.md#source-mimo-v26) |

## Capability acquisition

What does it cost to acquire the next reliable skill?

Fix a reliability threshold. Count distinct tasks, new robot ports, failed attempts, engineering time and compute separately.

| Question | First check | Read the evidence |
|:---|:---|:---|
| **Is it cheaper to adapt an existing policy?** | Compare fine-tuning and scratch runs with the same downstream budget. Account for initial training separately. | [XLand](../README.md#source-xland) · [Multi-Task Offline Q Scales](../README.md#source-kumar-2023-offline-q-scales) · [RoboFuME](../README.md#source-robofume) |
| **When does one policy cover more skills?** | Compare joint training with combining specialists. Match the task mix and report aggregate compute across specialists. | [AlphaNIST](../README.md#source-alpha-nist) · [AutoMate](../README.md#source-automate) · [Offline Actor-Critic Scales](../README.md#source-springenberg-2024-offline-ac-scales) |
| **Can we reuse reward and evaluation work?** | Track search trials, validation cost and engineering interventions when moving to another task. | [Eureka](../README.md#source-eureka) · [DrEureka](../README.md#source-dr-eureka) · [AutoEnvScaling](../README.md#source-autoenvscaling) · [MiMo-V2.6](../README.md#source-mimo-v26) |
| **How much effort does a new robot or skill take?** | Separate ports from first builds. Count failed attempts and check the hardware reliability threshold. | [Flexion FUSE](../README.md#source-flexion-fuse) · [HIL-SERL](../README.md#source-hil-serl) · [RoboFuME](../README.md#source-robofume) |
