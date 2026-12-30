# Biweekly Scheduled Maintenance SOP

This document defines the exact workflow executed by the biweekly scheduled maintenance agent
for `Awesome-Scaling-Deep-RL`.

**Golden Rule:** Never push directly to `main`. Always deliver changes through a single clean,
evidence-backed Pull Request for human review.

---

## Step 0: Sync Workspace & Check Existing Maintenance PR

1. Work in `/home/wujs/Projects/Awesome-Scaling-Deep-RL`.
2. Fetch latest origin and inspect open PRs (`gh pr list --state open`):
   - If an open scheduled maintenance PR (`chore/scheduled-update-*`) already exists from a
     previous cycle, **check out and update that existing branch/PR** instead of opening duplicate PRs.
   - Otherwise, branch off `origin/main` as `chore/scheduled-update-YYYY-MM-DD`.
3. Read `docs/curation-rubric.md`, `data/config.yaml`, `data/papers.yaml`, and `data/rejected.yaml`.

---

## Step 1: Metadata Backfill (Existing Entries)

Inspect existing entries in `data/papers.yaml` where `venue == "arXiv"` or `code == null`:

1. Check OpenReview, PMLR/ICML/ICLR/NeurIPS/CoRL/RLC proceedings, Semantic Scholar, and author
   pages for newly published conference venues.
2. Check arXiv abstracts and author GitHub accounts for newly released **official** code or
   project pages.
3. Update `venue`, `year` (if proceedings year changed), `code`, `project`, and `verified_at`.
4. Run `python3 scripts/validate.py --check-links` to detect any broken URLs and repair or flag them.

---

## Step 2: Incremental Discovery & Strict Screening

Search primary sources covering the period since the last `whats_new` date (plus missed gems):

- **Sources:** arXiv (`cs.LG`, `cs.AI`, `cs.RO`), recent conference proceedings (ICLR, ICML,
  NeurIPS, CoRL, RLC, RSS), OpenReview, and official lab releases.
- **Query themes:**
  - Deep RL scaling laws, compute-optimal RL, UTD/replay ratio scaling
  - Massively parallel on-policy/off-policy RL, PPO batch/env scaling, GPU simulation RL
  - Network depth/width/sparsity/MoE/Transformer scaling under RL objectives
  - Plasticity loss, dormant neurons, churn, normalization, horizon scaling
  - Transferable LLM-RL scaling laws, async staleness, entropy collapse, policy-gradient optimization
- **Deduplication:** Skip any paper already in `data/papers.yaml` OR `data/rejected.yaml`
  (match by `arxiv_id` and normalized title).
- **Deep Verification:** For each shortlisted candidate:
  1. Read the primary source (abstract + key scaling experiments/tables/conclusions).
  2. Score strictly against `docs/curation-rubric.md` (require ≥ 4/5).
  3. Add accepted papers to `data/papers.yaml` with `added_at` and `verified_at` set to today,
     and concise verification evidence in `notes`.
  4. Add prominent rejected borderline candidates to `data/rejected.yaml` with a valid `reason_code`.
- **Volume guardrail:** Expect typically **0–6 new papers per biweekly cycle**. Zero new papers
  is completely fine if nothing meets the 4/5 bar.

---

## Step 3: Knowledge-Base Sync (Roadmap, Codebases, Topics, Changelog)

Only when warranted by new additions:

- Update `data/codebases.yaml` if a major reusable scaling library or benchmark suite emerged.
- Update `data/roadmap.yaml` if a new paper clearly becomes a canonical entry point for a roadmap
  question or mechanism-matrix row.
- Update `docs/topics/*.md` if a new finding materially changes a cross-paper comparison or playbook.
- Prepend a concise bullet to `whats_new` in `data/config.yaml` (keep the top 3–4 recent updates in
  `README.md`) and append the detailed entry to `docs/changelog.md`.

---

## Step 4: Render, Validate & Open/Update PR

1. Run:
   ```bash
   python3 scripts/render_readme.py
   python3 scripts/validate.py --check-links
   ```
2. If there are **no substantive changes** (no new papers, no venue/code backfills, no dead-link
   fixes), exit cleanly without creating an empty PR.
3. Otherwise commit changes with a clear message, push the branch, and open (or update) a Pull
   Request with the standard review template:
   - **Added Papers:** Table/bullets with section, rubric score, primary-source URL, and why it
     satisfies the scope boundary.
   - **Metadata Backfills & Link Fixes:** List of upgraded venues, newly linked official repos, or
     repaired URLs.
   - **Evaluated & Rejected Candidates:** Brief list of notable papers reviewed and skipped (plus
     those logged in `data/rejected.yaml`) so the reviewer can spot any false negatives.
   - **Knowledge-Base / Topic Sync Notes:** Any updates or suggested follow-ups for `roadmap.yaml`,
     `codebases.yaml`, or `docs/topics/`.
   - **Validation Output:** Exact result of `scripts/validate.py --check-links`.
