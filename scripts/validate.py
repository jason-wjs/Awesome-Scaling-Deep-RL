#!/usr/bin/env python3
"""Validate data/*.yaml, cross-references, local doc links, README sync, and optionally HTTP links.

Usage:
    python3 scripts/validate.py                # Schema, dedupe, cross-refs, README sync
    python3 scripts/validate.py --check-links  # Also check external URLs via HTTP
"""

from __future__ import annotations

import argparse
import concurrent.futures
import re
import sys
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path
from typing import Any

import yaml

from render_readme import DATA_DIR, README_PATH, ROOT, render_readme

URL_RE = re.compile(r"^https://[^\s]+$")
ARXIV_RE = re.compile(r"^\d{4}\.\d{4,5}$")
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
STARS_REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")

VALID_REASON_CODES = {
    "out-of-scope-imitation",
    "out-of-scope-llm-benchmark",
    "out-of-scope-world-model",
    "insufficient-scaling-evidence",
    "engineering-only",
    "duplicate",
}


def load_yaml(name: str) -> dict[str, Any]:
    path = DATA_DIR / name
    with path.open("r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    if not isinstance(data, dict):
        raise ValueError(f"{path} must be a YAML mapping.")
    return data


def normalize_title(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", title.lower()).strip()


def validate_iso_date(value: Any, ctx: str, errors: list[str]) -> None:
    if not isinstance(value, str):
        errors.append(f"{ctx}: expected ISO date string YYYY-MM-DD, got {type(value).__name__}")
        return
    try:
        date.fromisoformat(value)
    except ValueError:
        errors.append(f"{ctx}: invalid ISO date '{value}'")


def validate_url(value: Any, ctx: str, errors: list[str], optional: bool = False) -> None:
    if value is None:
        if not optional:
            errors.append(f"{ctx}: required URL is missing")
        return
    if not isinstance(value, str) or not URL_RE.match(value.strip()):
        errors.append(f"{ctx}: invalid https URL '{value}'")


def check_single_url(url: str, timeout: float = 12.0) -> tuple[str, int | None, str | None]:
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; Awesome-Scaling-Deep-RL-Validator/2.0)"
    }
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return (url, resp.status, None)
        except urllib.error.HTTPError as exc:
            if method == "HEAD" and exc.code in (403, 405, 429):
                continue
            return (url, exc.code, f"HTTP {exc.code}")
        except Exception as exc:
            if method == "HEAD":
                continue
            return (url, None, str(exc))
    return (url, None, "Request failed")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Awesome Scaling Deep RL data & artifacts.")
    parser.add_argument(
        "--check-links",
        action="store_true",
        help="Verify external URLs via HTTP requests.",
    )
    parser.add_argument(
        "--skip-readme-sync",
        action="store_true",
        help="Skip checking whether README.md matches render_readme.py output.",
    )
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []

    config = load_yaml("config.yaml")
    papers_doc = load_yaml("papers.yaml")
    roadmap_doc = load_yaml("roadmap.yaml")
    codebases_doc = load_yaml("codebases.yaml")
    rejected_doc = load_yaml("rejected.yaml")

    valid_sections = {s["id"] for s in config.get("sections", [])}
    valid_tags = set(config.get("tags", {}).keys())

    # 1. Validate local topic paths and core docs
    for rel_path in [
        "docs/curation-rubric.md",
        "docs/maintenance-sop.md",
        "docs/changelog.md",
        *[t["path"] for t in config.get("topics", [])],
    ]:
        if not (ROOT / rel_path).exists():
            errors.append(f"Missing referenced local doc: {rel_path}")

    # 2. Validate papers.yaml
    papers = papers_doc.get("papers", [])
    if not isinstance(papers, list) or not papers:
        errors.append("data/papers.yaml must contain a non-empty 'papers' list.")

    seen_ids: set[str] = set()
    seen_arxiv: dict[str, str] = {}
    seen_titles: dict[str, str] = {}
    urls_to_check: set[str] = set()

    for idx, p in enumerate(papers):
        ctx = f"papers[{idx}] ({p.get('id', 'NO_ID')})"
        pid = p.get("id")
        if not isinstance(pid, str) or not SLUG_RE.match(pid):
            errors.append(f"{ctx}: invalid id slug '{pid}'")
        elif pid in seen_ids:
            errors.append(f"{ctx}: duplicate id '{pid}'")
        else:
            seen_ids.add(pid)

        title = p.get("title")
        if not isinstance(title, str) or not title.strip():
            errors.append(f"{ctx}: missing title")
        else:
            nt = normalize_title(title)
            if nt in seen_titles:
                errors.append(f"{ctx}: duplicate normalized title with '{seen_titles[nt]}'")
            seen_titles[nt] = pid or str(idx)

        validate_url(p.get("url"), f"{ctx}.url", errors, optional=False)
        validate_url(p.get("code"), f"{ctx}.code", errors, optional=True)
        validate_url(p.get("project"), f"{ctx}.project", errors, optional=True)
        for key in ("url", "code", "project"):
            if isinstance(p.get(key), str):
                urls_to_check.add(p[key].strip())

        arxiv_id = p.get("arxiv_id")
        if arxiv_id is not None:
            if not isinstance(arxiv_id, str) or not ARXIV_RE.match(arxiv_id.strip()):
                errors.append(f"{ctx}.arxiv_id: invalid format '{arxiv_id}' (expected YYMM.NNNNN)")
            else:
                aid = arxiv_id.strip()
                if aid in seen_arxiv:
                    errors.append(f"{ctx}: duplicate arxiv_id '{aid}' with '{seen_arxiv[aid]}'")
                seen_arxiv[aid] = pid or str(idx)

        venue = p.get("venue")
        if not isinstance(venue, str) or not venue.strip():
            errors.append(f"{ctx}.venue: must be a non-empty string")

        year = p.get("year")
        if not isinstance(year, int) or year < 2015 or year > 2035:
            errors.append(f"{ctx}.year: invalid year '{year}'")

        section = p.get("section")
        if section not in valid_sections:
            errors.append(f"{ctx}.section: unknown section '{section}'")

        tags = p.get("tags")
        if not isinstance(tags, list) or not tags:
            errors.append(f"{ctx}.tags: must be a non-empty list")
        else:
            if len(tags) != len(set(tags)):
                errors.append(f"{ctx}.tags: contains duplicates {tags}")
            for t in tags:
                if t not in valid_tags:
                    errors.append(f"{ctx}.tags: unknown tag '{t}' (not in config.yaml)")

        finding = p.get("finding")
        if not isinstance(finding, str) or len(finding.strip()) < 25:
            errors.append(f"{ctx}.finding: must be a concrete finding (>=25 chars)")

        stars_repo = p.get("stars_repo")
        if stars_repo is not None and stars_repo is not False:
            if not isinstance(stars_repo, str) or not STARS_REPO_RE.match(stars_repo):
                errors.append(f"{ctx}.stars_repo: expected 'owner/repo' or false, got '{stars_repo}'")

        validate_iso_date(p.get("added_at"), f"{ctx}.added_at", errors)
        validate_iso_date(p.get("verified_at"), f"{ctx}.verified_at", errors)

    # 3. Validate rejected.yaml and ensure no overlap with papers.yaml
    rejected = rejected_doc.get("rejected", [])
    seen_rej_arxiv: set[str] = set()
    for idx, r in enumerate(rejected):
        ctx = f"rejected[{idx}]"
        if not isinstance(r.get("title"), str) or not r["title"].strip():
            errors.append(f"{ctx}: missing title")
        else:
            nt = normalize_title(r["title"])
            if nt in seen_titles:
                errors.append(f"{ctx}: title overlaps with accepted paper '{seen_titles[nt]}'")
        aid = r.get("arxiv_id")
        if aid is not None:
            if not isinstance(aid, str) or not ARXIV_RE.match(aid.strip()):
                errors.append(f"{ctx}.arxiv_id: invalid format '{aid}'")
            else:
                if aid in seen_arxiv:
                    errors.append(f"{ctx}: arxiv_id '{aid}' overlaps with accepted paper '{seen_arxiv[aid]}'")
                if aid in seen_rej_arxiv:
                    errors.append(f"{ctx}: duplicate rejected arxiv_id '{aid}'")
                seen_rej_arxiv.add(aid)
        validate_url(r.get("url"), f"{ctx}.url", errors, optional=False)
        validate_iso_date(r.get("reviewed_at"), f"{ctx}.reviewed_at", errors)
        if r.get("reason_code") not in VALID_REASON_CODES:
            errors.append(f"{ctx}.reason_code: invalid '{r.get('reason_code')}'")
        if not isinstance(r.get("reason"), str) or len(r["reason"].strip()) < 15:
            errors.append(f"{ctx}.reason: must be a concise explanation (>=15 chars)")

    # 4. Validate roadmap.yaml cross-references
    for idx, item in enumerate(roadmap_doc.get("reading_roadmap", [])):
        for pid in item.get("papers", []):
            if pid not in seen_ids:
                errors.append(f"reading_roadmap[{idx}]: unknown paper_id '{pid}'")
    for idx, item in enumerate(roadmap_doc.get("mechanism_matrix", [])):
        for pid in item.get("papers", []):
            if pid not in seen_ids:
                errors.append(f"mechanism_matrix[{idx}]: unknown paper_id '{pid}'")

    # 5. Validate codebases.yaml
    for idx, cb in enumerate(codebases_doc.get("codebases", [])):
        ctx = f"codebases[{idx}]"
        validate_url(cb.get("url"), f"{ctx}.url", errors, optional=False)
        if isinstance(cb.get("url"), str):
            urls_to_check.add(cb["url"].strip())
        sr = cb.get("stars_repo")
        if sr is not None and (not isinstance(sr, str) or not STARS_REPO_RE.match(sr)):
            errors.append(f"{ctx}.stars_repo: invalid '{sr}'")

    # 6. README sync check
    if not args.skip_readme_sync:
        if not README_PATH.exists():
            errors.append("README.md is missing.")
        else:
            expected = render_readme()
            if README_PATH.read_text(encoding="utf-8") != expected:
                errors.append("README.md is out of sync with data/*.yaml. Run `python3 scripts/render_readme.py`.")

    # 7. Optional HTTP link verification
    if args.check_links and not errors:
        print(f"Checking {len(urls_to_check)} external URLs...")
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
            results = list(pool.map(check_single_url, sorted(urls_to_check)))
        for url, status, err in results:
            if status is None:
                warnings.append(f"LINK ERROR ({err}): {url}")
            elif status == 404 or status == 410:
                errors.append(f"DEAD LINK (HTTP {status}): {url}")
            elif status >= 400:
                warnings.append(f"LINK WARNING (HTTP {status}): {url}")

    for w in warnings:
        print(f"WARNING: {w}", file=sys.stderr)
    for e in errors:
        print(f"ERROR: {e}", file=sys.stderr)

    if errors:
        print(f"\nValidation FAILED with {len(errors)} error(s).", file=sys.stderr)
        return 1

    print(
        f"Validation PASSED: {len(papers)} papers, {len(codebases_doc.get('codebases', []))} codebases, "
        f"{len(rejected)} rejected records, 0 errors ({len(warnings)} warnings)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
