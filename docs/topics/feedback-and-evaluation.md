# When does better feedback beat more rollouts?

Consider a policy that passes every test on most prompts. Whether more samples help
depends on the estimator, the distinctions the grader can make and how well those
distinctions match the real task.

## Three ways a learning signal can disappear

**No variation within a group.** If a group-relative estimator subtracts the group mean,
identical rewards give zero centered advantages for that reward term. Count the all-pass,
all-fail and mixed groups separately. [DAPO, Fig. 6](https://arxiv.org/abs/2503.14476)
studies resampling. Report every generation in the cost, including discarded groups.

**Different outcomes receive the same weight.** For pairs of total rewards (0, 1)
and (0, 2), subtracting the mean and dividing by the standard deviation gives the same
normalized pair, ignoring the numerical stabilizer. [GDPO, Fig. 4 and Tables 1–3](https://arxiv.org/abs/2601.05242)
normalizes individual reward channels before combining them. Check whether those channels
are meaningful and how often each one varies.

**The evaluator misses real failures.** A simulator can confidently score the wrong
behavior. [Flexion, Fig. 4](https://flexion.ai/news/fuse-a-new-post-training-paradigm-for-robot-learning)
reports a naive simulator predicting 98% tube-insertion success while its policy failed
every hardware trial. In a separate comparison, recalibrating the team's existing setup
raised physical success from 85% to 96%. Keep those baselines separate.

## Compare interventions at equal cost

1. **More samples.** Vary samples per task. Record how many distinct tasks fit the budget.
   [MaxRL, Theorem 2](https://arxiv.org/abs/2602.02710) gives an example where the rollout
   count also changes the objective. Check that property for the estimator you use.
2. **Better grading.** Compare a binary check with a reusable rubric on the same held-out
   cases. [MiMo-V2.6, Fig. 3 and §4.3.1](https://arxiv.org/abs/2610.11959) reports spending
   12.7% of its Pro RL compute on grading and reusing rubrics on selected coding tasks.
   Charge for rubric creation and audit a sample of grader disagreements independently.
   The [Flash experiment in Fig. 8](https://arxiv.org/abs/2610.11959) varies online
   grading on mixed-outcome groups. It leaves the value of offline rubric reuse open.
3. **Better tasks.** Compare a fixed reset distribution with a curriculum.
   [Success Guided Sampling, Fig. 5](https://arxiv.org/abs/2610.12465) studies which starting
   states are useful when a large share are already solved or too hard. Evaluate on a
   common distribution to detect selection effects.

For all three, compare the final policy on a separate test. Track success, coverage,
cost per evaluated attempt and agreement with a trusted evaluator. If the metric improves
while external success stays flat, investigate the feedback before increasing scale.

[Back to feedback and credit assignment](../../README.md#rewards-feedback-and-credit-assignment)
