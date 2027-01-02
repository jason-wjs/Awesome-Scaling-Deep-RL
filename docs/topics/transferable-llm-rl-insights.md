# Which results from language RL might transfer to control?

The catalog groups sources by the question they answer. A result can be useful in its
original domain even when a transfer experiment has yet to be run. These comparisons
separate the evidence from proposed tests.

## Compute allocation

[ScaleRL, Figs. 1–3](https://arxiv.org/abs/2510.13786) fits sigmoid curves to validation
pass rates. This separates an estimated ceiling from the compute required to approach it.
[Value-based RL, Figs. 2 and 6](https://arxiv.org/abs/2502.04327) instead estimates the
trade-off between data and compute at a target score.

**Test in robotics.** Fit both approaches at several small budgets. Withhold the largest
budget for evaluation and report prediction error. Keep task difficulty and the number
of evaluation trials fixed. A bounded success rate and an unbounded return need different
assumptions about saturation.

## Long and uneven rollouts

[AReaL, Figs. 4–5](https://arxiv.org/abs/2505.24298) measures the trade-off between
asynchronous throughput and stale data in reasoning tasks. [OpenAI Five, Appendix M](https://arxiv.org/abs/1912.06680)
deliberately delays samples from games. [SAO, Fig. 4](https://arxiv.org/abs/2607.07508)
uses a learned baseline to avoid waiting for a group.

**Test in control.** Compare the version gap and time to target for fixed-length fragments
and whole episodes. Keep total hardware fixed and track the proportion of long tasks in
each batch. See [the infrastructure guide](async-infrastructure.md) for instrumentation.

## Entropy and normalization

[Entropy Mechanism](https://arxiv.org/abs/2505.22617) studies token probabilities and
updates to logits. [DAPO](https://arxiv.org/abs/2503.14476) experiments with asymmetric
clipping. [Dr. GRPO](https://arxiv.org/abs/2503.20783) studies how a length-dependent
weight changes the optimization of variable-length answers.

**Test in control.** Compare a per-episode and a per-step loss at a matched transition
budget. Separate episodes ending in success, failure and timeout. With a continuous
policy, measure action dispersion and saturation at the actuator bounds. Discrete token
entropy and differential entropy respond differently to changes in scale.

## Feedback and evaluation

[MiMo-V2.6, §4.3](https://arxiv.org/abs/2610.11959) grades some coding tasks with reusable
rubrics. [DrEureka, Tables I–II](https://arxiv.org/abs/2406.01967) evaluates simulation
choices on physical robots. Both examples raise a practical question about how to audit
a proxy once the policy becomes good at optimizing it.

**Test in either setting.** Sample apparent successes and failures for a separate evaluation.
Track false accepts, false rejects and the extra evaluation cost. Recheck after policy
updates, since the distribution of mistakes can change.

[Back to RL at scale in practice](../../README.md#8-rl-at-scale-in-practice)
