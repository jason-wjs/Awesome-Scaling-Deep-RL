# Curation charter for Awesome Scaling RL

A useful entry answers a question about scaling reinforcement learning and tells readers
where to check the answer. Papers, technical reports and engineering posts can all
qualify. Apply the same test to robotics, control, games, language and tool-using agents.

Sections 1–4 cover research findings. For a software project, use the
[RL Infrastructure criteria](#rl-infrastructure).

## 1. Choose the question

- **Policy performance** asks how a change in resources affects learning on a defined
  task. Examples include return at fixed compute, time to a score, the effect of stale
  rollouts on learning, and a failure mode that limits larger training runs.
- **Capability acquisition** asks how much effort it takes to add reliable behaviors.
  Examples include adaptation budgets, task coverage at a fixed threshold, the number
  of reward-design iterations and the time to port a skill. Keep different tasks,
  different embodiments and repeated evaluations of a task distinct.

Require an explicit connection to policy or value improvement under an RL objective.
A measured system constraint can qualify when the source explains its role in that
learning loop. A model-based agent qualifies when the evidence connects the resource
to policy learning or task performance. Pure pretraining, imitation, prediction quality,
generic cluster benchmarks and leaderboard scores alone fall outside the scope.

A domain-specific result can stand on its own. State what the authors evaluated.
Label any cross-domain proposal as an experiment in a guide.

## 2. Classify each finding

| Label | Minimum support | Limit on the claim |
|:---|:---|:---|
| `controlled` | A baseline, ablation or sweep with the varied quantity and evaluation identified | State what varied together. A matched per-run budget may still cost more across many runs. |
| `analysis` | An explicit derivation, proposition or model | Include the relevant assumptions. A result about one estimator applies to that estimator. |
| `systems` | A trace, measurement or diagnostic of a named stack with an RL consequence | Keep throughput, utilization, numerical agreement and policy quality distinct. |
| `field` | A first-party training or deployment observation with a metric and setting | Attribute it to the team, give denominators where available and flag selection effects. |

The labels describe how each result was obtained. A technical report can contain
a controlled experiment. A paper can report a field observation. Hypotheses belong in
guides with a proposed test.

## 3. Score a candidate before proposing it

Award one point for each criterion. The first three are mandatory. Require at least
**4/5** and include the score and evidence in the pull request.

1. **Relevance.** Names a scaled resource, cost or failure mechanism tied to one track.
2. **Verification.** A primary source supports the finding at a named figure, table,
   section, page or post heading. Verify the version, title, venue or team, year and links.
3. **Bounded conclusion.** Identifies the baseline or context, measured effect and
   important uncertainty. Distinguishes an observation from an explanation.
4. **Additional value.** Adds a missing constraint, replication, conflicting result or
   practical comparison to the current collection.
5. **Depth.** Gives enough detail to inspect the trade-off through a sweep, derivation,
   matched comparison, detailed trace or deployment breakdown.

Reject unsubstantiated speedups, release announcements, demos without a measurement
protocol, and results with no identifiable RL contribution. A social post can lead to a
source. Cite the underlying experiment. A missing resource breakdown stays unknown.

## 4. Record a source once

Use [sources.yaml](../data/sources.yaml) and the vocabularies in
[config.yaml](../data/config.yaml). Pick one primary section and use multiple claims
when the evidence differs. A source can appear on both reading routes.

| Field | Convention |
|:---|:---|
| `id`, `short_name`, `title` | Stable lowercase slug, short display label and original source title |
| `kind`, `venue`, `year` | `paper`, `report` or `blog` plus venue or issuing organization and publication year. Optional `venue_url` links to the official proceedings. |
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

Record recurring borderline exclusions in [rejected.yaml](../data/rejected.yaml).
Revisit a decision when a primary source changes, new evidence appears or the charter
changes. Move the record in a single PR and explain what changed.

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

Choose one primary layer per project.

- **Environment & Feedback Infrastructure** includes parallel robot environments,
  task execution and reusable scoring. For example, mjlab provides environment
  components on top of MuJoCo Warp. Verifiers brings task definitions and scoring
  into both training and evaluation.
- **Rollout & Training Infrastructure** includes vectorized sampling, distributed
  execution and trainers shared across simulators. RSL-RL qualifies because several
  simulation frameworks share its GPU training interface.

Keep algorithm implementations such as FastTD3 with their research sources. Exclude
standalone benchmarks, general physics engines and general compute libraries. A
benchmark suite can qualify through a reusable RL environment or execution interface.

Use one record with `name`, `url`, `layer`, `domain`, `focus`, `example`, `reference`
and a quoted `verified_at` date. Use the layer and domain keys from
[config.yaml](../data/config.yaml). The example label links to an HTTPS reference
or a quoted `#source-<id>` in the research catalog.
