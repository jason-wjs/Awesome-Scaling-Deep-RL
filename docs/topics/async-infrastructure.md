# Where do asynchronous rollouts go stale?

Suppose an extra pool of workers doubles samples per second and the policy takes longer to
reach its target. First check the age of the samples the learner actually uses. Then check
whether the trainer and sampler even agree when given the same checkpoint.

## Trace one sample through the system

Record the policy version at generation, the learner version at that instant and the
learner version at consumption. On a common monotonically increasing version counter,

```text
total version gap = (learner at generation − sampler at generation)
                  + (learner at consumption − learner at generation)
```

The first term measures weight propagation delay. The second includes the time spent
finishing the rollout, waiting for siblings and sitting in a learner queue. Log timestamps
for each event as well. A version gap of eight means something different after changing
the optimizer, minibatch size or update frequency.

| Observation | First intervention to test | Evidence |
|:---|:---|:---|
| The sampler starts behind the learner | Increase weight refresh frequency and measure the communication overhead. | [Rocket, Fig. 4 and pp. 6–7](https://microsoft.ai/pdf/RL-Infrastructure-at-Microsoft-AI.pdf) separates sampler lag from subsequent waiting. |
| Individual completions wait for their group | Compare group-relative updates with a learned baseline. Include critic training in the budget. | [SAO, Tables 3–4](https://arxiv.org/abs/2607.07508) studies the cost of relying on a critic when processing one rollout at a time. |
| Finished groups queue for training | Limit outstanding work or reserve learner capacity. Log dropped samples by task difficulty. | [Rocket, p. 7](https://microsoft.ai/pdf/RL-Infrastructure-at-Microsoft-AI.pdf) gives an example of a short queue at the cost of idle learner capacity. |
| Older data predicts slower learning | Inject a controlled delay with the worker count fixed. | [OpenAI Five, Fig. 5b and Appendix M.2](https://arxiv.org/abs/1912.06680) varied queue length during smaller Dota 2 runs. |

For a long trajectory, record the gap per decision or chunk. An episode can span several
checkpoint versions. Report both the median and upper tail, broken down by task duration.

## Separate numerical mismatch from policy lag

Replay a fixed batch through both engines with identical inputs, weights, attention masks
and sampling support. Compare selected-action log probabilities. A difference in this test
can arise with zero version gap.

[Thinking Machines, *Catching bugs with KL0*](https://thinkingmachines.ai/news/zero-train-inference-mismatch/)
describes a checkpoint precision mismatch that this test exposed. Its bitwise guarantee
applies to supported configurations. Live asynchronous updates can still produce nonzero KL.

When exact agreement is too expensive, [Score Centering, Figs. 1 and 3–4](https://arxiv.org/abs/2609.20807)
tests an alternative under quantization and delayed updates. [INTELLECT-4, §3.4.1](https://www.primeintellect.ai/papers/intellect-4.pdf)
reports a long-run stability benefit from combining exact centering with IcePop. That stack
also replays the sampler's token support. A continuous-action implementation would need
its own estimator and validation.

## Decide whether more parallelism helped

Run a synchronous baseline and compare asynchronous runs at two outstanding-work limits.
Keep hardware, task mixture and evaluation fixed. Plot return against elapsed time,
accepted interactions and GPU-hours separately. Include skipped or timed-out tasks in
the accounting. A queue policy that preferentially drops hard tasks may make training
look faster simply by changing the training distribution.

[Back to infrastructure](../../README.md#rl-infrastructure-and-systems)
