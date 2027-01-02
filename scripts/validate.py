#!/usr/bin/env python3
"""Validate the catalog, generated README, documentation and optional external links."""

from __future__ import annotations

import argparse
import concurrent.futures
import re
import sys
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

import yaml
from render_readme import ROOT, anchor, generated_pages, load_yaml

SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
ARXIV = re.compile(r"\d{4}\.\d{4,5}")
REASONS = {
    "out-of-scope-imitation",
    "out-of-scope-llm-benchmark",
    "out-of-scope-world-model",
    "engineering-only",
    "insufficient-scaling-evidence",
    "incremental-or-redundant",
    "promotional-only",
    "duplicate",
}


def nonempty(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


def valid_url(value) -> bool:
    if not nonempty(value) or re.search(r"[\s<>|]", value):
        return False
    try:
        parts = urlsplit(value)
        return (
            parts.scheme == "https"
            and bool(parts.hostname)
            and parts.username is None
            and parts.port in (None, 443)
        )
    except ValueError:
        return False


def identity(url: str) -> str:
    """Ignore fragments and tracking parameters, preserving identity queries like OpenReview IDs."""
    parts = urlsplit(url)
    query = "&".join(p for p in parts.query.split("&") if not p.startswith("utm_"))
    return parts.netloc.lower() + parts.path.rstrip("/") + ("?" + query if query else "")


def validate_catalog(config, sources, roadmap, infrastructure, rejected) -> list[str]:
    errors = []

    def check(condition, message):
        if not condition:
            errors.append(message)

    def strings(item, keys, ctx):
        for key in keys:
            check(nonempty(item.get(key)), f"{ctx}: missing or empty {key}")

    def choices(item, key, allowed, ctx, maximum=None):
        values = item.get(key)
        if not isinstance(values, list) or not values or not all(map(nonempty, values)):
            errors.append(f"{ctx}: {key} must be a non-empty list of strings")
            return []
        check(len(set(values)) == len(values), f"{ctx}: duplicate {key}")
        if maximum:
            check(2 <= len(values) <= maximum, f"{ctx}: expected 2–{maximum} {key}")
        for value in values:
            check(value in allowed, f"{ctx}: unknown {key} value {value!r}")
        return values

    def check_date(item, key, ctx):
        value = item.get(key)
        try:
            if date.fromisoformat(value).isoformat() != value:
                raise ValueError
        except (TypeError, ValueError):
            errors.append(f"{ctx}: invalid {key}, expected a quoted YYYY-MM-DD")

    strings(config["repo"], ["name", "owner", "slug", "tagline", "scope"], "repo")
    tracks = config["tracks"]
    check(set(tracks) == {"performance", "acquisition"}, "Both scaling tracks are required")
    check(
        set(config["kinds"]) == {"paper", "report", "blog", "essay", "talk"},
        "Unknown or missing source kinds",
    )
    check(
        set(config["evidence"]) == {"systems", "field", "controlled", "analysis", "practice"},
        "Unknown or missing evidence categories",
    )
    budget = config.get("catalog_budget")
    if isinstance(budget, dict):
        for low_key, high_key in (
            ("sources_target_min", "sources_review_ceiling"),
            ("infrastructure_target_min", "infrastructure_review_ceiling"),
            ("guides_target_min", "guides_review_ceiling"),
        ):
            low, high = budget.get(low_key), budget.get(high_key)
            check(
                type(low) is int and type(high) is int and 0 < low <= high,
                f"Invalid catalog_budget bounds for {low_key}/{high_key}",
            )
    else:
        errors.append("Missing catalog_budget configuration")
    for key, item in tracks.items():
        strings(item, ["title", "question", "measure"], key)
    check(
        set(config["infra_layers"]) == {"environment", "training"},
        "Expected both RL infrastructure layers",
    )
    for key in ("domains", "kinds", "evidence", "tags", "infra_layers", "infra_domains"):
        for slug, description in config[key].items():
            check(SLUG.fullmatch(slug) and nonempty(description), f"Invalid {key} definition: {slug}")
    sections = {}
    for item in config["sections"]:
        key = item["id"]
        check(SLUG.fullmatch(key) and key not in sections, f"Duplicate or invalid section: {key}")
        strings(item, ["title", "description"], key)
        groups = item.get("groups", {})
        sections[key] = groups
        if key == "why":
            check(not groups, "Opening perspectives must stay separate from evidence groups")
            questions = item.get("questions")
            check(
                isinstance(questions, list) and questions and all(map(nonempty, questions)),
                "Missing opening questions",
            )
        else:
            check(bool(groups), f"{key}: missing groups")
        for group, title in groups.items():
            check(SLUG.fullmatch(group) and nonempty(title), f"{key}: invalid group {group}")
        for group, note in item.get("notes", {}).items():
            check(group in groups and nonempty(note), f"{key}: invalid group note {group}")
    check(
        list(sections)
        == [
            "why",
            "laws",
            "optimization",
            "experience",
            "feedback",
            "infrastructure",
            "post-training",
            "cases",
        ],
        "Unexpected chapter order",
    )
    check(bool(config["topics"]), "At least one reading guide is required")
    for item in config["topics"]:
        strings(item, ["title", "path", "section"], "topics")
        check(item.get("section") in sections, f"Unknown guide section: {item.get('section')}")
        check((ROOT / item["path"]).is_file(), f"Missing topic: {item['path']}")
    for item in config["related_lists"]:
        strings(item, ["name", "focus"], "related_lists")
        check(valid_url(item.get("url")), f"Invalid related list URL: {item.get('url')}")

    if not isinstance(sources, list) or not sources:
        return errors + ["Expected a non-empty sources list"]
    if not isinstance(rejected, list):
        return errors + ["Expected a rejected list"]
    seen = {}

    def unique(field, value, ctx):
        key = (field, value)
        if key in seen:
            errors.append(f"{ctx}: duplicate {field} with {seen[key]}")
        seen[key] = ctx

    def source_identity(item, ctx):
        strings(item, ["title", "url"], ctx)
        if nonempty(item.get("title")):
            unique("title", re.sub(r"[\W_]+", "", item["title"].casefold()), ctx)
        url = item.get("url")
        aid = item.get("arxiv_id")
        if valid_url(url):
            unique("URL", identity(url), ctx)
            parts = urlsplit(url)
            if parts.hostname in {"arxiv.org", "www.arxiv.org"}:
                match = re.fullmatch(
                    r"/(?:abs|pdf|html)/(\d{4}\.\d{4,5})(?:v\d+)?(?:\.pdf)?/?", parts.path
                )
                check(match and match[1] == aid, f"{ctx}: arxiv_id must match the URL")
        else:
            errors.append(f"{ctx}: invalid URL {url!r}")
        if aid is not None:
            check(nonempty(aid) and ARXIV.fullmatch(aid), f"{ctx}: invalid arxiv_id")
            unique("arxiv_id", aid, ctx)

    perspectives = config["perspectives"]
    check(bool(perspectives), "Missing opening perspectives")
    for index, item in enumerate(perspectives):
        ctx = f"perspectives[{index}]"
        source_identity(item, ctx)
        strings(item, ["author", "takeaway", "locator"], ctx)
        year = item.get("year")
        check(type(year) is int and 1900 <= year <= date.today().year + 1, f"{ctx}: invalid year")
        check("claims" not in item, f"{ctx}: put measured claims in sources.yaml")

    source_tracks = {}
    used_groups = set()
    for index, item in enumerate(sources):
        if not isinstance(item, dict):
            errors.append(f"sources[{index}]: expected a record")
            continue
        key = item.get("id", "")
        ctx = f"sources[{index}] ({key})"
        check(nonempty(key) and SLUG.fullmatch(key), f"{ctx}: invalid id")
        unique("id", key, ctx)
        source_identity(item, ctx)
        strings(item, ["short_name", "venue"], ctx)
        check(item.get("kind") in config["kinds"], f"{ctx}: invalid kind")
        year = item.get("year")
        check(type(year) is int and 1900 <= year <= date.today().year + 1, f"{ctx}: invalid year")
        section, group = item.get("section"), item.get("group")
        check(group in sections.get(section, {}), f"{ctx}: unknown section/group {section}/{group}")
        used_groups.add((section, group))
        choices(item, "domains", config["domains"], ctx)
        choices(item, "tags", config["tags"], ctx, 6)
        for attr in ("code", "project", "venue_url"):
            if item.get(attr) is not None:
                check(valid_url(item[attr]), f"{ctx}: invalid {attr} URL")
        for attr in ("added_at", "verified_at"):
            check_date(item, attr, ctx)
        if all(nonempty(item.get(k)) for k in ("added_at", "verified_at")):
            check(item["verified_at"] >= item["added_at"], f"{ctx}: verified before addition")
        claims = item.get("claims")
        source_tracks[key] = set()
        if not isinstance(claims, list) or not claims:
            errors.append(f"{ctx}: missing claims")
            continue
        for j, claim in enumerate(claims):
            label = f"{ctx}.claims[{j}]"
            if not isinstance(claim, dict):
                errors.append(f"{label}: expected a record")
                continue
            strings(claim, ["locator", "finding"], label)
            locator = claim.get("locator")
            revision = re.search(r"\barXiv (v[0-9]+)\b", locator) if nonempty(locator) else None
            if revision and valid_url(item.get("url")):
                parts = urlsplit(item["url"])
                if parts.hostname in {"arxiv.org", "www.arxiv.org"}:
                    suffix = parts.path.rstrip("/").removesuffix(".pdf")
                    check(suffix.endswith(revision[1]), f"{label}: URL must pin arXiv {revision[1]}")
            check(claim.get("track") in tracks, f"{label}: invalid track")
            check(claim.get("evidence") in config["evidence"], f"{label}: invalid evidence")
            source_tracks[key].add(claim.get("track"))
            if nonempty(claim.get("finding")):
                finding = claim["finding"].strip()
                check(len(finding) >= 25, f"{label}: finding too short")
                unique("finding", finding, label)
    for section, groups in sections.items():
        for group in groups:
            check((section, group) in used_groups, f"Empty section/group {section}/{group}")

    for index, item in enumerate(rejected):
        ctx = f"rejected[{index}]"
        source_identity(item, ctx)
        check_date(item, "reviewed_at", ctx)
        check(item.get("reason_code") in REASONS, f"{ctx}: unknown reason_code")
        reason = item.get("reason")
        check(nonempty(reason) and len(reason.strip()) >= 15, f"{ctx}: missing rejection reason")

    routed = set()
    for name, fields in [
        ("reading_roadmap", ["question", "guidance"]),
        ("mechanism_matrix", ["bottleneck", "symptom", "remedy"]),
    ]:
        check(isinstance(roadmap[name], list) and roadmap[name], f"Empty {name}")
        for index, item in enumerate(roadmap[name]):
            ctx = f"{name}[{index}]"
            strings(item, fields, ctx)
            refs = choices(item, "sources", source_tracks, ctx)
            if name == "reading_roadmap":
                track = item.get("track")
                check(track in tracks, f"{ctx}: invalid track")
                routed.add(track)
                for ref in refs:
                    check(track in source_tracks.get(ref, set()), f"{ctx}: {ref} has no {track} claim")
    check(routed == set(tracks), "Each track needs a reading route")

    if not isinstance(infrastructure, list) or not infrastructure:
        return errors + ["Expected a non-empty infrastructure list"]
    layers = set()
    for index, item in enumerate(infrastructure):
        ctx = f"infrastructure[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{ctx}: expected a record")
            continue
        strings(item, ["name", "focus", "example", "reference"], ctx)
        check_date(item, "verified_at", ctx)
        layer = item.get("layer")
        check(nonempty(layer) and layer in config["infra_layers"], f"{ctx}: invalid layer")
        if nonempty(layer):
            layers.add(layer)
        domain = item.get("domain")
        check(nonempty(domain) and domain in config["infra_domains"], f"{ctx}: invalid domain")
        if nonempty(item.get("name")):
            unique("infrastructure name", item["name"].strip().casefold(), ctx)
        url = item.get("url")
        if valid_url(url):
            unique("infrastructure URL", identity(url).casefold(), ctx)
        else:
            errors.append(f"{ctx}: invalid project URL")
        ref = item.get("reference")
        if nonempty(ref) and ref.startswith("#source-"):
            check(ref.removeprefix("#source-") in source_tracks, f"{ctx}: unknown source {ref}")
        else:
            check(valid_url(ref), f"{ctx}: invalid reference")
    for layer in config["infra_layers"]:
        check(layer in layers, f"Empty infrastructure layer: {layer}")
    return errors


def markdown_anchors(content: str) -> list[str]:
    headings = re.findall(r"^#{1,6} (.+)$", content, re.MULTILINE)
    return [anchor(h) for h in headings] + re.findall(r'<a id="([^"]+)">', content)


def validate_markdown(path: Path, content: str, pages=None) -> list[str]:
    errors = []
    anchors = set()
    for name in markdown_anchors(content):
        if name in anchors:
            errors.append(f"{path.name}: duplicate anchor {name}")
        anchors.add(name)
    for link in re.findall(r"\]\(([^)]+)\)", content):
        if link.startswith("https://"):
            continue
        if link.startswith("#"):
            if link[1:] not in anchors:
                errors.append(f"{path.name}: missing anchor {link}")
        else:
            relative, _, fragment = link.partition("#")
            target = (path.parent / relative).resolve()
            if pages and target in pages:
                if fragment and fragment not in markdown_anchors(pages[target]):
                    errors.append(f"{path.name}: missing target anchor {link}")
            elif not target.exists():
                errors.append(f"{path.name}: missing target {link}")
            elif (
                fragment
                and target.suffix == ".md"
                and fragment not in markdown_anchors(target.read_text(encoding="utf-8"))
            ):
                errors.append(f"{path.name}: missing target anchor {link}")
    return errors


def budget_warnings(config, sources, infrastructure) -> list[str]:
    warnings = []
    budget = config.get("catalog_budget", {})
    src_cap = budget.get("sources_review_ceiling")
    if isinstance(src_cap, int) and len(sources) >= src_cap:
        warnings.append(
            f"Catalog reached {len(sources)} sources (soft review ceiling {src_cap}); "
            "audit for pruning or replacement before expanding."
        )
    infra_cap = budget.get("infrastructure_review_ceiling")
    if isinstance(infra_cap, int) and len(infrastructure) >= infra_cap:
        warnings.append(
            f"Infrastructure list reached {len(infrastructure)} projects (soft review ceiling {infra_cap}); "
            "audit for overlap before expanding."
        )
    return warnings


def check_single_url(url: str, timeout: float = 15.0) -> tuple[str, int | None, str | None]:
    headers = {"User-Agent": "Mozilla/5.0 (compatible; Awesome-Scaling-RL-Validator/3.1)"}
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return url, resp.status, None
        except urllib.error.HTTPError as exc:
            if method == "GET":
                return url, exc.code, f"HTTP {exc.code}"
        except (OSError, ValueError) as exc:
            if method == "GET":
                return url, None, str(exc)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check-links", action="store_true", help="Also probe external catalog and guide URLs."
    )
    parser.add_argument(
        "--skip-readme-sync", action="store_true", help="Validate using the expected generated pages."
    )
    args = parser.parse_args()
    warnings = []
    try:
        config = load_yaml("config.yaml")
        sources = load_yaml("sources.yaml")["sources"]
        roadmap = load_yaml("roadmap.yaml")
        infrastructure = load_yaml("infrastructure.yaml")["infrastructure"]
        rejected = load_yaml("rejected.yaml")["rejected"]
        errors = validate_catalog(config, sources, roadmap, infrastructure, rejected)
        if not errors:
            warnings.extend(budget_warnings(config, sources, infrastructure))
            docs = {p: p.read_text(encoding="utf-8") for p in (ROOT / "docs").rglob("*.md")}
            for path, expected in generated_pages().items():
                if not args.skip_readme_sync and (
                    not path.is_file() or path.read_text(encoding="utf-8") != expected
                ):
                    errors.append(f"{path.name} is stale. Run python3 scripts/render_readme.py")
                docs[path] = expected
            for path, content in docs.items():
                errors.extend(validate_markdown(path, content, docs))
    except (OSError, KeyError, TypeError, ValueError, AttributeError, yaml.YAMLError) as exc:
        print(f"Invalid catalog or document: {exc}", file=sys.stderr)
        return 1

    if args.check_links and not errors:
        urls = {
            item[k]
            for item in sources + infrastructure + config["related_lists"] + config["perspectives"]
            for k in ("url", "code", "project", "venue_url", "reference")
            if item.get(k) and not item[k].startswith("#")
        }
        for content in docs.values():
            urls.update(re.findall(r"\]\((https://[^)\s]+)", content))
        print(f"Checking {len(urls)} external URLs...")
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
            for url, status, err in pool.map(check_single_url, sorted(urls)):
                if err:
                    messages = errors if status in (404, 410) else warnings
                    messages.append(f"{err}: {url}")

    for message in warnings:
        print(f"WARNING: {message}", file=sys.stderr)
    for message in errors:
        print(f"ERROR: {message}", file=sys.stderr)
    if errors:
        print(f"Validation failed with {len(errors)} errors.", file=sys.stderr)
        return 1
    findings = sum(len(s["claims"]) for s in sources)
    print(
        f"{len(config['perspectives'])} perspectives, {len(sources)} sources, {findings} findings, {len(infrastructure)} infrastructure projects, "
        f"{len(rejected)} rejected, {len(errors)} errors, {len(warnings)} warnings."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
