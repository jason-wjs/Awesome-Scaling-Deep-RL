#!/usr/bin/env python3
"""Deterministically render README.md from data/*.yaml.

Usage:
    python3 scripts/render_readme.py           # Write README.md
    python3 scripts/render_readme.py --check   # Exit 1 if README.md is out of date
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
README_PATH = ROOT / "README.md"


def load_yaml(name: str) -> dict[str, Any]:
    path = DATA_DIR / name
    with path.open("r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    if not isinstance(data, dict):
        raise ValueError(f"{path} must contain a YAML mapping at top level.")
    return data


def slugify_anchor(heading: str) -> str:
    """Match GitHub Flavored Markdown heading anchor generation."""
    anchor = heading.strip().lower()
    anchor = re.sub(r"[^\w\s-]", "", anchor)
    anchor = anchor.replace(" ", "-")
    return anchor


def arxiv_sort_key(arxiv_id: str | None) -> int:
    """Return numeric YYMM.NNNNN order key for tie-breaking within a year."""
    if not arxiv_id:
        return 0
    m = re.match(r"^(\d{4})\.(\d{4,5})$", str(arxiv_id).strip())
    if not m:
        return 0
    return int(m.group(1)) * 100000 + int(m.group(2))


def infer_stars_repo(code_url: str | None, explicit_stars_repo: Any) -> str | None:
    if explicit_stars_repo is False:
        return None
    if isinstance(explicit_stars_repo, str) and explicit_stars_repo.strip():
        return explicit_stars_repo.strip()
    if not code_url:
        return None
    m = re.match(r"^https://github\.com/([^/]+/[^/]+)/?$", code_url.strip())
    if m:
        return m.group(1)
    return None


def escape_pipe(text: str) -> str:
    return text.replace("|", "\\|").strip()


def format_paper_row(paper: dict[str, Any]) -> str:
    title = escape_pipe(paper["title"])
    url = paper["url"].strip()
    venue = escape_pipe(str(paper["venue"]))
    year = str(paper["year"])
    code_url = paper.get("code")
    project_url = paper.get("project")
    stars_repo = infer_stars_repo(code_url, paper.get("stars_repo"))

    if stars_repo:
        star_badge = (
            f"![Star](https://img.shields.io/github/stars/{stars_repo}.svg"
            f"?style=social&label=Star) <br>"
        )
    else:
        star_badge = "<br>"

    title_cell = f"{star_badge}[**{title}**]({url}) <br>"
    tags_str = " ".join(f"`[{t}]`" for t in paper["tags"])
    finding = escape_pipe(paper["finding"])
    axis_finding = f"{tags_str} {finding}"

    code_cell = f"[GitHub]({code_url})" if code_url else "-"
    project_cell = f"[Project]({project_url})" if project_url else "-"

    return f"| {title_cell} | {venue} | {year} | {axis_finding} | {code_cell} | {project_cell} |"


def short_paper_link(paper: dict[str, Any]) -> str:
    short = paper.get("short_name") or paper["title"]
    return f"[{escape_pipe(short)} ({paper['year']})]({paper['url']})"


def render_readme() -> str:
    config = load_yaml("config.yaml")
    papers_data = load_yaml("papers.yaml")
    roadmap_data = load_yaml("roadmap.yaml")
    codebases_data = load_yaml("codebases.yaml")

    papers: list[dict[str, Any]] = papers_data["papers"]
    papers_by_id: dict[str, dict[str, Any]] = {p["id"]: p for p in papers}
    sections: list[dict[str, Any]] = config["sections"]
    repo = config["repo"]
    repo_url = f"https://github.com/{repo['owner']}/{repo['slug']}"

    lines: list[str] = [
        "<!-- AUTO-GENERATED FILE: Do not edit README.md directly. -->",
        "<!-- Edit data/*.yaml and run `python3 scripts/render_readme.py`. -->",
        "",
        f"# {repo['name']}",
        "",
        f"[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)]({repo_url}/graphs/commit-activity)",
        "[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
        f"[![Papers](https://img.shields.io/badge/Papers-{len(papers)}-blue.svg)](#table-of-contents)",
        f"[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat)]({repo_url}/pulls)",
        "",
        repo["tagline"].strip(),
        "",
        "> **Maintenance model:** This repository is maintained as a structured knowledge base (`data/*.yaml` -> `README.md`) via biweekly agent-assisted discovery, metadata backfill, and human-reviewed Pull Requests. See [Curation Rubric](docs/curation-rubric.md) and [Maintenance SOP](docs/maintenance-sop.md).",
        "",
        "## Core Questions",
        "",
    ]
    for q in config["core_questions"]:
        lines.append(f"- {q.strip()}")

    lines.extend([
        "",
        "## Scope",
        "",
        "### In Scope",
        "",
    ])
    for item in config["scope"]["in_scope"]:
        lines.append(f"- {item.strip()}")

    lines.extend([
        "",
        "### Out of Scope",
        "",
    ])
    for item in config["scope"]["out_of_scope"]:
        lines.append(f"- {item.strip()}")

    lines.extend([
        "",
        "## What's New",
        "",
    ])
    for entry in config["whats_new"]:
        lines.append(f"- **{entry['date']}** — {entry['summary'].strip()}")
    lines.append("- Full update history: [Changelog](docs/changelog.md)")

    # Table of Contents
    lines.extend([
        "",
        "## Table of Contents",
        "",
        "- [Core Questions](#core-questions)",
        "- [Scope](#scope)",
        "- [What's New](#whats-new)",
        "- [Problem-Driven Reading Roadmap](#problem-driven-reading-roadmap)",
        "- [Why RL Scaling Is Hard (Mechanism Matrix)](#why-rl-scaling-is-hard-mechanism-matrix)",
        "- [Deep-Dive Topic Guides](#deep-dive-topic-guides)",
    ])
    for sec in sections:
        sec_count = sum(1 for p in papers if p["section"] == sec["id"])
        anchor = slugify_anchor(sec["title"])
        lines.append(f"- [{sec['title']}](#{anchor}) ({sec_count})")
    lines.extend([
        "- [Open-Source Baselines & Benchmarks](#open-source-baselines--benchmarks)",
        "- [Tag Legend](#tag-legend)",
        "- [Related Awesome Lists](#related-awesome-lists)",
        "- [Contributing & Maintenance](#contributing--maintenance)",
    ])

    # Problem-Driven Reading Roadmap
    lines.extend([
        "",
        "## Problem-Driven Reading Roadmap",
        "",
        "Start from the research or engineering question you are facing:",
        "",
        "| Question | Where to Start | Key Papers |",
        "|:---------|:---------------|:-----------|",
    ])
    for item in roadmap_data["reading_roadmap"]:
        q = escape_pipe(item["question"])
        g = escape_pipe(item["guidance"])
        p_links = ", ".join(short_paper_link(papers_by_id[pid]) for pid in item["papers"])
        lines.append(f"| **{q}** | {g} | {p_links} |")

    # Why RL Scaling Is Hard (Mechanism Matrix)
    lines.extend([
        "",
        "## Why RL Scaling Is Hard (Mechanism Matrix)",
        "",
        "Scaling deep RL differs fundamentally from supervised scaling: agents collect their own non-stationary data, targets are bootstrapped, and value or exploration errors compound across updates.",
        "",
        "| Scaling Bottleneck | Observable Symptom | Verified Remedies | Representative Papers |",
        "|:-------------------|:-------------------|:------------------|:----------------------|",
    ])
    for row in roadmap_data["mechanism_matrix"]:
        b = escape_pipe(row["bottleneck"])
        s = escape_pipe(row["symptom"])
        r = escape_pipe(row["remedy"])
        p_links = ", ".join(short_paper_link(papers_by_id[pid]) for pid in row["papers"])
        lines.append(f"| **{b}** | {s} | {r} | {p_links} |")

    # Deep-Dive Topic Guides
    lines.extend([
        "",
        "## Deep-Dive Topic Guides",
        "",
        "Cross-paper syntheses and practitioner playbooks live under [`docs/topics/`](docs/topics/):",
        "",
    ])
    for topic in config["topics"]:
        lines.append(f"- [**{topic['title']}**]({topic['path']}) — {topic['summary'].strip()}")

    # Paper Sections
    for sec in sections:
        sec_papers = [p for p in papers if p["section"] == sec["id"]]
        sec_papers.sort(
            key=lambda p: (
                -int(p["year"]),
                -arxiv_sort_key(p.get("arxiv_id")),
                p["title"].lower(),
            )
        )
        lines.extend([
            "",
            f"## {sec['title']}",
            "",
            sec["description"].strip(),
            "",
            "| Title | Venue | Year | Axis / Finding | Code | Project |",
            "|:------|:-----:|:----:|:---------------|:----:|:-------:|",
        ])
        for paper in sec_papers:
            lines.append(format_paper_row(paper))

    # Open-Source Baselines & Benchmarks
    lines.extend([
        "",
        "## Open-Source Baselines & Benchmarks",
        "",
        "Verified repositories useful for reproducing scaling laws, stress-testing network/UTD scaling, or running massively parallel RL experiments:",
        "",
        "| Library / Suite | Focus / Paradigm | Description |",
        "|:----------------|:-----------------|:------------|",
    ])
    for cb in codebases_data["codebases"]:
        stars_repo = cb.get("stars_repo")
        badge = (
            f"![Star](https://img.shields.io/github/stars/{stars_repo}.svg?style=social&label=Star) <br>"
            if stars_repo
            else ""
        )
        name_cell = f"{badge}[**{escape_pipe(cb['name'])}**]({cb['url']})"
        paradigm = escape_pipe(cb["paradigm"])
        desc = escape_pipe(cb["description"])
        lines.append(f"| {name_cell} | {paradigm} | {desc} |")

    # Tag Legend
    lines.extend([
        "",
        "## Tag Legend",
        "",
        "<details>",
        "<summary>Click to expand tag taxonomy used in <code>Axis / Finding</code></summary>",
        "",
        "| Tag | Meaning |",
        "|:----|:--------|",
    ])
    for tag, desc in config["tags"].items():
        lines.append(f"| `[{tag}]` | {escape_pipe(desc)} |")
    lines.extend([
        "",
        "</details>",
    ])

    # Related Awesome Lists
    lines.extend([
        "",
        "## Related Awesome Lists",
        "",
        "Looking for adjacent topics intentionally kept out of scope here?",
        "",
    ])
    for rel in config["related_lists"]:
        lines.append(f"- [**{rel['name']}**]({rel['url']}) — {rel['focus'].strip()}")

    # Contributing & Maintenance
    lines.extend([
        "",
        "## Contributing & Maintenance",
        "",
        "We prioritize **signal-to-noise ratio over raw volume**. Before opening a Pull Request:",
        "",
        "1. Review the inclusion boundary and 5-point rubric in [docs/curation-rubric.md](docs/curation-rubric.md).",
        "2. Edit the canonical YAML files under `data/` (`data/papers.yaml`, `data/codebases.yaml`, `data/roadmap.yaml`) rather than editing `README.md` directly.",
        "3. Regenerate `README.md` and validate locally:",
        "",
        "```bash",
        "python3 scripts/render_readme.py",
        "python3 scripts/validate.py",
        "```",
        "",
        "For details on the biweekly scheduled maintenance workflow, see [docs/maintenance-sop.md](docs/maintenance-sop.md).",
        "",
    ])

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Render README.md from data/*.yaml.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Check whether README.md is up to date without modifying it.",
    )
    args = parser.parse_args()

    rendered = render_readme()
    if args.check:
        if not README_PATH.exists():
            print("ERROR: README.md does not exist.", file=sys.stderr)
            return 1
        current = README_PATH.read_text(encoding="utf-8")
        if current != rendered:
            print(
                "ERROR: README.md is out of sync with data/*.yaml. "
                "Run `python3 scripts/render_readme.py`.",
                file=sys.stderr,
            )
            return 1
        print("OK: README.md is in sync with data/*.yaml.")
        return 0

    README_PATH.write_text(rendered, encoding="utf-8")
    print(f"Rendered {README_PATH} successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
