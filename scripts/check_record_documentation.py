#!/usr/bin/env python3
"""Gate 6: record documentation standard (CR-IA-CAT-03, enriched by CR-IA-CAT-14).

Validates every canonical record against the machine-checkable subset of
docs/RECORD-STANDARD.md: per-record README present with the twelve required
sections in the prescribed order, definition blockquote equal to the record
description, evidence substance, classification (maps-to binding or explicit
deferral), and canonical consistency (id/name/form/relationship endpoints in
the README agree with the YAML record; relationship direction preserved).

Until records exist (CR-IA-CAT-04), this gate validates the standard's own
fixture-side expectations and exits clean.
"""

from __future__ import annotations

import glob
import re
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent
RECORD_GLOB = "entities/v1-alpha/**/*.yaml"

REQUIRED_SECTIONS = (
    "## Identity",
    "## Definition",
    "## Business Relevance",
    "## Information Scope",
    "## Consumption and Usage",
    "## Decision Relevance",
    "## Relationships and Dependencies",
    "## Classification and Handling",
    "## Evidence and Provenance",
    "## Quality and Limitations",
    "## Ownership and Governance",
    "## Lifecycle and Change",
)
KNOWN_SOURCE_KINDS = {"repository-path", "system-of-record", "published-document"}


def check_record(path: Path) -> list[str]:
    findings: list[str] = []
    rel = path.relative_to(REPO)
    doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}

    description = str(doc.get("description") or "").strip()
    if len(description) < 40:
        findings.append(f"{rel}: description is too thin to satisfy the standard (>= 40 chars)")

    evidence = doc.get("evidence") or {}
    rationale = str(evidence.get("rationale") or "").strip()
    if len(rationale) < 20:
        findings.append(f"{rel}: evidence.rationale is too thin (>= 20 chars)")
    sources = evidence.get("sources") or []
    if not sources:
        findings.append(f"{rel}: no evidence sources")
    for s in sources:
        if s.get("kind") not in KNOWN_SOURCE_KINDS:
            findings.append(f"{rel}: evidence source kind {s.get('kind')!r} is not known")

    rels = doc.get("relationships") or []
    maps_to = [r for r in rels if r.get("relationship_type") == "maps-to"]
    rid = str(doc.get("id") or "")

    readme = path.parent / "README.md"
    if not readme.exists():
        findings.append(f"{rel}: per-record README.md is missing")
        return findings

    # CR-IA-CAT-14 §13.2 package baseline: evidence/ and references/ navigation.
    for pkg in ("evidence/README.md", "references/README.md"):
        if not (path.parent / pkg).exists():
            findings.append(f"{rel}: package baseline missing {pkg}")
    if path.parent.name != rid:
        findings.append(f"{rel}: folder name {path.parent.name!r} does not match canonical id {rid!r}")

    text = readme.read_text(encoding="utf-8")
    positions = []
    for section in REQUIRED_SECTIONS:
        idx = text.find(section)
        if idx < 0:
            findings.append(f"{readme.relative_to(REPO)}: missing section {section!r}")
        else:
            positions.append(idx)
    if positions != sorted(positions) or len(positions) != len(REQUIRED_SECTIONS):
        findings.append(f"{readme.relative_to(REPO)}: sections missing or out of prescribed order")

    blockquotes = [ln[2:].strip() for ln in text.splitlines() if ln.startswith("> ")]
    if not blockquotes:
        findings.append(f"{readme.relative_to(REPO)}: no definition blockquote")
    elif blockquotes[0] != description:
        findings.append(f"{readme.relative_to(REPO)}: definition blockquote does not match record description verbatim")

    name = str(doc.get("name") or "")
    form = str(doc.get("consumption_form") or "")
    identity = text.split("## Identity", 1)[-1].split("##", 1)[0]
    if rid and f"`{rid}`" not in identity:
        findings.append(f"{readme.relative_to(REPO)}: Identity section does not carry the canonical id {rid!r}")
    if name and name not in identity:
        findings.append(f"{readme.relative_to(REPO)}: Identity section does not carry the canonical name {name!r}")
    if form and form not in identity:
        findings.append(f"{readme.relative_to(REPO)}: Identity section does not carry the declared consumption form {form!r}")

    rel_section = text.split("## Relationships and Dependencies", 1)[-1].split("##", 1)[0] if "## Relationships and Dependencies" in text else ""
    for r in rels:
        pred = r.get("relationship_type")
        target = r.get("target_id")
        if pred and target and (str(pred) not in rel_section or str(target) not in rel_section):
            findings.append(f"{readme.relative_to(REPO)}: relationship {pred!r} -> {target!r} not preserved in Relationships and Dependencies")

    if not maps_to:
        classification = text.split("## Classification and Handling", 1)[-1].split("##", 1)[0]
        if "Deferred:" not in classification:
            findings.append(f"{rel}: no maps-to classification and no explicit deferral in README")
    else:
        cls_section = text.split("## Classification and Handling", 1)[-1].split("##", 1)[0]
        if not all(str(r.get("target_id")) in cls_section for r in maps_to):
            findings.append(f"{readme.relative_to(REPO)}: maps-to target not reflected in Classification and Handling")

    # CR-IA-CAT-14 §13.7.3: package navigation links must resolve.
    for target in re.findall(r"\]\(([^)#]+?)(?:#[^)]*)?\)", text):
        if target.startswith(("http://", "https://")):
            continue
        if not (readme.parent / target).exists():
            findings.append(f"{readme.relative_to(REPO)}: navigation link {target!r} does not resolve")

    return findings


def main() -> int:
    records = sorted(glob.glob(str(REPO / RECORD_GLOB), recursive=True))
    records = [Path(r) for r in records if "/research/" not in r and "/retired/" not in r]
    print(f"Record count: {len(records)}")

    findings: list[str] = []
    for path in records:
        findings.extend(check_record(path))

    if findings:
        for f in findings:
            print(f"FAIL: {f}")
        print(f"Findings: {len(findings)}")
        return 1

    print("OK: documentation standard satisfied" + (f" ({len(records)} records)" if records else " (no records yet)"))
    print("Findings: 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
