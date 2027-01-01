"""Offline tests for migration, rendering and the biweekly curation rules."""

import sys
import unittest
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import render_readme as renderer
from validate import validate_catalog, validate_markdown


class CatalogTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = (
            renderer.load_yaml("config.yaml"),
            renderer.load_yaml("sources.yaml")["sources"],
            renderer.load_yaml("roadmap.yaml"),
            renderer.load_yaml("codebases.yaml")["codebases"],
            renderer.load_yaml("rejected.yaml")["rejected"],
        )

    def setUp(self):
        self.inputs = deepcopy(self.baseline)
        self.config, self.sources, self.routes, self.codebases, self.rejected = self.inputs

    def assert_invalid(self, message):
        errors = validate_catalog(*self.inputs)
        self.assertTrue(any(message in e for e in errors), errors)

    def test_all_claims_render_once_in_stable_order(self):
        self.assertEqual(validate_catalog(*self.inputs), [])
        expected = renderer.render_readme()
        self.assertEqual(expected, renderer.README_PATH.read_text(encoding="utf-8"))
        for source in self.sources:
            self.assertEqual(expected.count(f'id="source-{source["id"]}"'), 1)
            for claim in source["claims"]:
                self.assertEqual(expected.count(renderer.cell(claim["finding"])), 1)
        original = renderer.load_yaml

        def reversed_sources(name):
            return {"sources": self.sources[::-1]} if name == "sources.yaml" else original(name)

        with patch.object(renderer, "load_yaml", side_effect=reversed_sources):
            self.assertEqual(renderer.render_readme(), expected)

    def test_multiple_findings_and_no_arxiv_id(self):
        source = deepcopy(self.sources[0])
        source.update(kind="blog", url="https://example.com/research", venue="Lab")
        source.pop("arxiv_id", None)
        source["claims"].append(
            {
                "track": "acquisition",
                "evidence": "field",
                "locator": "Fig. 2",
                "finding": "The new task required | fewer\ntrials in this cohort.",
            }
        )
        self.sources[0] = source
        self.assertEqual(validate_catalog(*self.inputs), [])
        row = renderer.source_row(source, self.config)
        self.assertIn("Engineering blog", row)
        self.assertIn("Capability acquisition", row)
        self.assertIn(r"required \| fewer trials", row)
        self.assertNotIn("\n", row)

    def test_invalid_classification(self):
        for field in ("kind", "section", "group", "domains", "tags"):
            with self.subTest(field=field):
                bad = deepcopy(self.sources[0])
                bad[field] = ["unknown", "unknown"] if field in ("domains", "tags") else "unknown"
                self.sources[0] = bad
                self.assert_invalid("group" if field == "section" else field)
                self.sources[0] = deepcopy(self.baseline[1][0])

    def test_missing_or_invalid_evidence(self):
        for field in ("locator", "finding", "track", "evidence"):
            with self.subTest(field=field):
                claim = deepcopy(self.baseline[1][0]["claims"][0])
                del claim[field]
                self.sources[0]["claims"] = [claim]
                self.assert_invalid(field)
        self.sources[0]["claims"] = []
        self.assert_invalid("missing claims")

    def test_source_cannot_disappear_into_wrong_subsection(self):
        source = next(s for s in self.sources if "group" in s)
        del source["group"]
        self.assert_invalid("section/group")

    def test_canonical_url_and_rejected_overlap(self):
        source = self.sources[0]
        record = {
            "title": source["title"].upper() + "!",
            "url": source["url"] + "?utm_source=rss#results",
            "arxiv_id": source["arxiv_id"],
            "reviewed_at": "2027-01-01",
            "reason_code": "engineering-only",
            "reason": "This overlaps with an existing source.",
        }
        self.rejected.append(record)
        for key in ("URL", "title", "arxiv_id"):
            self.assert_invalid(f"duplicate {key}")

    def test_duplicate_non_paper(self):
        existing = next(s for s in self.sources if s["kind"] == "blog")
        duplicate = deepcopy(existing)
        duplicate.update(id="reworded", title="Renamed post", url=existing["url"].rstrip("/") + "/#fig1")
        self.sources.append(duplicate)
        self.assert_invalid("duplicate URL")

    def test_mismatched_arxiv_and_dates(self):
        source = self.sources[0]
        source.update(arxiv_id="9999.12345", verified_at="2026-02-30")
        self.assert_invalid("arxiv_id must match")
        self.assert_invalid("invalid verified_at")

    def test_arxiv_revision_matches_locator(self):
        source = next(s for s in self.sources if s.get("arxiv_id") and len(s["claims"]) == 1)
        base = f"https://arxiv.org/abs/{source['arxiv_id']}"
        source["claims"][0]["locator"] = "arXiv v2, Fig. 4"
        for url in (base, base + "v1"):
            source["url"] = url
            self.assert_invalid("URL must pin arXiv v2")
        source["url"] = base + "v2"
        self.assertEqual(validate_catalog(*self.inputs), [])

    def test_route_must_point_to_matching_claims(self):
        route = self.routes["reading_roadmap"][0]
        wrong = next(s for s in self.sources if route["track"] not in {c["track"] for c in s["claims"]})
        route["sources"] = [wrong["id"]]
        self.assert_invalid(f"has no {route['track']} claim")
        route["sources"] = ["missing-id"]
        self.assert_invalid("unknown sources")

    def test_both_tracks_have_an_entry_point(self):
        self.routes["reading_roadmap"] = [
            item for item in self.routes["reading_roadmap"] if item["track"] == "performance"
        ]
        self.assert_invalid("Each track needs")

    def test_yaml_duplicate_keys(self):
        with self.assertRaisesRegex(ValueError, "Duplicate YAML"):
            yaml.load("evidence: systems\nevidence: field", Loader=renderer.CatalogLoader)

    def test_markdown_links(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "README.md"
            (path.parent / "topic.md").write_text("# Known heading\n", encoding="utf-8")
            valid = "# Index\n[here](#index) [there](topic.md#known-heading)"
            self.assertEqual(validate_markdown(path, valid), [])
            broken = "[here](#bad) [there](topic.md#bad) [gone](missing.md)"
            self.assertEqual(len(validate_markdown(path, broken)), 3)


if __name__ == "__main__":
    unittest.main()
