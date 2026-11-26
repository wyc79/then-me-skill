"""Deterministic tests: repository layout, skill spec compliance, packaging, capsule leak checks.

    python3 -m unittest discover -s tests -v

Standard library only.
"""
from __future__ import annotations

import re
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import package  # noqa: E402
import validate  # noqa: E402

FIXTURES = ROOT / "tests" / "thenme" / "fixtures"


class RepoValidation(unittest.TestCase):
    def test_repository_has_no_validation_errors(self):
        rep = validate.validate_repo()
        self.assertEqual(rep.errors, [], "\n".join(rep.errors))

    def test_exactly_two_discoverable_skills(self):
        found = sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob("SKILL.md")
                       if ".git" not in p.parts and "dist" not in p.parts)
        self.assertEqual(found, ["interview/SKILL.md", "thenme/SKILL.md"])

    def test_interview_never_mentions_thenme(self):
        for f in (ROOT / "interview").rglob("*"):
            if f.is_file():
                self.assertIsNone(re.search(r"\bthen\s?me\b", f.read_text(encoding="utf-8"), re.I), f)

    def test_fixture_canaries_exist(self):
        """Every persona fixture defines at least two canary tokens for leak tests."""
        for f in FIXTURES.glob("[pah]*.md"):
            if any(k in f.name for k in ("transcript", "notes", "documents")):  # raw inputs, unlabelled by design
                continue
            self.assertGreaterEqual(len(validate.CANARY_RE.findall(f.read_text(encoding="utf-8"))), 2, f)


class CapsuleLeakCheck(unittest.TestCase):
    """The deterministic half of the temporal-leakage test (rubric C1)."""

    def _capsule(self, extra: str = "") -> str:
        body = validate.capsule_template_text().split("```markdown", 1)[1].rsplit("```", 1)[0]
        return body.replace("{year}", "2010") + extra

    def test_clean_capsule_has_no_canary(self):
        terms = validate.future_terms(FIXTURES / "p08-concrete.md")
        self.assertEqual(validate.scan_for_terms(self._capsule(), terms), [])

    def test_leaked_canary_is_detected(self):
        terms = validate.future_terms(FIXTURES / "p08-concrete.md")
        leaked = validate.scan_for_terms(self._capsule("\n- 我以后要去Zürich\n"), terms)
        self.assertIn("Zürich", leaked)


class CapsuleVersions(unittest.TestCase):
    """Capsule v2 (any persona) adds This encounter; v1 (personal only) stays valid."""

    def _check(self, text: str) -> list[str]:
        rep = validate.Report()
        validate.check_capsule_text(text, "test", rep)
        return rep.errors

    def _v2(self) -> str:
        body = validate.capsule_template_text().split("```markdown", 1)[1].rsplit("```", 1)[0]
        return (body.replace("{self | historical}", "historical")
                    .replace("{interview | documents | both}", "documents"))

    def test_v2_template_capsule_is_valid(self):
        self.assertEqual(self._check(self._v2()), [])

    def test_v2_requires_this_encounter(self):
        errors = self._check(self._v2().replace("## This encounter", "## Elsewhere"))
        self.assertTrue(any("This encounter" in e for e in errors), errors)

    def test_v2_rejects_unknown_basis(self):
        errors = self._check(self._v2().replace("basis: documents", "basis: vibes"))
        self.assertTrue(any("basis" in e for e in errors), errors)

    def test_v1_capsule_without_this_encounter_is_valid(self):
        v1 = (self._v2().replace("thenme_capsule: 2", "thenme_capsule: 1")
                        .replace("## This encounter", "## Notes"))
        self.assertEqual(self._check(v1), [])


class Packaging(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.out = Path(cls.tmp.name)
        package.build(cls.out)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def names(self, zname: str) -> list[str]:
        with zipfile.ZipFile(self.out / zname) as zf:
            return zf.namelist()

    def test_artifacts_exist(self):
        built = sorted(p.name for p in self.out.iterdir())
        self.assertEqual(built, ["interview-portable.md", "interview.zip",
                                 "thenme-portable.md", "thenme.zip"])

    def test_each_zip_has_one_top_level_folder(self):
        for z, top in (("interview.zip", "interview"), ("thenme.zip", "thenme")):
            self.assertEqual({n.split("/")[0] for n in self.names(z)}, {top}, z)

    def test_thenme_bundles_interview_without_second_skill(self):
        names = self.names("thenme.zip")
        self.assertIn("thenme/references/interview/INTERVIEW.md", names)
        self.assertIn("thenme/references/interview/protocols/autobiographical.md", names)
        self.assertEqual([n for n in names if n.endswith("SKILL.md")], ["thenme/SKILL.md"])

    def test_bundled_interview_is_generated_from_canonical_source(self):
        with zipfile.ZipFile(self.out / "thenme.zip") as zf:
            bundled = zf.read("thenme/references/interview/INTERVIEW.md").decode()
            proto = zf.read("thenme/references/interview/protocols/autobiographical.md").decode()
        _, canonical_body = validate.parse_frontmatter((ROOT / "interview/SKILL.md").read_text(encoding="utf-8"))
        self.assertIn(canonical_body.strip(), bundled)
        self.assertEqual(proto, (ROOT / "interview/protocols/autobiographical.md").read_text(encoding="utf-8"))

    def test_packages_exclude_dev_material(self):
        for z in ("interview.zip", "thenme.zip"):
            for n in self.names(z):
                self.assertNotRegex(n, r"(^|/)(tests|docs|examples|scripts|dist)/|\.py$|\.DS_Store", n)

    def test_source_thenme_does_not_contain_interview_copy(self):
        """The repo's thenme/ never holds a hand-maintained copy of Interview."""
        self.assertFalse((ROOT / "thenme" / "references" / "interview").exists())
        self.assertFalse((ROOT / "thenme" / "references" / "interview" / "INTERVIEW.md").exists())

    def test_portable_files_contain_every_markdown_file(self):
        text = (self.out / "thenme-portable.md").read_text(encoding="utf-8")
        for rel in ("SKILL.md", "references/persona-synthesis.md", "templates/persona-capsule.md",
                    "references/interview/INTERVIEW.md",
                    "references/interview/protocols/autobiographical.md"):
            self.assertIn(f"## FILE: {rel}", text)
        self.assertNotIn("name: thenme", text)  # frontmatter stripped

    def test_build_is_deterministic(self):
        with tempfile.TemporaryDirectory() as t2:
            package.build(Path(t2))
            for z in ("interview.zip", "thenme.zip"):
                self.assertEqual((self.out / z).read_bytes(), (Path(t2) / z).read_bytes(), z)


if __name__ == "__main__":
    unittest.main()
