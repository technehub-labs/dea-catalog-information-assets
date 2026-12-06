from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_entity_packages.py"
SPEC = importlib.util.spec_from_file_location("check_entity_packages", SCRIPT)
validator = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(validator)


class EntityPackageValidatorTests(unittest.TestCase):
    canonical_id = "dea:information-asset-test-report"

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.package = self.root / "entities" / "v1-alpha" / "process" / "p" / self.canonical_id
        (self.package / "evidence").mkdir(parents=True)
        (self.package / "references").mkdir()
        (self.package / "specification").mkdir()

        (self.package / "README.md").write_text(
            "# Test report\n\n[Specification](./specification/README.md)\n",
            encoding="utf-8",
        )
        (self.package / "evidence" / "README.md").write_text("# Evidence\n", encoding="utf-8")
        (self.package / "references" / "README.md").write_text("# References\n", encoding="utf-8")
        (self.package / "specification" / "README.md").write_text(
            f"""# Specification reference

| Field | Value |
|---|---|
| Canonical Information Asset ID | {self.canonical_id} |
| Component type | Specification reference |
| Purpose | Resolve the authoritative source specification |
| Authority class | Canonical source |
| Component status | Verified source pointer |

## Source identity

| Metadata | Value |
|---|---|
| Source repository | owner/repository |
| Source path | specification/report.yaml |
| Verification state/date | Inspected on 2026-12-06 |

[Source record](./report.yaml)
""",
            encoding="utf-8",
        )
        (self.package / "specification" / "report.yaml").write_text("id: example\n", encoding="utf-8")
        (self.package / f"{self.canonical_id}.yaml").write_text("id: example\n", encoding="utf-8")

    def findings(self):
        return validator.validate_package(self.package, self.canonical_id, self.root)

    def test_valid_specification_component_passes(self):
        self.assertEqual([], self.findings())

    def test_unapproved_directory_is_rejected(self):
        (self.package / "misc").mkdir()
        self.assertTrue(any("unapproved package directory" in x for x in self.findings()))

    def test_broken_local_link_is_rejected(self):
        path = self.package / "specification" / "README.md"
        path.write_text("[Missing](./not-present.yaml)\n", encoding="utf-8")
        self.assertTrue(any("local link does not resolve" in x for x in self.findings()))

    def test_unsupported_authority_class_is_rejected(self):
        path = self.package / "specification" / "README.md"
        text = path.read_text(encoding="utf-8").replace("Canonical source", "Unreviewed authority")
        path.write_text(text, encoding="utf-8")
        self.assertTrue(any("unsupported authority class" in x for x in self.findings()))

    def test_missing_component_navigation_is_rejected(self):
        (self.package / "README.md").write_text("# Test report\n", encoding="utf-8")
        self.assertTrue(any("not discoverable" in x for x in self.findings()))


if __name__ == "__main__":
    unittest.main()
