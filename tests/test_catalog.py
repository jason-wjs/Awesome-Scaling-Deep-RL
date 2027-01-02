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
from validate import budget_warnings, validate_catalog, validate_markdown


class CatalogTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = (
            renderer.load_yaml("config.yaml"),
            renderer.load_yaml("sources.yaml")["sources"],
            renderer.load_yaml("roadmap.yaml"),
            renderer.load_yaml("infrastructure.yaml")["infrastructure"],
            renderer.load_yaml("rejected.yaml")["rejected"],
        )

    def setUp(self):
        self.inputs = deepcopy(self.baseline)
        self.config, self.sources, self.routes, self.infrastructure, self.rejected = self.inputs

    def assert_invalid(self, message):
        errors = validate_catalog(*self.inputs)
        self.assertTrue(any(message in e for e in errors), errors)

    def test_all_claims_render_once_in_editorial_order(self):
        self.assertEqual(validate_catalog(*self.inputs), [])
        pages = renderer.generated_pages()
        for path, content in pages.items():
            self.assertEqual(content, path.read_text(encoding="utf-8"))
            self.assertEqual(validate_markdown(path, content, pages), [])
        expected = pages[renderer.README_PATH]
        for source in self.sources:
            self.assertEqual(expected.count(f'id="source-{source["id"]}"'), 1)
            self.assertIn(f'[{source["short_name"]}]({source["url"]} "', expected)
            for claim in source["claims"]:
                self.assertEqual(expected.count(" ".join(claim["finding"].split())), 1)
                self.assertIn(claim["locator"], expected)
        original = renderer.load_yaml

        def reversed_sources(name):
            return {"sources": self.sources[::-1]} if name == "sources.yaml" else original(name)

        with patch.object(renderer, "load_yaml", side_effect=reversed_sources):
            reversed_page = renderer.render_readme()
        for chapter in self.config["sections"]:
            for group in chapter.get("groups", {}):
                entries = [
                    f'id="source-{s["id"]}"'
                    for s in self.sources
                    if s["section"] == chapter["id"] and s["group"] == group
                ]
                self.assertEqual(entries, sorted(entries, key=expected.index))
                self.assertEqual(entries[::-1], sorted(entries, key=reversed_page.index))

    def test_infrastructure_layers_render_once(self):
        readme = renderer.render_readme()
        chapter = readme.split("## 6. Scaling RL Infrastructure\n", 1)[1].split("## 7.", 1)[0]
        section = chapter.split("### Frameworks & Infrastructure\n", 1)[1]
        for project in self.infrastructure:
            link = f"**[{project['name']}]({project['url']})**"
            title = self.config["infra_layers"][project["layer"]]
            layer = section.split(f"#### {title}\n", 1)[1].split("#### ", 1)[0]
            self.assertEqual(readme.count(link), 1)
            self.assertIn(link, layer)
            self.assertIn(f"]({project['reference']})", layer)

    def test_infrastructure_requires_reuse_context_and_example(self):
        for key in ("layer", "domain", "focus", "example", "reference", "verified_at"):
            with self.subTest(key=key):
                project = deepcopy(self.baseline[3][0])
                del project[key]
                self.infrastructure[0] = project
                self.assert_invalid(key)
        self.infrastructure[0] = dict(self.baseline[3][0], layer="benchmark", domain="unknown")
        self.assert_invalid("invalid layer")
        self.assert_invalid("invalid domain")

    def test_infrastructure_reference(self):
        project = self.infrastructure[0]
        project["reference"] = "#source-unknown"
        self.assert_invalid("unknown source")
        project["reference"] = "http://example.com"
        self.assert_invalid("invalid reference")
        project["reference"] = "#source-" + self.sources[0]["id"]
        self.assertEqual(validate_catalog(*self.inputs), [])

    def test_duplicate_infrastructure_across_layers(self):
        project = deepcopy(self.infrastructure[0])
        project["layer"] = "training" if project["layer"] == "environment" else "environment"
        project["url"] = project["url"].lower().rstrip("/") + "/#readme"
        project["name"] = project["name"].upper()
        self.infrastructure.append(project)
        self.assert_invalid("duplicate infrastructure name")
        self.assert_invalid("duplicate infrastructure URL")

    def test_empty_infrastructure_layer(self):
        self.infrastructure[:] = [p for p in self.infrastructure if p["layer"] == "environment"]
        self.assert_invalid("Empty infrastructure layer: training")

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
        entry = renderer.source_entry(source)
        self.assertIn("required | fewer trials", entry)
        self.assertEqual(entry.count("\n  - "), 2)
        self.assertIn("*(Fig. 2)*", entry)

    def test_practitioner_essay_talk_and_practice_evidence(self):
        essay = deepcopy(self.sources[0])
        essay.update(
            id="practitioner-essay-example",
            kind="essay",
            title="Building Verifiable RL Tasks in Practice",
            url="https://example.com/rl-tasks-essay",
            venue="Independent Practitioner",
        )
        essay.pop("arxiv_id", None)
        essay["claims"] = [
            {
                "track": "acquisition",
                "evidence": "practice",
                "locator": "Verifier Probes",
                "finding": "Running targeted probe policies before full training surfaced reward loopholes early.",
            }
        ]
        talk = deepcopy(self.sources[0])
        talk.update(
            id="technical-talk-example",
            kind="talk",
            title="Scaling Async RL Systems Talk",
            url="https://example.com/rl-talk",
            venue="RL Systems Seminar",
        )
        talk.pop("arxiv_id", None)
        talk["claims"] = [
            {
                "track": "performance",
                "evidence": "systems",
                "locator": "18:30–24:00",
                "finding": "Queue staleness dominated learner throughput once rollout generation exceeded two minutes.",
            }
        ]
        self.sources.extend([essay, talk])
        self.assertEqual(validate_catalog(*self.inputs), [])
        self.assertIn("Verifier Probes", renderer.source_entry(essay))
        self.assertIn("18:30–24:00", renderer.source_entry(talk))

    def test_compact_contents_and_contextual_guides(self):
        readme = renderer.render_readme()
        intro, body = readme.split("## Contents\n", 1)
        self.assertIn(f"**{self.config['repo']['tagline']}**", intro)
        self.assertIn(self.config["repo"]["scope"], intro)
        self.assertNotIn("|:---", readme)
        chapters = body.split("\n## ")
        self.assertEqual(len(chapters), 11)
        for i, chapter in enumerate(self.config["sections"], 1):
            title = f"{i}. {chapter['title']}"
            self.assertIn(f"[{title}](#{renderer.anchor(title)})", chapters[0])
            self.assertTrue(chapters[i].startswith(title + "\n"))
            for guide in self.config["topics"]:
                if guide["section"] == chapter["id"]:
                    self.assertEqual(readme.count(guide["path"]), 1)
                    self.assertIn(guide["path"], chapters[i])
        for item in self.config["perspectives"]:
            self.assertIn(item["url"], chapters[1])
        diagnostics = renderer.render_diagnostics()
        for track in self.config["tracks"].values():
            self.assertNotIn(track["measure"], readme)
            self.assertIn(track["measure"], diagnostics)
        for row in self.routes["mechanism_matrix"]:
            self.assertIn(row["symptom"], diagnostics)

    def test_opening_perspectives_are_distinct_from_findings(self):
        opening = self.config["perspectives"][0]
        opening.update(url=self.sources[0]["url"], claims=self.sources[0]["claims"])
        del opening["locator"]
        self.assert_invalid("duplicate URL")
        self.assert_invalid("put measured claims")
        self.assert_invalid("locator")
        self.sources[0].update(section="why", group=None)
        self.assert_invalid("unknown section/group")

    def test_invalid_chapter_and_guide(self):
        self.config["sections"].reverse()
        self.assert_invalid("chapter order")
        self.config["topics"][0]["section"] = "missing"
        self.assert_invalid("Unknown guide section")
        self.config["sections"][0]["notes"] = {"missing": "broken group"}
        self.assert_invalid("invalid group note")

    def test_new_rejection_reasons_and_budget_warnings(self):
        for code in ("incremental-or-redundant", "promotional-only"):
            self.rejected.append(
                {
                    "title": f"Sample rejected work {code}",
                    "url": f"https://example.com/{code}",
                    "reviewed_at": "2027-01-02",
                    "reason_code": code,
                    "reason": "Lacks distinct scaling insight beyond existing catalog entries.",
                }
            )
        self.assertEqual(validate_catalog(*self.inputs), [])
        self.assertEqual(budget_warnings(self.config, self.sources, self.infrastructure), [])
        self.config["catalog_budget"]["sources_review_ceiling"] = len(self.sources)
        self.config["catalog_budget"]["infrastructure_review_ceiling"] = len(self.infrastructure)
        warns = budget_warnings(self.config, self.sources, self.infrastructure)
        self.assertEqual(len(warns), 2)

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
