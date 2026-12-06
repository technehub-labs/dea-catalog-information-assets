#!/usr/bin/env python3
"""CR-IA-CAT-38 package integrity gate.

Checks deterministic package structure and navigation only. This gate does not
certify semantic correctness, evidence sufficiency, source currentness, rights,
or domain interpretation. Gate 6 remains responsible for the CR-14 canonical
README/YAML contract.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

BASELINE_FILES = ("README.md", "evidence/README.md", "references/README.md")
OPTIONAL_COMPONENTS = {"specification", "usage", "examples", "diagrams", "governance"}
ALLOWED_PACKAGE_DIRS = {"evidence", "references", *OPTIONAL_COMPONENTS}
REQUIRED_METADATA = (
    "Canonical Information Asset ID",
    "Component type",
    "Purpose",
    "Authority class",
    "Component status",
)
AUTHORITY_CLASSES = {
    "canonical source",
    "approved supporting artefact",
    "derived explanation",
    "illustrative example",
    "draft or assessment",
}
SOURCE_POINTER_LABELS = {
    "Source repository": ("Source repository", "Source repository/system"),
    "Source path": ("Source path", "Exact source path/URI"),
    "Verification state/date": ("Verification state/date",),
}
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def _markdown_targets(text: str):
    for match in LINK_RE.finditer(text):
        raw = match.group(1).strip()
        if raw.startswith("<") and ">" in raw:
            target = raw[1:raw.index(">")]
        else:
            target = raw.split()[0] if raw else ""
        if target:
            yield target


def check_markdown_links(markdown: Path, repository_root: Path) -> list[str]:
    findings: list[str] = []
    try:
        text = markdown.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        return [f"{markdown}: cannot read Markdown file ({exc})"]

    for target in _markdown_targets(text):
        parsed = urlsplit(target)
        if parsed.scheme or target.startswith("//") or not parsed.path:
            continue
        local_path = unquote(parsed.path)
        resolved = (markdown.parent / local_path).resolve()
        try:
            resolved.relative_to(repository_root.resolve())
        except ValueError:
            findings.append(f"{markdown}: local link escapes repository: {target!r}")
            continue
        if not resolved.exists():
            findings.append(f"{markdown}: local link does not resolve: {target!r}")
    return findings


def _metadata_value(text: str, labels: tuple[str, ...]) -> str | None:
    for line in text.splitlines():
        if not line.lstrip().startswith("|"):
            continue
        cells = [cell.strip().strip(chr(96)) for cell in line.strip().strip("|").split("|")]
        if len(cells) >= 2 and cells[0] in labels:
            return cells[1]
    return None


def _authority_value(value: str | None) -> str:
    return (value or "").strip().strip(chr(96)).lower()


def validate_package(package: Path, canonical_id: str, repository_root: Path) -> list[str]:
    findings: list[str] = []
    rel = package.relative_to(repository_root)

    for required in BASELINE_FILES:
        if not (package / required).is_file():
            findings.append(f"{rel}: mandatory package file missing: {required}")

    indexes = [package / name for name in BASELINE_FILES if (package / name).is_file()]
    present_optional: list[Path] = []

    for child in package.iterdir() if package.exists() else ():
        if not child.is_dir() or child.name.startswith("."):
            continue
        if child.name not in ALLOWED_PACKAGE_DIRS:
            findings.append(f"{rel}: unapproved package directory: {child.name}/")
        elif child.name in OPTIONAL_COMPONENTS:
            present_optional.append(child)

    for component in present_optional:
        component_readme = component / "README.md"
        component_rel = component.relative_to(repository_root)
        if not component_readme.is_file():
            findings.append(f"{component_rel}: optional component requires README.md")
            continue

        text = component_readme.read_text(encoding="utf-8")
        values = {label: _metadata_value(text, (label,)) for label in REQUIRED_METADATA}
        if (values["Canonical Information Asset ID"] or "").strip(chr(96)) != canonical_id:
            findings.append(f"{component_rel}: Canonical Information Asset ID must equal {canonical_id!r}")
        for label in ("Component type", "Purpose", "Authority class", "Component status"):
            if not values[label] or values[label].lower() in {"not documented", "tbd", "todo"}:
                findings.append(f"{component_rel}: required metadata missing or unresolved: {label}")

        authority = _authority_value(values["Authority class"])
        if authority and authority not in AUTHORITY_CLASSES:
            findings.append(
                f"{component_rel}: unsupported authority class {values['Authority class']!r}; "
                f"expected one of {', '.join(sorted(AUTHORITY_CLASSES))}"
            )

        if component.name == "specification":
            for field, labels in SOURCE_POINTER_LABELS.items():
                if not _metadata_value(text, labels):
                    findings.append(f"{component_rel}: source pointer metadata row missing: {field}")

        rel_link = f"{component.name}/"
        if not any(rel_link in index.read_text(encoding="utf-8") for index in indexes):
            findings.append(f"{component_rel}: not discoverable from package README/evidence/references index")

    for markdown in sorted(package.rglob("*.md")):
        findings.extend(check_markdown_links(markdown, repository_root))

    return findings


def discover_packages(repository_root: Path) -> list[tuple[Path, str]]:
    entity_root = repository_root / "entities" / "v1-alpha"
    if not entity_root.is_dir():
        return []
    packages: list[tuple[Path, str]] = []
    for yaml_file in sorted(entity_root.rglob("*.yaml")):
        if yaml_file.parent.name == yaml_file.stem:
            packages.append((yaml_file.parent, yaml_file.stem))
    return packages


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent,
                        help="repository root (defaults to this script's repository)")
    args = parser.parse_args()
    root = args.root.resolve()
    packages = discover_packages(root)
    print(f"Entity package count: {len(packages)}")

    findings: list[str] = []
    for package, canonical_id in packages:
        findings.extend(validate_package(package, canonical_id, root))

    if findings:
        for finding in findings:
            print(f"FAIL: {finding}")
        print(f"Findings: {len(findings)}")
        return 1

    print("OK: entity package structure and navigation conform")
    print("Scope: structural conformance only; semantic assurance is not evaluated")
    print("Findings: 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
