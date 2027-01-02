# Scaling on-policy and off-policy RL in parallel simulation

Pick a target return and decide whether interactions, elapsed time or GPU-hours are
scarce. Use the same evaluation protocol when comparing methods. A replay buffer changes
how much learning a policy can extract from an interaction. It also adds sampling, memory
traffic and optimizer work.

| Decision | PPO and related methods | Off-policy actor-critic methods |
|:---|:---|:---|
| What fills a batch? | Recent rollouts, often reused for several epochs | Samples from a replay distribution |
| What changes when workers double? | At fixed rollout length the batch doubles. Holding minibatch size fixed also increases the number of optimizer steps per epoch. | At fixed learner throughput the number of updates per new transition falls. |
| What should be logged? | Realized policy change, episode age at reset, clip fraction, minibatches per epoch | Replay age, updates per new transition, critic error and device memory |
| What can dominate elapsed time? | Synchronization, simulation or large policy updates | Replay sampling, critic updates or data transfer |

## If a larger PPO batch stalls

- **Separate rollout and optimizer batches.** [PPO at one million environments, Figs. 9–11](https://arxiv.org/abs/2603.06009)
  keeps the inner minibatch and learning rate fixed in one successful comparison. Figure 10
  also revisits the [SAPG](https://arxiv.org/abs/2407.20230) baseline and narrows the gap
  with a smaller minibatch. Test this before attributing the whole gain to a new algorithm.
- **Inspect the reset schedule.** [Staggered Resets, Figs. 3–5](https://arxiv.org/abs/2511.21011)
  measures how simultaneous resets change the state distribution between updates.
- **Vary exploration separately.** Compare a common policy with SAPG's follower policies
  or a curriculum over initial states. Keep the evaluation distribution fixed.

[Adaptive Batch Scaling, Figs. 2–3](https://arxiv.org/abs/2605.21557) adjusts the batch
using changes in behavior. The authors tested this with **PQN on Atari**. Applying it to
PPO would require a new experiment.

## If the learner cannot keep up with simulation

[Parallel Q-Learning, Figs. 5–8](https://arxiv.org/abs/2307.12983) decouples collection,
actor updates and critic updates. [FastTD3, Figs. 3 and 5–6](https://arxiv.org/abs/2505.22642)
combines parallel simulation with large batches and a distributional critic. These are
two ways to spend excess simulator throughput. Inspect whether the learner is starved
or saturated before adding workers.

As a baseline, compare [PPO on parallel robots](https://arxiv.org/abs/2109.11978)
with an off-policy agent on the same machine. Match observation and action definitions,
reward, episode limits and evaluation seeds. Record both time to target and total
transitions. If one run never reaches the target, include it at the budget limit.

[Back to scaling experience](../../README.md#4-scaling-experience)
