# Curation charter for Awesome Scaling RL

**Curate for insight, not for coverage.**

A useful entry changes how a researcher or engineer thinks about scaling reinforcement
learning and points to where the claim can be checked. If the field produces ten thousand
papers and we select one hundred, that is a feature.

Apply two tests before proposing anything:

- **Per-entry test.** *What important insight would readers miss if we excluded this work?*
- **Annual bar.** *If someone could only read ten things about scaling RL this year,
  would this belong near that list?*

Both industrial-scale and academic-compute work belong here, with no fixed quota.
Large-scale industry runs expose bottlenecks—policy staleness, numerical drift, task
supply, verifier failure, and skill-engineering cost—that rarely surface in small runs.
Controlled academic studies isolate mechanisms, reproduce failure modes cheaply, and
challenge established assumptions.

Sections 1–6 cover research and engineering entries. For a software project, use the
[RL Infrastructure criteria](#rl-infrastructure).

## 1. Choose the question and section priority

- **Policy performance** asks how a change in resources affects learning on a defined
  task. Examples include return at fixed compute, time to a score, the effect of stale
  rollouts on learning, and a failure mode that limits larger training runs.
- **Capability acquisition** asks how much effort it takes to add reliable behaviors.
  Examples include adaptation budgets, task coverage at a fixed threshold, task and
  verifier engineering effort, reward-design iterations, and time to port a skill. Keep
  different tasks, different embodiments and repeated evaluations of a task distinct.

Require an explicit connection to policy or value improvement under an RL objective.
A measured system constraint or practitioner diagnostic qualifies when the source explains
its role in that learning loop. A model-based agent qualifies when the evidence connects
the resource to policy learning or task performance. Pure pretraining, imitation,
prediction quality, generic cluster benchmarks and leaderboard scores alone fall outside
the scope.

A domain-specific result can stand on its own. State what the authors evaluated.
Label any cross-domain proposal as an experiment in a guide.

### Chapter priorities

The two questions guide selection across all eight chapters. Keep one primary home
for a source and link to it from other chapters when it changes the comparison.

- **Why Scale RL?** Keep a short set of original, signed arguments about scaling.
  Each perspective must identify a specific constraint, offer a distinct explanation
  and lead to a testable question in the catalog. Check the author's original text
  and record the passage in `perspectives` in [config.yaml](../data/config.yaml).
  Attribute each argument and explain its relevance in the PR. Use this opening for
  context only. Empirical results and practitioner findings still need the evidence
  and scoring checks below. Link to the existing entry if the essay is already a source.
- **Scaling Experience** and **Scaling Feedback** deserve particular attention.
  Look for task supply, curriculum design, verifier reliability and grading cost.
- **Scaling Laws & Compute Allocation**, **Scaling RL Infrastructure**,
  **Scaling Capabilities** and **RL at Scale in Practice** need comparable budgets,
  system measurements, adaptation costs or field reports that reveal a constraint.
- **Scaling the Learner** is already well represented. Prioritize counterexamples,
  plasticity, exploration and stability over incremental changes in network size.

## 2. Eligible source types

| `kind` | Scope | What we look for |
|:---|:---|:---|
| `paper` | Academic papers and preprints | New scaling laws, isolated mechanisms, critical ablations, or decisive counterexamples |
| `report` | Frontier model and system technical reports | Training scale, system bottlenecks, ablations, and candid failure modes |
| `blog` | Engineering and research blogs | Verifiable system designs, engineering trade-offs, and diagnostic findings |
| `essay` | Practitioner essays and strictly vetted long-form X articles | First-hand production experience from named builders on recurring RL problems and transferable workflows |
| `talk` | Recorded technical talks and lectures | Substantive engineering or research findings not published elsewhere, with timestamped locators |

Exclude ordinary tweets, news summaries, reposts, and product or launch announcements
without technical substance. Social posts remain useful for discovery, but only strictly
vetted long-form essays qualify as primary `essay` entries.

## 3. Classify each finding

| Label | Minimum support | Limit on the claim |
|:---|:---|:---|
| `controlled` | A baseline, ablation or sweep with the varied quantity and evaluation identified | State what varied together. A matched per-run budget may still cost more across many runs. |
| `analysis` | An explicit derivation, proposition or model | Include the relevant assumptions. A result about one estimator applies to that estimator. |
| `systems` | A trace, measurement or diagnostic of a named stack with an RL consequence | Keep throughput, utilization, numerical agreement and policy quality distinct. |
| `field` | A first-party training or deployment observation with a metric and setting | Attribute it to the team, give denominators where available and flag selection effects. |
| `practice` | First-hand engineering experience, failure patterns or diagnostic workflows from operating RL systems, without a controlled benchmark table | Attribute it to the practitioner or team, name the setting, and treat it as transferable guidance rather than controlled experimental proof. |

The labels describe how each finding was obtained. A technical report can contain a
controlled experiment. A paper can report a field observation. Reserve `practice` for
high-signal first-hand workflows that cannot be captured by benchmark tables alone;
hypotheses without operating experience belong in guides with a proposed test.

## 4. Score a candidate before proposing it

Every candidate should satisfy at least one high-value insight criterion:

- Reveals a new scaling law or compute/data/feedback trade-off.
- Exposes a previously overlooked bottleneck (for example, policy staleness or verifier
  failure).
- Challenges or revises an established belief (for example, a counterexample to depth
  scaling).
- Demonstrates a new scalable training or capability-acquisition paradigm.
- Documents real engineering trade-offs at production scale.
- Shares transferable first-hand practitioner diagnostics or workflows.
- Reports a consequential negative result or failure mode.

Award one point for each criterion below. The first three are mandatory. Require at least
**4/5** and include the score and evidence in the pull request.

1. **Relevance.** Names a scaled resource, cost, bottleneck, or failure mechanism tied to
   one track.
2. **Verification.** A primary source supports the finding at a named figure, table,
   section, page, post heading, or talk timestamp. Verify the version, title, venue or
   author/team, year and links.
3. **Bounded conclusion.** Identifies the baseline or operating context, measured effect
   or practitioner workflow, and important uncertainty. Distinguishes an observation or
   field heuristic from proven causation.
4. **Additional value.** Adds a missing constraint, replication, conflicting result,
   practitioner workflow, or practical comparison beyond what is already in the catalog.
5. **Depth.** Gives enough detail to inspect or apply the trade-off through a sweep,
   derivation, matched comparison, detailed trace, deployment breakdown, or concrete
   diagnostic procedure.

Reject the following even when published at top venues:

- The same mechanism re-tested on another benchmark without new insight.
- Performance gains without an explanation of the mechanism or trade-off.
- Pure parameter, width, or depth scaling that does not change existing scaling conclusions.
- Minor combinations of existing tricks.
- Unsubstantiated speedups, release announcements, promotional demos, and results with no
  identifiable RL contribution.

A missing resource breakdown stays unknown.

## 5. Keep the catalog compact

An awesome list stays useful only if it resists unbounded growth. Use these soft
reference ranges (configured in [config.yaml](../data/config.yaml)) as guardrails, not
quotas to fill:

| Catalog component | Soft reference range | Action near ceiling |
|:---|---:|:---|
| Research & engineering sources | 80–120 | Run a full curation audit before adding more |
| RL Infrastructure projects | 15–25 | Audit for overlapping capabilities and prune |
| Reading guides | 8–12 | Merge overlapping guides before creating new ones |

Apply three rules on every review:

1. **Zero additions is healthy.** Scanning hundreds of papers and adding none is a good
   outcome when nothing meets the insight bar.
2. **Incremental value is mandatory.** A new entry in an already-covered area (such as
   network depth or replay ratios) must state what it adds or revises relative to existing
   entries.
3. **Replace and prune.** When newer work explains a bottleneck more cleanly or
   supersedes an older entry, replace, merge, or demote the older entry instead of
   appending indefinitely.

## 6. Record a source once

Use [sources.yaml](../data/sources.yaml) and the vocabularies in
[config.yaml](../data/config.yaml). Pick one primary section and use multiple claims
when the evidence differs. A source can appear on both reading routes.

| Field | Convention |
|:---|:---|
| `id`, `short_name`, `title` | Stable lowercase slug, short display label and original source title |
| `kind`, `venue`, `year` | `paper`, `report`, `blog`, `essay` or `talk` plus venue, issuing organization or practitioner attribution and publication year. Optional `venue_url` links to the official proceedings. |
| `url`, `arxiv_id` | Official HTTPS URL and unversioned, quoted arXiv ID when available. For a version-specific result, pin the URL and include the revision in the locator. |
| `section`, `group` | A topic ID and, for sections with groups, the group ID |
| `domains`, `tags` | One or more settings and 2–6 topical tags |
| `claims` | One or more records with `track`, `evidence`, `locator` and a concise `finding` |
| `code`, `project` | Optional official links. Omit when unverified. |
| `added_at`, `verified_at`, `notes` | Quoted ISO dates and optional verification context. Preserve the original addition date. |

For example, [FUSE](../README.md#source-flexion-fuse) reports a training curve, a
hardware check and development costs. Each observation gets its own locator. The
[OpenAI Five entry](../README.md#source-openai-five) narrows a long report to an
experiment with artificial delay.

Record recurring or borderline exclusions in [rejected.yaml](../data/rejected.yaml)
(including `incremental-or-redundant` and `promotional-only` exclusions). Revisit a
decision when a primary source changes, new evidence appears or the charter changes.
Move the record in a single PR and explain what changed.

## RL Infrastructure

The [infrastructure list](../data/infrastructure.yaml) helps readers choose a system
to run an RL experiment. Use the following engineering criteria for a project. The
research score above applies separately to claims about its effect on learning.

1. **Identify a bottleneck.** What limits experience generation, feedback, training
   throughput or the ability to add another task?
2. **Describe what carries over.** Name the interface or execution mechanism that
   another task or team can reuse.
3. **Show it in use.** Link to an official example, integration, deployment guide or
   catalog finding that demonstrates the capability. Check the current version.
   A paper is optional. Star counts do not establish engineering value.

The framework list sits in chapter 6, alongside the systems research. Choose one primary layer per project.

- **Environment & Feedback Infrastructure** includes parallel robot environments,
  task execution and reusable scoring. For example, mjlab provides environment
  components on top of MuJoCo Warp. Verifiers brings task definitions and scoring
  into both training and evaluation.
- **Rollout & Training Infrastructure** includes vectorized sampling, distributed
  execution and trainers shared across simulators. RSL-RL qualifies because several
  simulation frameworks share its GPU training interface.

Keep algorithm implementations such as FastTD3 with their research sources. Exclude
standalone benchmarks, general physics engines, general compute libraries, and
overlapping frameworks that do not address a distinct scaling bottleneck. A benchmark
suite can qualify through a reusable RL environment or execution interface.

Use one record with `name`, `url`, `layer`, `domain`, `focus`, `example`, `reference`
and a quoted `verified_at` date. Use the layer and domain keys from
[config.yaml](../data/config.yaml). The example label links to an HTTPS reference
or a quoted `#source-<id>` in the research catalog.
