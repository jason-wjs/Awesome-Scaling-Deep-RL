#!/usr/bin/env python3
"""Generate README.md from the checked-in catalog without network access."""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
README_PATH = ROOT / "README.md"


class CatalogLoader(yaml.SafeLoader):
    """Reject accidental key overwrites before rendering or validating."""

    def construct_mapping(self, node, deep=False):
        mapping = super().construct_mapping(node, deep)
        if len(mapping) != len(node.value):
            raise ValueError(f"Duplicate YAML key near {node.start_mark}")
        return mapping


def load_yaml(name: str) -> dict[str, Any]:
    with (DATA_DIR / name).open(encoding="utf-8") as f:
        data = yaml.load(f, Loader=CatalogLoader)
    if not isinstance(data, dict):
        raise TypeError(f"{name} must contain a YAML mapping.")
    return data


def anchor(heading: str) -> str:
    return re.sub(r"[^\w -]", "", heading.strip().lower()).replace(" ", "-")


def cell(value: str) -> str:
    return " ".join(value.split()).replace("|", "\\|")


KIND_LABELS = (
    ("paper", "paper", "papers"),
    ("report", "technical report", "technical reports"),
    ("blog", "engineering/research blog", "engineering/research blogs"),
    ("essay", "practitioner essay", "practitioner essays"),
    ("talk", "technical talk", "technical talks"),
)


def format_kind_summary(counts: Counter) -> str:
    parts = []
    for key, singular, plural in KIND_LABELS:
        count = counts.get(key, 0)
        if count:
            parts.append(f"{count} {singular if count == 1 else plural}")
    if len(parts) <= 1:
        return parts[0] if parts else "0 entries"
    return f"{', '.join(parts[:-1])} and {parts[-1]}"


def source_row(source: dict, config: dict) -> str:
    title = cell(source["title"])
    citation = f'<a id="source-{source["id"]}"></a>[**{title}**]({source["url"]})'
    kind = config["kinds"][source["kind"]]
    venue = f"{cell(source['venue'])} {source['year']}"
    if source.get("venue_url"):
        venue = f"[{venue}]({source['venue_url']})"
    info = [f"{kind} · {venue}"]
    for key, label in (("code", "Code"), ("project", "Project")):
        if source.get(key):
            info.append(f"[{label}]({source[key]})")
    domains = ", ".join(config["domains"][key] for key in source["domains"])
    tags = " ".join(f"`{tag}`" for tag in source["tags"])
    findings = []
    for claim in source["claims"]:
        track = config["tracks"][claim["track"]]["title"]
        findings.append(
            f"**{track}** · {claim['evidence'].capitalize()} · {cell(claim['locator'])}"
            f"<br>{cell(claim['finding'])}"
        )
    return f"| {citation}<br>{' · '.join(info)}<br>{domains}<br>{tags} | {'<br><br>'.join(findings)} |"


def render_readme() -> str:
    config = load_yaml("config.yaml")
    sources = load_yaml("sources.yaml")["sources"]
    roadmap = load_yaml("roadmap.yaml")
    infrastructure = load_yaml("infrastructure.yaml")["infrastructure"]
    by_id = {s["id"]: s for s in sources}
    kinds = Counter(s["kind"] for s in sources)
    counts = Counter(s["section"] for s in sources)
    repo = config["repo"]
    repo_url = f"https://github.com/{repo['owner']}/{repo['slug']}"

    def links(ids: list[str]) -> str:
        return " · ".join(f"[{cell(by_id[key]['short_name'])}](#source-{key})" for key in ids)

    lines = [
        "<!-- Generated from data/*.yaml by scripts/render_readme.py. -->",
        "",
        f"# {repo['name']}",
        "",
        "[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
        f"[![Validate]({repo_url}/actions/workflows/validate.yml/badge.svg)]({repo_url}/actions/workflows/validate.yml)",
        f"[![Sources](https://img.shields.io/badge/Sources-{len(sources)}-blue.svg)](#browse-by-topic)",
        f"[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)]({repo_url}/pulls)",
        "",
        f"**{repo['tagline']}**",
        "",
        (
            f"Explore {format_kind_summary(kinds)} on scaling reinforcement learning "
            "across games, control, robotics and language agents."
        ),
        "",
        repo["scope"],
        "",
        "| Start here | What to measure |",
        "|:---|:---|",
    ]
    for track in config["tracks"].values():
        title = track["title"]
        lines.append(
            f"| [**{title}**](#{anchor(title)})<br>{cell(track['question'])} | {cell(track['measure'])} |"
        )

    lines += [
        "",
        (
            "[Reading guides](#reading-guides) · [Diagnostics](#diagnostics) · "
            f"[RL Infrastructure ({len(infrastructure)})](#rl-infrastructure) · [Curation](docs/curation-rubric.md) · "
            "[Contribute](#contributing)"
        ),
        "",
        "## Browse by topic",
        "",
        "| Topic | Question | Sources |",
        "|:---|:---|---:|",
    ]
    for section in config["sections"]:
        title = section["title"]
        lines.append(
            f"| [{title}](#{anchor(title)}) | {cell(section['description'])} | {counts[section['id']]} |"
        )
    lines += ["", "### What's new", ""]
    for entry in config["whats_new"]:
        lines.append(f"- **{entry['date']}** — {entry['summary'].strip()}")
    lines += ["", "[Full changelog](docs/changelog.md)", "", "## Reading guides", ""]
    for topic in config["topics"]:
        lines.append(f"- [**{topic['title']}**]({topic['path']}) — {topic['summary']}")

    for key, track in config["tracks"].items():
        lines += [
            "",
            f"### {track['title']}",
            "",
            "| Question | First check | Read the evidence |",
            "|:---|:---|:---|",
        ]
        for route in roadmap["reading_roadmap"]:
            if route["track"] == key:
                lines.append(
                    f"| **{cell(route['question'])}** | {cell(route['guidance'])} | {links(route['sources'])} |"
                )
    lines += [
        "",
        "## Diagnostics",
        "",
        "<details>",
        "<summary>Find a bottleneck by symptom</summary>",
        "",
        "| Bottleneck | Symptom | Experiment to try | Sources |",
        "|:---|:---|:---|:---|",
    ]
    for item in roadmap["mechanism_matrix"]:
        lines.append(
            f"| {cell(item['bottleneck'])} | {cell(item['symptom'])} | {cell(item['remedy'])} | {links(item['sources'])} |"
        )
    lines += [
        "",
        "</details>",
        "",
        "## How to read the evidence",
        "",
        (
            "Each finding names its setting and points to a passage, table or figure in the linked source. "
            "A single report can support several kinds of evidence."
        ),
        "",
    ]
    for label, description in config["evidence"].items():
        lines.append(f"- **{label.capitalize()}** — {description}")
    lines += [
        "",
        (
            "Open questions and proposed experiments appear in the guides. "
            "[See the inclusion rules](docs/curation-rubric.md)."
        ),
        "",
    ]
    for section in config["sections"]:
        lines += [f"## {section['title']}", ""]
        if section["id"] == "infrastructure":
            lines += [
                "For reusable systems and examples, see [RL Infrastructure](#rl-infrastructure).",
                "",
            ]
        groups = section.get("groups", {None: None})
        if len(groups) > 1:
            lines += [" · ".join(f"[{g}](#{anchor(g)})" for g in groups.values()), ""]
        for key, label in groups.items():
            if label:
                lines += [f"### {label}", ""]
            lines += ["| Source and setting | Finding and evidence |", "|:---|:---|"]
            entries = [s for s in sources if s["section"] == section["id"] and s.get("group") == key]
            for source in sorted(entries, key=lambda s: (-s["year"], s["title"].casefold())):
                lines.append(source_row(source, config))
            lines.append("")
        lines += ["[Back to topics](#browse-by-topic)", ""]

    lines += [
        "## RL Infrastructure",
        "",
        (
            "These projects let teams reuse environments, feedback and training systems across tasks. "
            "For measured effects on learning, see [systems research](#rl-infrastructure-and-systems). "
            "Algorithm implementations appear alongside their papers."
        ),
    ]
    for layer, title in config["infra_layers"].items():
        lines += [
            "",
            f"### {title}",
            "",
            "| Project | Domain | Scaling focus | Example |",
            "|:---|:---|:---|:---|",
        ]
        for project in infrastructure:
            if project["layer"] != layer:
                continue
            name = f"[**{cell(project['name'])}**]({project['url']})"
            domain = config["infra_domains"][project["domain"]]
            example = f"[{cell(project['example'])}]({project['reference']})"
            lines.append(f"| {name} | {cell(domain)} | {cell(project['focus'])} | {example} |")
    lines += ["", "<details>", "<summary>Tag glossary</summary>", "", "| Tag | Meaning |", "|:---|:---|"]
    for tag, desc in config["tags"].items():
        lines.append(f"| `{tag}` | {cell(desc)} |")
    lines += ["", "</details>", "", "## Related lists", ""]
    for rel in config["related_lists"]:
        lines.append(f"- [{rel['name']}]({rel['url']}) — {rel['focus']}")
    lines += [
        "",
        "## Contributing",
        "",
        (
            "For a [research finding](docs/curation-rubric.md), edit [the source registry](data/sources.yaml) "
            "and relevant [reading routes](data/roadmap.yaml). For [RL infrastructure](docs/curation-rubric.md#rl-infrastructure), "
            "add a reusable system and a concrete example to [the infrastructure list](data/infrastructure.yaml). "
            "The [configuration](data/config.yaml) defines sections and tags."
        ),
        "",
        "From the repository root, use Python 3.11+ and PyYAML.",
        "",
        "```bash",
        "python3 -m pip install pyyaml",
        "python3 scripts/render_readme.py",
        "python3 scripts/validate.py",
        "python3 -m unittest discover -s tests",
        "```",
        "",
        (
            "A [biweekly review](docs/maintenance-sop.md) proposes updates through a single pull request. "
            "A human reviews every merge."
        ),
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check README without writing.")
    args = parser.parse_args()
    rendered = render_readme()
    if args.check:
        if not README_PATH.exists() or README_PATH.read_text(encoding="utf-8") != rendered:
            print("README.md is stale. Run python3 scripts/render_readme.py", file=sys.stderr)
            return 1
        print("README.md matches the catalog.")
    else:
        README_PATH.write_text(rendered, encoding="utf-8")
        print(f"Rendered {README_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
