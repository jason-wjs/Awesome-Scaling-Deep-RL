#!/usr/bin/env python3
"""Generate README.md from the checked-in catalog without network access."""

from __future__ import annotations

import argparse
import re
import sys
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


DIAGNOSTICS_PATH = ROOT / "docs" / "diagnostics.md"
BANNER = "<!-- Generated from data/*.yaml by scripts/render_readme.py. -->"


def source_entry(source: dict) -> str:
    """Keep the short name visible and retain the full title on the link."""
    title = source["title"].replace('"', "&quot;")
    citation = (
        f'<a id="source-{source["id"]}"></a>**[{source["short_name"]}]({source["url"]} "{title}")**'
    )
    venue = f"{source['venue']} {source['year']}"
    if source.get("venue_url"):
        venue = f"[{venue}]({source['venue_url']})"
    refs = [citation, venue]
    for key, label in (("code", "Code"), ("project", "Project")):
        if source.get(key):
            refs.append(f"[{label}]({source[key]})")

    findings = [f"{' '.join(c['finding'].split())} *({c['locator']})*" for c in source["claims"]]
    heading = "- " + " · ".join(refs)
    if len(findings) == 1:
        return f"{heading} — {findings[0]}"
    return heading + "".join(f"\n  - {finding}" for finding in findings)


def project_list(config: dict, infrastructure: list[dict]) -> list[str]:
    lines = ["### Frameworks & Infrastructure", ""]
    for layer, title in config["infra_layers"].items():
        lines += [f"#### {title}", ""]
        for project in infrastructure:
            if project["layer"] == layer:
                name = f"**[{project['name']}]({project['url']})**"
                example = f"[{project['example']}]({project['reference']})"
                lines.append(f"- {name} — {project['focus']} {example}")
        lines.append("")
    return lines


def render_readme() -> str:
    config = load_yaml("config.yaml")
    sources = load_yaml("sources.yaml")["sources"]
    repo = config["repo"]
    chapters = {f"{i}. {section['title']}": section for i, section in enumerate(config["sections"], 1)}
    lines = [
        BANNER,
        "",
        f"# {repo['name']}",
        "",
        f"**{repo['tagline']}**",
        "",
        repo["scope"],
        "",
        "## Contents",
        "",
    ]
    for title in [*chapters, "Related Lists", "Contributing"]:
        lines.append(f"- [{title}](#{anchor(title)})")
    lines.append("")

    for title, section in chapters.items():
        key = section["id"]
        lines += [f"## {title}", "", section["description"], ""]
        if key == "why":
            lines += ["### Perspectives", ""]
            for item in config["perspectives"]:
                lines.append(
                    f"- **[{item['title']}]({item['url']})** · {item['author']}, {item['year']} — {item['takeaway']}"
                )
            lines += ["", "### Open questions", ""]
            lines.extend(f"- {question}" for question in section["questions"])
            lines.append("")

        for group, label in section.get("groups", {}).items():
            lines += [f"### {label}", ""]
            if note := section.get("notes", {}).get(group):
                lines += [note, ""]
            for source in sources:
                if source["section"] == key and source["group"] == group:
                    lines.append(source_entry(source))
            lines.append("")

        if key == "infrastructure":
            lines.extend(project_list(config, load_yaml("infrastructure.yaml")["infrastructure"]))
        for guide in config["topics"]:
            if guide["section"] == key:
                lines += [f"*Further reading · [{guide['title']}]({guide['path']})*", ""]
        if key == "optimization":
            lines += ["[Find a training bottleneck by symptom](docs/diagnostics.md)", ""]

    lines += ["## Related Lists", ""]
    for rel in config["related_lists"]:
        lines.append(f"- [{rel['name']}]({rel['url']}) — {rel['focus']}")
    lines += [
        "",
        "## Contributing",
        "",
        (
            "To suggest a resource, follow the [selection criteria](docs/curation-rubric.md) "
            "and explain what it adds to its chapter. "
            "See the [maintenance guide](docs/maintenance-sop.md) for editing and validation."
        ),
        "",
    ]
    return "\n".join(lines)


def render_diagnostics() -> str:
    config = load_yaml("config.yaml")
    roadmap = load_yaml("roadmap.yaml")
    names = {s["id"]: s["short_name"] for s in load_yaml("sources.yaml")["sources"]}

    def links(ids):
        return " · ".join(f"[{cell(names[key])}](../README.md#source-{key})" for key in ids)

    lines = [
        BANNER,
        "",
        "# RL scaling diagnostics",
        "",
        (
            "Start with a symptom, then choose a comparison below. "
            "Each source links back to the [reading list](../README.md#contents)."
        ),
        "",
        "| Bottleneck | Symptom | Experiment to try | Sources |",
        "|:---|:---|:---|:---|",
    ]
    for item in roadmap["mechanism_matrix"]:
        lines.append(
            f"| {cell(item['bottleneck'])} | {cell(item['symptom'])} | "
            f"{cell(item['remedy'])} | {links(item['sources'])} |"
        )
    for key, track in config["tracks"].items():
        lines += [
            "",
            f"## {track['title']}",
            "",
            track["question"],
            "",
            track["measure"],
            "",
            "| Question | First check | Read the evidence |",
            "|:---|:---|:---|",
        ]
        for route in roadmap["reading_roadmap"]:
            if route["track"] == key:
                lines.append(
                    f"| **{cell(route['question'])}** | {cell(route['guidance'])} | {links(route['sources'])} |"
                )
    return "\n".join(lines) + "\n"


def generated_pages() -> dict[Path, str]:
    return {README_PATH: render_readme(), DIAGNOSTICS_PATH: render_diagnostics()}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check generated pages without writing.")
    args = parser.parse_args()
    for path, rendered in generated_pages().items():
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != rendered:
                print(f"{path.name} is stale. Run python3 scripts/render_readme.py", file=sys.stderr)
                return 1
            print(f"{path.name} matches the catalog.")
        else:
            path.write_text(rendered, encoding="utf-8")
            print(f"Rendered {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
