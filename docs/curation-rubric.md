# Curation Rubric & Inclusion Charter

`Awesome-Scaling-Deep-RL` is a **high-signal knowledge base**, not an automated arXiv feed.
Both human contributors and the biweekly maintenance agent MUST evaluate every candidate paper
against this rubric before adding it to `data/papers.yaml`.

---

## 1. Hard Scope Gate (Pass/Fail)

A candidate paper passes the scope gate **only if** its primary evidence concerns scaling
behavior, scaling failure mechanisms, or remedies for scaling **under an RL objective**
(value learning, actor-critic, policy gradient, self-play, or offline RL with value/policy improvement).

### Automatically Excluded (Do Not Add)
Record rejected borderline candidates in `data/rejected.yaml` with a `reason_code` so future
maintenance runs do not re-evaluate them.

- `out-of-scope-imitation`: Pure imitation learning, behavioral cloning scaling, VLA / robot
  foundation model pretraining, or supervised trajectory modeling (Decision Transformer, Gato, etc.).
- `out-of-scope-world-model`: Pure model-based RL or world-model scaling unless the central
  analysis directly dissects an RL-objective value/policy scaling bottleneck.
- `out-of-scope-llm-benchmark`: LLM reasoning model releases, synthetic data/prompt recipes,
  SFT/distillation pipelines, or benchmark-chasing RLVR reports lacking generalizable RL scaling
  laws or optimization mechanisms.
- `engineering-only`: Systems or application papers that merely say "large-scale" without
  ablation or analysis of scaling axes, throughput-stability trade-offs, or RL bottlenecks.
- `insufficient-scaling-evidence`: Incremental algorithm tweaks evaluated only at a single small
  scale without controlled scaling sweeps or mechanistic diagnostics.

---

## 2. Special Gate for `Transferable Insights from LLM-RL`

Papers from LLM-RL / RLVR are held to an **extra transferability bar** and MUST be placed in
the isolated `llm-rl-transfer` section:

1. **Generalizable Mechanism:** The core contribution must analyze a fundamental RL scaling
   phenomenon (e.g., compute scaling curve fitting, asynchronous staleness bounds, entropy
   collapse dynamics, clipping/importance-sampling bias, critic-free advantage variance).
2. **Language-Agnostic Insight:** The takeaway must remain meaningful if you replace tokens
   with continuous/discrete control actions (i.e., not a prompt template, CoT formatting trick,
   or math-verifier engineering hack).
3. **Controlled Evidence:** Must include systematic ablations or multi-scale sweeps supporting
   the claimed mechanism.

---

## 3. Five-Point Quality Rubric (Minimum 4/5 to Propose)

Score every candidate on five binary criteria (1 point each):

1. **Explicit Scaling Axis or Failure Mechanism:** Clearly isolates at least one axis (model size,
   depth, width, sparsity, batch size, parallel envs, UTD/replay, data, compute, async staleness,
   horizon) or diagnoses a specific RL scaling failure mode.
2. **Controlled Empirical or Theoretical Evidence:** Includes multi-scale sweeps, controlled
   ablations, or rigorous analysis—not a single headline curve.
3. **Primary-Source Verification:** Title, authors, venue/year, arXiv/OpenReview/PMLR URL, and
   any official code/project links are verified directly from primary sources (never from memory).
4. **Non-Redundant Signal:** Adds a genuinely new finding, axis, paradigm, or remedy not already
   fully superseded by an existing entry in `data/papers.yaml`.
5. **Conservative Claimability:** The paper's actual experimental scope supports a crisp,
   falsifiable 1–2 sentence `finding` without hype or over-generalization.

- **Score 4–5/5:** Eligible to propose in a Pull Request.
- **Score ≤ 3/5:** Reject and log in `data/rejected.yaml` if it is a prominent borderline paper
  likely to resurface in future searches.

---

## 4. Writing Style for `Axis / Finding`

- **Be concrete and conservative:** State *what was scaled*, *in what regime* (e.g., online
  value-based RL, massively parallel PPO, offline goal-conditioned RL), and *what changed*.
- **Avoid empty phrasing:** Never write *"Studies scaling in RL"* or *"Achieves state-of-the-art performance."*
- **Tag discipline:** Use 2–6 tags strictly from the whitelist in `data/config.yaml`. Do not invent
  ad-hoc tags without updating `data/config.yaml` and justifying why a new tag is needed.
- **Official links only:** Only populate `code` and `project` with **official** author/lab
  repositories or project pages—never third-party unofficial reproductions. Set `stars_repo: false`
  when the official code lives inside a giant monorepo (e.g., `google-research/google-research` or
  `google/dopamine`) so star badges stay honest.
