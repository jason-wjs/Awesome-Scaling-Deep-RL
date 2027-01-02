# What does the next reliable skill cost?

A team that adds door opening to a robot and then ports it to four more bodies has one new
task and four ports. A policy that opens five kinds of door might still face just one
evaluation. Define the unit of progress before counting skills.

## Three different ways to scale

| Decision | Useful comparison | What the evidence leaves open |
|:---|:---|:---|
| Train one generalist or many specialists? | In [AlphaNIST, §V-A](https://arxiv.org/abs/2610.13354), joint training across 20 assemblies helped on some tasks that individual policies rarely solved. Each run had the same interaction budget. | The full set of specialists consumed more runs. A fixed total budget could give a different comparison. |
| Combine existing specialists? | [AutoMate, Supplement M, Fig. S22](https://arxiv.org/abs/2407.08028) combined specialists using imitation and RL. Average simulated success fell from roughly 80% for 10 or 20 assemblies to roughly 30% for 40. | The evaluated tasks changed with the training set. Retesting a fixed subset would isolate retention more directly. |
| Reuse a training setup on a new body? | [Flexion FUSE, Figs. 6–8](https://flexion.ai/news/fuse-a-new-post-training-paradigm-for-robot-learning) reports 51 new skills and 40 ports. Median time for completed ports was below one tenth of the initial build time. | A port can reuse the environment, objective and evaluation even if the policy needs training again. The ratio alone gives no absolute labor or compute cost. |

The first two experiments pose different questions. Joint experience can help a policy
discover a grasp that a specialist misses. A later attempt to combine many specialists
can still lose performance. Compare them within each protocol before drawing conclusions
about how many skills a network can represent.

## Count failed attempts

Choose the task family and acceptance test before training. For a robot, specify the
starting-state distribution, tolerance, deadline, retry rule and hardware. Freeze a
held-out set of cases. For language agents, also fix tool access, the harness and the
grading budget.

Report these quantities for each cohort.

| Quantity | Denominator or comparison |
|:---|:---|
| Coverage | Distinct tasks that meet the threshold divided by all tasks attempted |
| Engineering effort | Engineer-hours across all attempts divided by accepted new tasks |
| Training cost | GPU-hours across all attempts divided by accepted new tasks, with accelerator type |
| Transfer cost | Time for each port relative to its own first build, with the number of failed or unfinished ports |
| Retention | Performance on the same old tasks before and after adding new ones |

If no task qualifies, report the spend and zero accepted tasks. Keep shared infrastructure
and pretraining costs visible alongside marginal costs. For example, if a team spends
120 engineer-hours across ten attempts and accepts six skills, it spent **20 hours per
accepted skill**. Counting only successful attempts would hide work on the other four.
This example is illustrative.

## Check the denominator before comparing reports

- **Time to adapt.** [XLand, Fig. 27](https://arxiv.org/abs/2107.12808) compares an existing agent and a fresh agent given 100 million additional steps each. Only the former has already paid for open-ended training.
- **Time to execute.** [RECAP, Figs. 7–8](https://arxiv.org/abs/2511.14759) measures successful tasks per hour after adding robot experience. A faster espresso policy can increase that number without making a new skill cheaper to develop.
- **Human effort.** [FUSE, Fig. 7](https://flexion.ai/news/fuse-a-new-post-training-paradigm-for-robot-learning) reports how often skills reached a target within three interventions. An intervention can take minutes or days. Changes in task mix or follow-up time can also affect quarterly comparisons.

## Track the cost that actually changed

[HIL-SERL, Table 1 and Fig. 5](https://arxiv.org/abs/2410.21845v3) measures how often
an operator takes over during training. Flexion counts an intervention when an engineer
changes the task, simulator or training setup. These are different kinds of work, even
though both teams use the word *intervention*.

[RoboFuME, Table I](https://arxiv.org/abs/2310.15145) spends 30,000 online steps per task.
At an illustrative 80% acceptance threshold, the reported 95% on pot-lid placement
would pass and the 55% on pot pick-and-place would fail. Both attempts consume budget.

The same distinction applies upstream of policy training. [AutoEnvScaling, Table 2](https://arxiv.org/abs/2610.14163)
requires a valid environment to build, accept a reference solution and reject an empty
one. A higher validity rate reduced cost per valid environment on six of eight proposer
models. Measure held-out skill gains separately before treating cheaper environments as
cheaper skills.

## An experiment worth running

Choose a set of previously unseen tasks with matched levels of difficulty. Randomize which
ones start with a reusable task definition, reward and evaluator. Give both groups the
same model, compute budget and hardware acceptance test. Log engineer-hours, training
restarts, rejected skills and time to first passing evaluation. Re-run the old tasks
to measure regressions. This would test whether reuse lowers cost at fixed reliability.

[Back to scaling capabilities](../../README.md#7-scaling-capabilities)
