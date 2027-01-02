# RL Scaling Stability Playbook (Diagnosis & Remedies)

When you increase network size, UTD ratio, parallel environments, or training duration in deep RL
and performance **flattens or collapses**, use this symptom-to-remedy checklist grounded in the
curated papers.

---

## 1. Symptom: Scaling Network Width or Depth Makes Performance Worse

**Possible mechanisms**
- Bootstrapped TD targets induce **feature rank collapse** ([Implicit Under-Parameterization, ICLR 2021](https://arxiv.org/abs/2010.14498)).
- Deep/wide plain MLPs overfit non-stationary targets and suffer gradient interference.
- Transformer critics collapse toward degenerate low-entropy attention maps ([TQL, 2026](https://arxiv.org/abs/2602.01439)).

**Experiments to try**
1. **Replace plain MLPs with residual + normalized blocks:** Use [SimBa (ICLR 2025)](https://arxiv.org/abs/2410.09754)
   (observation normalization + residual MLP + LayerNorm) or [SimBaV2 (ICML 2025)](https://arxiv.org/abs/2502.15280)
   (hyperspherical weight/feature normalization).
2. **Switch value loss from MSE regression to categorical classification:** HL-Gauss / distributional
   cross-entropy ([Stop Regressing, ICML 2024](https://arxiv.org/abs/2403.03950)) stabilizes wide and
   deep value networks across Atari, continuous control, and robotics.
3. **Introduce structured sparsity or conditional routing:** Soft MoE layers
   ([MoE for Deep RL, ICML 2024](https://arxiv.org/abs/2402.08609)) or static one-shot random
   sparsity ([Network Sparsity for DRL, ICML 2025](https://proceedings.mlr.press/v267/ma25l.html))
   unlock parameter scaling where dense widening fails.
4. **Control attention entropy in Transformer Q-functions:** Apply attention-entropy stabilization
   when scaling Transformer critics ([TQL, 2026](https://arxiv.org/abs/2602.01439)).

---

## 2. Symptom: Increasing UTD / Replay Ratio Causes Collapse or Severe Overfitting

**Possible mechanisms**
- **Primacy bias** ([ICML 2022](https://arxiv.org/abs/2205.07802)) locks representations onto early,
  low-quality trajectories.
- **TD-overfitting** intensifies when critic capacity is too small relative to UTD and batch size
  ([Compute-Optimal Value RL, 2025](https://arxiv.org/abs/2508.14881)).
- Critic overestimation bias compounds with every extra gradient step.

**Experiments to try**
1. **Periodic parameter resets:** Partial or full resets of final/critic layers
   ([Primacy Bias, ICML 2022](https://arxiv.org/abs/2205.07802);
   [Breaking the Replay Ratio Barrier, ICLR 2023](https://openreview.net/forum?id=OpC-9aBBVJe);
   [BBF, ICML 2023](https://arxiv.org/abs/2305.19452)).
2. Test a larger critic with LayerNorm, weight decay and optimistic exploration ([BRO, NeurIPS 2024](https://arxiv.org/abs/2405.16158)).
3. **Ensembled conservative targets:** Randomized double-Q ensembles ([REDQ, ICLR 2021](https://arxiv.org/abs/2101.05982)).

---

## 3. Symptom: Agent Learns Fast Initially, Then Loses Ability to Improve

**Possible mechanisms**
- **Dormant neurons** accumulate and shrink effective capacity ([ICML 2023](https://arxiv.org/abs/2302.12902)).
- **Implicit effective learning rate (ELR) decay:** Parameter norms grow under LayerNorm/RMSNorm,
  silently shrinking effective step sizes ([Normalization & ELR, NeurIPS 2024](https://arxiv.org/abs/2407.01800)).
- **Compounding value/policy churn** destabilizes out-of-batch predictions ([CHAIN, NeurIPS 2024](https://arxiv.org/abs/2409.04792)).

**Experiments to try**
1. **Monitor diagnostic telemetry:** Track dormant neuron fraction, feature rank, weight norms,
   and prediction churn alongside reward curves.
2. **Constrain parameter norms:** Apply Normalize-and-Project ([Lyle et al., NeurIPS 2024](https://arxiv.org/abs/2407.01800))
   or hyperspherical normalization ([SimBaV2, ICML 2025](https://arxiv.org/abs/2502.15280)).
3. **Recycle dormant neurons (ReDo)** or add **churn regularization (CHAIN)**.

---

## 4. Symptom: Scaling Parallel Environments or Batch Size Plateaus Early

**Possible mechanisms**
- Synchronous episode resets create periodic distribution shocks ([Staggered Resets, NeurIPS 2025](https://arxiv.org/abs/2511.21011)).
- PPO outer-loop step size vs. update noise causes thrashing ([1M-Env PPO, RLC 2026](https://arxiv.org/abs/2603.06009)).
- Policy entropy collapses prematurely under aggressive clipping ([Entropy Mechanism, 2025](https://arxiv.org/abs/2505.22617);
  [DAPO, 2025](https://arxiv.org/abs/2503.14476)).

**Experiments to try**
1. **Stagger initial episode horizons/resets** across parallel environments.
2. **Hold the PPO minibatch and learning rate fixed** as a first control. Then sweep them separately.
   [Adaptive Batch Scaling](https://arxiv.org/abs/2605.21557) tested behavioral divergence with PQN on Atari.
3. **Preserve exploration entropy:** For token policies, test asymmetric clipping or covariance-gated
   updates. For continuous actions, first check action dispersion and saturation.
4. **Long-horizon offline RL stagnation:** Apply value and policy **horizon reduction**
   ([Park et al., NeurIPS 2025](https://arxiv.org/abs/2506.04168)) at a fixed offline data budget.

[Back to scaling the learner](../../README.md#3-scaling-the-learner)
